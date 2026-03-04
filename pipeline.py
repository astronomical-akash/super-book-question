import os
import json
import glob
import uuid
import time
from datetime import datetime
from pathlib import Path
from typing import List, Optional
from pydantic import BaseModel, Field

import google.generativeai as genai
from google.generativeai.types import generation_types
from dotenv import load_dotenv
import json_repair

load_dotenv()

# Configure API key. Assumes GEMINI_API_KEY is an environment variable.
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("Please set the GEMINI_API_KEY environment variable.")
    exit(1)

genai.configure(api_key=api_key)

# -----------------
# Pydantic Schemas
# -----------------

class Option(BaseModel):
    number: int
    text: str = Field(description="The option text (can be markdown/LaTeX)")
    hasImage: bool = Field(description="True if the option contains an image reference (![]...)")

class OptionStat(BaseModel):
    option: int
    percentage: int

class Metadata(BaseModel):
    subtopic: str
    difficulty: str
    exam: str
    source: str
    extracted_at: str

class Question(BaseModel):
    id: str = Field(description="Generate a new unique UUID string for each question")
    question_number: int = Field(description="The question number. Extract from text if available, otherwise assign sequentially.")
    question_text: str = Field(description="The question text in markdown")
    question_html: str = Field(description="The question text in HTML. Convert markdown/LaTeX into standard HTML tags, e.g. <br/> instead of newlines, and wrap LaTeX in \\( ... \\)")
    context_table_html: str = Field(description="Optional context table in HTML. Leave empty string if none.")
    context_images: List[str] = Field(description="List of all image addresses (e.g. _page_X_Picture_Y.jpeg) from the question text")
    options: List[Option]
    option_images: List[str] = Field(description="List of all image addresses from the options")
    correct_answer: int = Field(description="The correct option number (1, 2, 3, or 4) based on the ANSWER KEY at the bottom of the document. If no answer key is provided for this question, set to 0.")
    option_stats: List[OptionStat] = Field(description="List of option stats if available, otherwise empty list.")
    metadata: Metadata

class QuestionExtraction(BaseModel):
    question: Question
    confidence_level: str = Field(description="'High' if the extraction was flawless, confident, and complete. 'Low' if there are uncertainties, missing info (like missing correct_answer from the key), complicated formatting, or the structure was unclear.")
    reasoning: str = Field(description="Brief reasoning for why the confidence level was given.")
    has_image_context: bool = Field(description="True if this specific question or any of its options contains an image reference (![]...)")

class ExtractionResult(BaseModel):
    extracted_questions: List[QuestionExtraction]

# -----------------
# Pipeline Logic
# -----------------

