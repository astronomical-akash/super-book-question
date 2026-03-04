NEET Question Bank JSON Schema Outline

To handle the diverse question types in NEET, the database should use a Polymorphic Schema. Every question shares a Base structure (ID, topic, difficulty, correct answer, explanation), but includes specific fields based on its type.

1. The Base Schema (Common to all questions)

Every question object in the JSON array will contain these standard fields:

{
  "id": "string",                  // Unique identifier
  "type": "string",                // Enumeration: "standard", "assertion_reason", "match_the_following", "statement_based", "diagram_based"
  "subject": "string",             // "Physics", "Chemistry", "Botany", "Zoology"
  "chapter": "string",             // e.g., "The s-Block Elements"
  "difficulty": "string",          // "Easy", "Medium", "Hard"
  "marks": {
    "correct": 4,
    "incorrect": -1
  },
  "answer": "string",              // The ID of the correct option (e.g., "a", "b", "c", "d")
  "explanation": "string",         // HTML or Markdown string explaining the solution
  "options": [                     // Array of options (present in almost all types)
    { "id": "a", "text": "Option 1" },
    { "id": "b", "text": "Option 2" },
    { "id": "c", "text": "Option 3" },
    { "id": "d", "text": "Option 4" }
  ]
}


2. Specific Question Types

Type A: Standard MCQ

The most common format. Requires only a question_text.

{
  "id": "q1",
  "type": "standard",
  "subject": "Chemistry",
  "chapter": "s-Block Elements",
  "question_text": "Which compound will show the highest lattice energy?",
  "options": [
    { "id": "a", "text": "RbF" },
    { "id": "b", "text": "CsF" },
    { "id": "c", "text": "NaF" },
    { "id": "d", "text": "KF" }
  ],
  "answer": "c",
  "explanation": "Smaller the size of the cation, higher is the lattice energy. Na+ is the smallest."
}


Type B: Assertion-Reason (A-R)

Instead of a single question text, this type requires an assertion and a reason string. The options are usually standardized but can be customized.

{
  "id": "q2",
  "type": "assertion_reason",
  "subject": "Physics",
  "chapter": "Kinematics",
  "assertion": "A body can have zero velocity and non-zero acceleration.",
  "reason": "At the highest point of a vertical throw, velocity is zero but acceleration due to gravity acts downwards.",
  "options": [
    { "id": "a", "text": "Both A and R are true and R is the correct explanation of A" },
    { "id": "b", "text": "Both A and R are true but R is NOT the correct explanation of A" },
    { "id": "c", "text": "A is true but R is false" },
    { "id": "d", "text": "A is false but R is true" }
  ],
  "answer": "a",
  "explanation": "At the peak of the trajectory, the object momentarily stops (v=0), but gravity (a = 9.8 m/s²) continuously acts on it."
}


Type C: Match the Following (Matrix / Column)

This requires defining the columns/lists so the UI can render them side-by-side in a table layout before showing the options.

{
  "id": "q3",
  "type": "match_the_following",
  "subject": "Chemistry",
  "chapter": "s-Block Elements",
  "question_text": "Match List-I with List-II and select the correct answer:",
  "columns": {
    "list_1": [
      { "id": "A", "text": "Plaster of Paris" },
      { "id": "B", "text": "Epsomite" }
    ],
    "list_2": [
      { "id": "i", "text": "MgSO4·7H2O" },
      { "id": "ii", "text": "CaSO4·1/2H2O" }
    ]
  },
  "options": [
    { "id": "a", "text": "A-ii, B-i" },
    { "id": "b", "text": "A-i, B-ii" }
  ],
  "answer": "a",
  "explanation": "Plaster of Paris is CaSO4·1/2H2O and Epsomite is MgSO4·7H2O."
}


Type D: Statement Based

Often asks to identify "How many statements are correct?" or "Which of the following are incorrect?". Requires an array of statements.

{
  "id": "q4",
  "type": "statement_based",
  "subject": "Biology",
  "chapter": "Cell Cycle",
  "question_text": "Read the following statements carefully:",
  "statements": [
    { "id": "I", "text": "Meiosis involves two sequential cycles of nuclear and cell division." },
    { "id": "II", "text": "Meiosis I is initiated after the parental chromosomes have replicated." },
    { "id": "III", "text": "Four haploid cells are formed at the end of meiosis II." }
  ],
  "sub_question": "How many of the above statements are correct?",
  "options": [
    { "id": "a", "text": "Only one" },
    { "id": "b", "text": "Only two" },
    { "id": "c", "text": "All three" },
    { "id": "d", "text": "None" }
  ],
  "answer": "c",
  "explanation": "All the given statements regarding Meiosis are completely correct according to NCERT."
}


Type E: Diagram / Image Based

Requires an image source. Often asks to label parts (A, B, C, D) corresponding to a diagram.

{
  "id": "q5",
  "type": "diagram_based",
  "subject": "Biology",
  "chapter": "Human Reproduction",
  "question_text": "Identify the parts labelled A, B, and C in the given diagram of the male reproductive system:",
  "media": {
    "type": "image",
    "url": "/assets/images/biology/male_repro.png",
    "alt_text": "Male reproductive system cross-section"
  },
  "options": [
    { "id": "a", "text": "A-Vas deferens, B-Seminal vesicle, C-Prostate" },
    { "id": "b", "text": "A-Ureter, B-Prostate, C-Seminal vesicle" },
    { "id": "c", "text": "A-Vas deferens, B-Prostate, C-Bulbourethral gland" },
    { "id": "d", "text": "A-Ureter, B-Seminal vesicle, C-Prostate" }
  ],
  "answer": "a",
  "explanation": "Part A carries sperm from the epididymis (Vas deferens). Part B is the seminal vesicle, and C is the prostate gland located just below the bladder."
}
