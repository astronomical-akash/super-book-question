"""
pipeline2.py - NEET Question Bank Extractor  v2
================================================
Converts Markdown chapter files into structured JSON following SCHEMA v2.0.

Usage:
  python pipeline2.py <path_to_md_file>    # Single file test
  python pipeline2.py                      # Batch process all chapters

Changes in v2:
  - VERBOSE mode: full prompt text printed to terminal before every API call
  - Per-section JSON saved to   <chapter_dir>/sections/<stem>_<section_id>.json
  - Combined JSON still saved:  <chapter_dir>/<stem>_questions.json
  - max_output_tokens raised to 16384 so long sections are not truncated
  - Retry logic (up to 2 retries) when API response is empty or parse fails
"""

import os
import re
import sys
import json
import time
import glob
from pathlib import Path
from datetime import datetime
from textwrap import indent

import google.generativeai as genai
from dotenv import load_dotenv
import json_repair

# ── Config ────────────────────────────────────────────────────
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("[ERROR] GEMINI_API_KEY not set in .env")
    sys.exit(1)

genai.configure(api_key=api_key)

MODEL_NAME    = "models/gemini-2.5-flash"   # high output capacity
_SCRIPT_DIR   = Path(__file__).parent
SCHEMA_DOC_PATH = str(_SCRIPT_DIR / "Comprehensive Guide" / "SCHEMA_DOCUMENTATION.md")
ROOT_DIR      = str(_SCRIPT_DIR / "MTG_NEET_Biology_output")
MAX_CHUNK_CHARS  = 20_000   # chars per chunk before splitting
MAX_OUTPUT_TOKENS = 16384   # allow large responses
VERBOSE       = True        # print full prompt to terminal

DIVIDER   = "─" * 72
HDIVIDER  = "═" * 72

# Load schema doc for reference (compact summary used in prompt, not full doc)
def load_schema_doc() -> str:
    with open(SCHEMA_DOC_PATH, "r", encoding="utf-8") as f:
        return f.read()

SCHEMA_DOC = load_schema_doc()  # kept for reference, NOT embedded verbatim in prompts

# ── Compact schema spec (embedded in prompts instead of full doc) ──────────
COMPACT_SCHEMA = """
Each question object MUST have these fields:
  id            : string  ("q1", "q2", ...)
  type          : "standard" | "assertion_reason" | "match_the_following" | "statement_based" | "diagram_based"
  subject       : string
  chapter       : string
  difficulty    : "Easy" | "Medium" | "Hard"
  marks         : { "correct": 4, "incorrect": -1 }
  has_image     : boolean
  media         : null | { "type": "image", "url": "<filename.jpeg>", "alt_text": "..." }
  question_text : string  (plain text)
  question_latex: string  (LaTeX-enriched, use $...$)
  options       : [ { "id": "a"|"b"|"c"|"d", "text": string, "latex": string, "has_image": bool, "image": null|{url,alt_text} } ]
  answer        : "a" | "b" | "c" | "d"
  explanation   : string
  explanation_latex: string
  source        : string  (year or "NEET YYYY")

  Extra fields by type:
  assertion_reason  → add: assertion: string, reason: string
  match_the_following → add: columns: { list_1: [{id,text}], list_2: [{id,text}] }
  statement_based   → add: statements: [{id,text}], sub_question: string
"""

# ── Logging helpers ───────────────────────────────────────────
def log(msg: str):
    print(msg, flush=True)

def log_prompt(prompt: str, label: str = "PROMPT"):
    """Print the full prompt to terminal with a clear box."""
    if not VERBOSE:
        return
    print(f"\n{HDIVIDER}", flush=True)
    print(f"  ▶ {label}", flush=True)
    print(HDIVIDER, flush=True)
    print(prompt, flush=True)
    print(HDIVIDER, flush=True)

def log_response_preview(raw: str, n: int = 400):
    """Print a preview of the raw API response."""
    preview = raw[:n].replace("\n", " ↵ ")
    print(f"\n  ◀ API RESPONSE PREVIEW [{len(raw)} chars]:", flush=True)
    print(f"  {preview}{'...' if len(raw) > n else ''}", flush=True)

# ── Answer Key Parser ─────────────────────────────────────────
def parse_answer_key(content: str) -> dict:
    """Returns {q_number (int): letter (str)} from table rows like | 1.  | (d) |"""
    answers = {}
    rows = re.findall(r'\|\s*(\d+)\.\s*\|\s*\(([a-d])\)\s*\|', content, re.IGNORECASE)
    for num, letter in rows:
        answers[int(num)] = letter.lower()
    return answers