def process_markdown_file(file_path: str, model):
    print(f"\nProcessing: {file_path}")
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return

    # Skip very small or empty files assuming they just contain headers/titles
    if len(content.strip()) < 50:
        print("File is too short, skipping.")
        return

    basename = Path(file_path).stem
    folder = Path(file_path).parent

    
    # Extract Answer Key section to append to all chunks
    answer_key_idx = content.find("ANSWER KEY")
    if answer_key_idx == -1:
        answer_key_idx = content.find("Answers")
        
    answer_key_text = ""
    if answer_key_idx != -1:
        answer_key_text = "\n\n" + content[answer_key_idx:]
    else:
        answer_key_text = "\n\n(No explicit answer key found at the bottom)"

    # Chunking logic
    max_chunk_chars = 15000
    paragraphs = content[:answer_key_idx].split('\n\n') if answer_key_idx != -1 else content.split('\n\n')
    
    chunks = []
    current_chunk = ""
    for p in paragraphs:
        if len(current_chunk) + len(p) > max_chunk_chars:
            chunks.append(current_chunk + answer_key_text)
            current_chunk = p + "\n\n"
        else:
            current_chunk += p + "\n\n"
            
    if current_chunk.strip():
        chunks.append(current_chunk + answer_key_text)
        
    print(f"File divided into {len(chunks)} chunks.")

    all_extractions = []
    
    for i, chunk_text in enumerate(chunks):
        print(f"  -> Processing chunk {i+1}/{len(chunks)}...")
        prompt = f"""
You are an expert curriculum digitizer. Your task is to process the following educational document containing multiple-choice questions and extract ALL questions into a structured JSON list.

### Instructions:
1. Extract EVERY multiple-choice question found in the text.
2. Maintain high fidelity. Preserve math formulas (LaTeX) and image addresses.
3. For `question_html`, meticulously format standard HTML, replace newlines with `<br/>`, and wrap math in `\\( ... \\)`.
4. Scan the bottom of the document for the "ANSWER KEY" and map the correct option to the `correct_answer` field of the corresponding question. If not found, use 0.
5. Create a new UUID string for every question's `id`.
6. Fill in `metadata`. If info like "subtopic" or "exam" is not explicit, use "Unknown" or infer from headings. Put the current time in `extracted_at`.
7. **Crucially**, assign a `confidence_level` ('High' or 'Low') for each question. 
   - Assign 'Low' if: the question text was malformed, missing options, missing answer in the key, or required heavy restructuring.
   - Assign 'High' if it was a flawless extraction.
8. **CRITICAL FOR IMAGES**: Look for image tags like `![](_page_X_Picture_Y.jpeg)` or `![](_page_X_Figure_Y.jpeg)`.
   - If the image appears in the question text or as a diagram for the question, add its filename to `context_images`.
   - If the image appears inside one of the options, add its filename to `option_images` and set `hasImage: true` for that specific option.
   - If ANY image is associated with the question or options, set `has_image_context` to `true`. Otherwise `false`.

**OUTPUT FORMAT**: You MUST output a strictly valid JSON dictionary with a single key `"extracted_questions"` that contains a list of objects exactly matching the schema.

```json
{{
  "extracted_questions": [
    {{
      "question": {{
        "id": "uuid-string",
        "question_number": 1,
        "question_text": "text",
        "question_html": "html",
        "context_table_html": "",
        "context_images": [],
        "options": [
          {{"number": 1, "text": "opt 1", "hasImage": false}}
        ],
        "option_images": [],
        "correct_answer": 1,
        "option_stats": [],
        "metadata": {{"subtopic": "", "difficulty": "", "exam": "", "source": "", "extracted_at": ""}}
      }},
      "confidence_level": "High",
      "reasoning": "blabla",
      "has_image_context": false
    }}
  ]
}}
```

Document Content Chunk:
-------------------
{chunk_text}
-------------------
"""

        try:
            response = model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    response_mime_type="application/json",
                    temperature=0.1,
                    max_output_tokens=8192,
                ),
            )
            full_response = response.text
        except Exception as e:
            print(f"     [!] API Error for chunk {i+1}: {e}")
            continue

        try:
            # Strip potential markdown blocks if present
            cleaned_response = full_response.strip()
            if cleaned_response.startswith("```json"):
                cleaned_response = cleaned_response[7:]
            elif cleaned_response.startswith("```"):
                cleaned_response = cleaned_response[3:]
            if cleaned_response.endswith("```"):
                cleaned_response = cleaned_response[:-3]
            
            try:
                result_dict = json.loads(cleaned_response)
            except json.JSONDecodeError:
                result_dict = json_repair.loads(cleaned_response)
                
            if not isinstance(result_dict, dict):
                continue
                
            extractions = result_dict.get("extracted_questions", [])
            all_extractions.extend(extractions)
            print(f"     [+] Extracted {len(extractions)} questions from chunk {i+1}.")
        except Exception as e:
            print(f"     [!] Failed to parse JSON response for chunk {i+1}.\nError: {e}")
            continue

    if not all_extractions:
        print("No questions extracted across all chunks.")
        return

    flawless = []
    review = []
    images = []

    for ext in all_extractions:
        q = ext.get("question")
        if not q:
            continue
            
        has_image = ext.get("has_image_context", False)
        conf = ext.get("confidence_level", "Low").lower()
        
        if has_image:
            images.append(q)
        elif conf == "low":
            review.append(q)
        else:
            flawless.append(q)

    # Save to JSON
    if flawless:
        out_flawless = folder / f"{basename}_flawless.json"
        with open(out_flawless, "w", encoding="utf-8") as f:
            json.dump(flawless, f, indent=2, ensure_ascii=False)
        print(f"  -> Saved {len(flawless)} flawless questions to {out_flawless.name}")

    if review:
        out_review = folder / f"{basename}_review.json"
        with open(out_review, "w", encoding="utf-8") as f:
            json.dump(review, f, indent=2, ensure_ascii=False)
        print(f"  -> Saved {len(review)} review questions to {out_review.name}")

    if images:
        out_images = folder / f"{basename}_images.json"
        with open(out_images, "w", encoding="utf-8") as f:
            json.dump(images, f, indent=2, ensure_ascii=False)
        print(f"  -> Saved {len(images)} image-context questions to {out_images.name}")

def main():
    root_dir = r"d:\book_mdx_react\question"
    
    # We will use gemini-2.5-pro for high intelligence and dual-checking capabilities via reasoning (CoT happens implicitly on 2.5 models when instructed well, and we asked for 'reasoning' in schema)
    model = genai.GenerativeModel("gemini-2.5-pro")

    # Find all Markdown files in the subdirectories
    md_files = glob.glob(os.path.join(root_dir, "**", "*.md"), recursive=True)
    
    # Optional: Filter out already processed output files or READMEs if necessary
    # In this run, we process any .md file under MTG_NEET_Physics_output and others.
    target_files = []
    for f in md_files:
        if "output" in f and "meta" not in f.lower():
            target_files.append(f)

    print(f"Found {len(target_files)} target markdown files.")

    for file_path in target_files:
        process_markdown_file(file_path, model)
        # Sleep slightly to avoid strict rate limits if many files
        time.sleep(2)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        # Test mode for a specific file
        test_file = sys.argv[1]
        model = genai.GenerativeModel("gemini-2.5-pro")
        process_markdown_file(test_file, model)
    else:
        main()