# ── Detect question count in a text block ────────────────────
def count_questions_in_text(text: str) -> int:
    """Count bold question number markers like **1.** **42.** etc."""
    return len(re.findall(r'\*\*\s*\d+\.', text))

def extract_sections(content: str) -> list[dict]:
    """
    Splits the question area by numbered section headings (e.g. ## 3.1 Algae).
    Returns list of {heading, section_id, text}.
    """
    ak_pos = content.find("ANSWER KEY")
    question_area = content[:ak_pos] if ak_pos != -1 else content

    pattern = re.compile(
        r'(?:^|\n)(?:#{1,4})\s+\*?\*?(\d+\.\d+(?:\s+\w[\w\s,/\(\)\']+?))\*?\*?\s*\n',
        re.MULTILINE
    )
    parts = pattern.split(question_area)

    if len(parts) <= 1:
        return [{"heading": "Main", "section_id": "main", "text": question_area}]

    sections = []
    i = 1
    while i < len(parts):
        heading = parts[i].strip()
        body = parts[i + 1].strip() if (i + 1) < len(parts) else ""
        safe_id = re.sub(r'[^a-z0-9]+', '_', heading.lower()).strip('_')
        sections.append({"heading": heading, "section_id": safe_id, "text": body})
        i += 2

    return sections

# ── Smart chunker: split at question-number boundaries ────────
def chunk_by_questions(text: str, questions_per_chunk: int = 12) -> list[str]:
    """
    Split text at bold question-number markers (**N.** etc.)
    so each chunk contains at most `questions_per_chunk` questions.
    Never splits a question in half.
    """
    # Match both '**1.**' at line start AND '- **1.**' (bulleted list format)
    q_starts = [m.start() for m in re.finditer(r'(?:^|[\n\r])[-\s]*\*\*\s*\d+\.', text)]

    if not q_starts:
        # No detectable boundaries — return the whole text as one chunk
        return [text]

    chunks = []
    i = 0
    while i < len(q_starts):
        end_i = i + questions_per_chunk
        if end_i >= len(q_starts):
            chunks.append(text[q_starts[i]:].strip())
            break
        else:
            chunks.append(text[q_starts[i]:q_starts[end_i]].strip())
        i = end_i

    return [c for c in chunks if c.strip()]

# ── Source info from folder path ──────────────────────────────
def get_source_info(file_path: str) -> dict:
    p = Path(file_path)
    folder_name = p.parent.name
    root_folder = p.parent.parent.name

    subject = "Biology"
    if "Physics"   in root_folder: subject = "Physics"
    elif "Chemistry" in root_folder: subject = "Chemistry"

    m = re.match(r'^(\d+)_(.*)', folder_name)
    chapter_number = m.group(1) if m else "0"
    chapter_name   = m.group(2).replace("_", " ") if m else folder_name

    return {
        "subject":        subject,
        "chapter_number": chapter_number,
        "chapter":        chapter_name,
        "source_book":    root_folder.replace("_output", "").replace("_", " ")
    }

# ── Prompt builder ────────────────────────────────────────────
def build_prompt(section_heading: str, section_text: str,
                 answer_key_text: str, source_info: dict,
                 chunk_info: str = "") -> str:

    return f"""You are an expert NEET question bank digitizer.

## TASK
Extract ALL MCQ questions from the MARKDOWN below into a compact JSON array.
Output ONLY the raw JSON array — no markdown fences, no wrapper object, NO INDENTATION (minified).

## SCHEMA — each object must have:
{COMPACT_SCHEMA}

## RULES (follow exactly)
1. Extract EVERY question — skip none.
2. IDs: "q1", "q2", ... sequentially.
3. subject="{source_info['subject']}", chapter="{source_info['chapter']}"
4. answer: use question number to look up letter in ANSWER KEY (a/b/c/d).
5. Images `![](_page_X_P_Y.jpeg)` in stem → has_image=true, media={{url,alt_text}}, type="diagram_based".
   In an option → option.has_image=true, option.image={{url,alt_text}}.
6. *italics* = scientific names → plain in text, $\\textit{{name}}$ in latex.
7. Option ids always lowercase: a b c d.
8. question_latex = question_text unless math present (then use $...$).
9. source = year or exam tag near question.
10. difficulty = "Easy" if year<2010, "Hard" if complex, else "Medium".
11. explanation = hint/explanation text if given, else empty string.

## SECTION
"{section_heading}" | {source_info['subject']} | {source_info['chapter']}{(' | ' + chunk_info) if chunk_info else ''}

## ANSWER KEY
{answer_key_text}

## MARKDOWN
{DIVIDER}
{section_text}
{DIVIDER}

Output compact (minified) JSON array only. Extract EVERY question — no omissions.
"""

# ── Safe JSON parse ───────────────────────────────────────────
def safe_json_parse(raw: str) -> list:
    text = raw.strip()

    # Strip code fences
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    text = text.strip()

    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        log("     [~] json.loads failed → trying json_repair...")
        result = json_repair.loads(text)

    if isinstance(result, dict):
        for key in ("questions", "extracted_questions", "data", "items"):
            if key in result and isinstance(result[key], list):
                return result[key]
        return [result]
    if isinstance(result, list):
        return result
    return []

# ── API call with retry ───────────────────────────────────────
def call_api(model, prompt: str, max_retries: int = 2) -> str | None:
    for attempt in range(max_retries + 1):
        if attempt > 0:
            log(f"     [retry {attempt}] Retrying API call after 4s...")
            time.sleep(4)
        try:
            response = model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=0.0,
                    max_output_tokens=MAX_OUTPUT_TOKENS,
                )
            )
            raw = response.text
            if raw and raw.strip():
                return raw
            log(f"     [!] Empty response on attempt {attempt + 1}")
        except Exception as e:
            log(f"     [!] API error (attempt {attempt + 1}): {e}")
    return None

# ── Stamp and validate questions ──────────────────────────────
def stamp_questions(questions: list, source_info: dict, answers: dict) -> list:
    """Add subject/chapter, validate answer from key, ensure marks present."""
    for q in questions:
        q.setdefault("subject", source_info["subject"])
        q.setdefault("chapter", source_info["chapter"])
        q.setdefault("marks", {"correct": 4, "incorrect": -1})

        # Cross-check answer with parsed key (using q_number hint from model if provided)
        q_num = None
        if "question_number" in q:
            try:
                q_num = int(q.pop("question_number"))
            except (ValueError, TypeError):
                pass

        if q_num and q_num in answers:
            q["answer"] = answers[q_num]
        elif not q.get("answer"):
            q["answer"] = ""

    return questions

# ── Save section JSON ─────────────────────────────────────────
def save_section_json(questions: list, out_dir: Path, stem: str,
                      section_id: str, source_info: dict, section_heading: str):
    """Save one JSON file per section."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fname = f"{stem}__{section_id}.json"
    out = {
        "metadata": {
            "subject":        source_info["subject"],
            "chapter":        source_info["chapter"],
            "chapter_number": source_info["chapter_number"],
            "source_book":    source_info["source_book"],
            "section":        section_heading,
            "total_questions": len(questions),
            "schema_version": "2.0",
            "extracted_at":   datetime.now().isoformat()
        },
        "questions": questions
    }
    path = out_dir / fname
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    log(f"     💾 Section JSON → sections/{fname}  ({len(questions)} questions)")
    return path

# ── Process a Single MD File ──────────────────────────────────
def process_file(md_path: str):
    log(f"\n{HDIVIDER}")
    log(f"  FILE : {md_path}")
    log(HDIVIDER)

    content = Path(md_path).read_text(encoding="utf-8")
    if len(content.strip()) < 100:
        log("  [SKIP] File is too short.")
        return

    source_info = get_source_info(md_path)
    log(f"  Subject  : {source_info['subject']}")
    log(f"  Chapter  : {source_info['chapter']}")

    # Answer key
    answers = parse_answer_key(content)
    log(f"  Answer key entries parsed: {len(answers)}")

    ak_pos = content.find("ANSWER KEY")
    if ak_pos != -1:
        hints_pos = content.find("Hints", ak_pos)
        ak_end    = hints_pos if hints_pos != -1 else min(ak_pos + 3000, len(content))
        answer_key_text = content[ak_pos:ak_end].strip()
    else:
        answer_key_text = "(No explicit answer key found)"

    # ── Chunk entire question area by question number boundaries ─
    ak_pos = content.find("ANSWER KEY")
    question_area = content[:ak_pos] if ak_pos != -1 else content

    # Build section range map: {section_id: (q_start, q_end, heading)}
    sections = extract_sections(content)
    log(f"  Sections found: {len(sections)}")
    section_ranges = {}  # section_id -> (q_min, q_max)
    for s in sections:
        nums = [int(m) for m in re.findall(r'\*\*\s*(\d+)\.', s["text"])]
        if nums:
            section_ranges[s["section_id"]] = (min(nums), max(nums), s["heading"])
            log(f"    • [{s['section_id']}]  '{s['heading']}'  Q{min(nums)}..Q{max(nums)}")

    # Chunk the WHOLE question area by question number boundaries
    total_detected = count_questions_in_text(question_area)
    log(f"\n  🔍 Total questions detected in file: ~{total_detected}")

    chunks = chunk_by_questions(question_area, questions_per_chunk=12)
    log(f"  ✂  Split into {len(chunks)} chunks of ~12 questions each")

    model    = genai.GenerativeModel(MODEL_NAME)
    stem     = Path(md_path).stem
    chap_dir = Path(md_path).parent
    sec_dir  = chap_dir / "sections"

    all_questions = []
    global_q_num  = 0

    for cidx, chunk in enumerate(chunks):
        chunk_q_count = count_questions_in_text(chunk)
        chunk_label   = f"Chunk {cidx+1}/{len(chunks)} (~{chunk_q_count} questions)"
        log(f"\n{DIVIDER}")
        log(f"  {chunk_label}  |  {len(chunk):,} chars")
        log(DIVIDER)

        prompt = build_prompt(
            section_heading="Full Chapter",
            section_text=chunk,
            answer_key_text=answer_key_text,
            source_info=source_info,
            chunk_info=chunk_label
        )

        # ── Print full prompt ─────────────────────────────────
        log_prompt(prompt, label=f"PROMPT → {chunk_label}")

        # ── Call API ──────────────────────────────────────────
        raw = call_api(model, prompt)
        if raw is None:
            log("     [✗] API returned nothing after retries.")
            continue

        log_response_preview(raw)

        questions = safe_json_parse(raw)
        if not questions:
            log("     [✗] Could not parse any questions. Saving raw response for debug.")
            dbg = chap_dir / f"_debug_chunk{cidx}.txt"
            dbg.write_text(raw, encoding="utf-8")
            log(f"     → Debug file: {dbg.name}")
            time.sleep(2)
            continue

        log(f"     [✓] Parsed {len(questions)}/{chunk_q_count} expected questions.")

        # Stamp sequential IDs and verify answers
        for q in questions:
            global_q_num += 1
            q["id"] = f"q{global_q_num}"

        questions = stamp_questions(questions, source_info, answers)
        all_questions.extend(questions)

        time.sleep(1.5)

    # ── Save combined JSON ────────────────────────────────────
    if not all_questions:
        log("\n  [✗] No questions extracted from this file.")
        return

    # Re-number sequentially
    for i, q in enumerate(all_questions):
        q["id"] = f"q{i+1}"

    # ── Save per-section JSON by q-number range ───────────────
    sec_dir.mkdir(parents=True, exist_ok=True)
    for sec_id, (q_min, q_max, heading) in section_ranges.items():
        sec_qs = [q for q in all_questions if _q_in_range(q, q_min, q_max, all_questions)]
        if sec_qs:
            save_section_json(
                questions=sec_qs,
                out_dir=sec_dir,
                stem=stem,
                section_id=sec_id,
                source_info=source_info,
                section_heading=heading
            )

    combined = {
        "metadata": {
            "subject":         source_info["subject"],
            "chapter":         source_info["chapter"],
            "chapter_number":  source_info["chapter_number"],
            "source_book":     source_info["source_book"],
            "total_questions": len(all_questions),
            "schema_version":  "2.0",
            "features":        ["latex_support", "image_support", "polymorphic_types"],
            "extracted_at":    datetime.now().isoformat()
        },
        "questions": all_questions
    }

    combined_path = chap_dir / f"{stem}_questions.json"
    combined_path.write_text(
        json.dumps(combined, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    log(f"\n{HDIVIDER}")
    log(f"  ✅ DONE — {len(all_questions)} total questions extracted")
    log(f"  Combined JSON : {combined_path}")
    log(f"  Per-section   : {sec_dir}")
    log(HDIVIDER)
    return combined_path

def _q_in_range(q: dict, q_min: int, q_max: int, all_questions: list) -> bool:
    """Assign question to section by its sequential position among all_questions."""
    try:
        idx = int(q["id"].lstrip("q"))
        return q_min <= idx <= q_max
    except (ValueError, KeyError):
        return False


# ── Main ──────────────────────────────────────────────────────
def main():
    if len(sys.argv) > 1:
        process_file(sys.argv[1])
    else:
        md_files = glob.glob(os.path.join(ROOT_DIR, "**", "*.md"), recursive=True)
        targets  = [f for f in md_files if "_meta" not in f.lower()]
        log(f"Batch mode: {len(targets)} markdown files found under {ROOT_DIR}")
        for f in sorted(targets):
            process_file(f)
            time.sleep(2)

if __name__ == "__main__":
    main()
