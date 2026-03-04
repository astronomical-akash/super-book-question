# NEET Question Bank Schema - Quick Reference Guide

## Visual Type Comparison

```
┌─────────────────────────────────────────────────────────────────┐
│ TYPE A: STANDARD MCQ                                            │
├─────────────────────────────────────────────────────────────────┤
│ Question Text / Question LaTeX                                   │
│                                                                  │
│ ○ Option A text/latex                                           │
│ ○ Option B text/latex                                           │
│ ○ Option C text/latex  ← Correct                                │
│ ○ Option D text/latex                                           │
│                                                                  │
│ Use: Direct questions with 4 options                            │
│ Complexity: ⭐ Low                                              │
│ Time: 1-2 min                                                   │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ TYPE B: ASSERTION-REASON                                        │
├─────────────────────────────────────────────────────────────────┤
│ ┌──────────────────────────────────────────────────┐            │
│ │ ASSERTION: Statement about a concept            │            │
│ └──────────────────────────────────────────────────┘            │
│                                                                  │
│ ┌──────────────────────────────────────────────────┐            │
│ │ REASON: Explanation or cause                     │            │
│ └──────────────────────────────────────────────────┘            │
│                                                                  │
│ ○ Both A & R true + R explains A  ← Often correct              │
│ ○ Both A & R true, R doesn't explain A                         │
│ ○ A true, R false                                              │
│ ○ A false, R true                                              │
│                                                                  │
│ Use: Concept relationships & explanations                      │
│ Complexity: ⭐⭐ Medium                                         │
│ Time: 2-3 min                                                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ TYPE C: MATCH THE FOLLOWING                                     │
├─────────────────────────────────────────────────────────────────┤
│ LIST-I              │  Matching  │  LIST-II                      │
│ ─────────────────────────────────────────────────               │
│ A: Concept 1    ←  ──────────→  i: Property 1                   │
│ B: Concept 2    ←  ──────────→  ii: Property 2                  │
│ C: Concept 3    ←  ──────────→  iii: Property 3                 │
│ D: Concept 4    ←  ──────────→  iv: Property 4                 │
│                                                                  │
│ ○ A-ii, B-iii, C-iv, D-i  ← Correct                            │
│ ○ A-i, B-ii, C-iii, D-iv                                       │
│ ○ Other combinations...                                         │
│                                                                  │
│ Use: Concept relationships, property matching                  │
│ Complexity: ⭐⭐⭐ High                                         │
│ Time: 3-5 min                                                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ TYPE D: STATEMENT BASED                                         │
├─────────────────────────────────────────────────────────────────┤
│ Statement I:   [True/False statement about concept]             │
│ Statement II:  [True/False statement about concept]             │
│ Statement III: [True/False statement about concept]             │
│ Statement IV:  [True/False statement about concept] (optional)  │
│                                                                  │
│ Question: How many of the above statements are correct?         │
│                                                                  │
│ ○ Only one                                                      │
│ ○ Only two                                                      │
│ ○ All three  ← Correct                                          │
│ ○ None                                                          │
│                                                                  │
│ Use: Test multiple concepts, identify misconceptions           │
│ Complexity: ⭐⭐ Medium-High                                    │
│ Time: 2-3 min                                                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│ TYPE E: DIAGRAM BASED                                           │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│          ┌───────────────────────┐                              │
│          │  DIAGRAM / IMAGE      │  ← has_image: true           │
│          │  (molecules, apparatus,│   media: {...}              │
│          │   graphs, structures) │                              │
│          └───────────────────────┘                              │
│                                                                  │
│ Question: Identify labeled parts / interpret graph              │
│                                                                  │
│ ○ Option A (may have image)  ← Correct                          │
│ ○ Option B (may have image)                                     │
│ ○ Option C (no image)                                           │
│ ○ Option D (no image)                                           │
│                                                                  │
│ Use: Visual interpretation, structure identification           │
│ Complexity: ⭐⭐⭐ High                                         │
│ Time: 2-4 min                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## JSON Structure Checklist

### ✓ For EVERY Question
- [ ] `id`: Unique identifier (q1, q2, ...)
- [ ] `type`: One of 5 types
- [ ] `subject`: Physics/Chemistry/Botany/Zoology
- [ ] `chapter`: Chapter name
- [ ] `difficulty`: Easy/Medium/Hard
- [ ] `marks`: {correct: 4, incorrect: -1}
- [ ] `has_image`: true/false
- [ ] `media`: null or {...}
- [ ] `answer`: a/b/c/d (or Roman numerals for matches)
- [ ] `explanation` + `explanation_latex`
- [ ] `source`: NEET year

### ✓ For Standard MCQ
- [ ] `question_text` & `question_latex`
- [ ] `options[]` with id, text, latex, has_image, image

### ✓ For Assertion-Reason
- [ ] `assertion` & `assertion_latex`
- [ ] `reason` & `reason_latex`
- [ ] `options[]` (use standard A-R options)

### ✓ For Match the Following
- [ ] `columns.list_1[]` (A, B, C, D...)
- [ ] `columns.list_2[]` (i, ii, iii, iv...)
- [ ] `options[]` showing combinations (A-ii, B-iii...)

### ✓ For Statement Based
- [ ] `statements[]` with id (I, II, III, IV)
- [ ] `sub_question`: The counting/selection question
- [ ] `options[]` (Only one, Only two, All three, None)

### ✓ For Diagram Based
- [ ] `has_image: true`
- [ ] `media`: {type, url, alt_text}
- [ ] `options[]` can have image property for identification Qs

---

## LaTeX Syntax Quick Ref

| Math Element | LaTeX | Rendered |
|--------------|-------|----------|
| Fraction | `\frac{a}{b}` | $\frac{a}{b}$ |
| Exponent | `x^{2}` | $x^{2}$ |
| Subscript | `x_{i}` | $x_{i}$ |
| Delta | `\Delta` | $\Delta$ |
| Less than | `<` | $<$ |
| Less or equal | `\leq` | $\leq$ |
| Element of | `\in` | $\in$ |
| Set notation | `[0,1]` | $[0,1]$ |
| Logarithm | `\log` | $\log$ |
| Implies | `\Rightarrow` | $\Rightarrow$ |

**Usage**:
- Inline: `$...$` → renders in text line
- Display: `$$...$$` → renders on separate line

---

## Field Reference Table

| Field | Type | Required | Options/Values |
|-------|------|----------|-----------------|
| id | string | ✓ | q1, q2, ... |
| type | string | ✓ | standard, assertion_reason, match_the_following, statement_based, diagram_based |
| subject | string | ✓ | Physics, Chemistry, Botany, Zoology |
| chapter | string | ✓ | Any chapter name |
| difficulty | string | ✓ | Easy, Medium, Hard |
| marks.correct | number | ✓ | Usually 4 |
| marks.incorrect | number | ✓ | Usually -1 |
| has_image | boolean | ✓ | true, false |
| media | object/null | ✓ | null or {type, url, alt_text} |
| question_text | string | ✓ (except A-R) | Plain text |
| question_latex | string | ✓ (except A-R) | LaTeX formatted |
| assertion | string | ✓ (A-R only) | Assertion statement |
| reason | string | ✓ (A-R only) | Reason statement |
| columns | object | ✓ (Match only) | {list_1: [], list_2: []} |
| statements | array | ✓ (Statement only) | Array of {id, text, latex} |
| sub_question | string | ✓ (Statement only) | The question text |
| options | array | ✓ | Array of {id, text, latex, has_image, image} |
| answer | string | ✓ | a, b, c, d, or combination |
| explanation | string | ✓ | Plain text explanation |
| explanation_latex | string | ✓ | LaTeX formatted explanation |
| source | string | ✓ | NEET year or exam name |

---

## File Structure Summary

### Metadata Object
```json
{
  "metadata": {
    "subject": "Chemistry",
    "chapters": ["Ch1", "Ch2"],
    "total_questions": 15,
    "schema_version": "2.0",
    "features": ["latex_support", "image_support"],
    "question_types": ["standard", "assertion_reason", ...]
  }
}
```

### Question Object (Simplified)
```json
{
  "id": "q1",
  "type": "standard",
  "subject": "Chemistry",
  "chapter": "Adsorption",
  "difficulty": "Medium",
  "marks": {"correct": 4, "incorrect": -1},
  "has_image": false,
  "media": null,
  "question_text": "...",
  "question_latex": "...",
  "options": [
    {"id": "a", "text": "...", "latex": "...", "has_image": false, "image": null},
    {"id": "b", "text": "...", "latex": "...", "has_image": false, "image": null},
    {"id": "c", "text": "...", "latex": "...", "has_image": false, "image": null},
    {"id": "d", "text": "...", "latex": "...", "has_image": false, "image": null}
  ],
  "answer": "a",
  "explanation": "...",
  "explanation_latex": "...",
  "source": "NEET 2019"
}
```

---

## Content Guidelines

### Difficulty Distribution (Recommended)
- **Easy**: 20-30% (Build confidence)
- **Medium**: 50-60% (Main assessment)
- **Hard**: 10-20% (Challenge questions)

### Question Type Distribution (Recommended)
- **Standard MCQ**: 40-50% (Foundation)
- **Assertion-Reason**: 15-20% (Logic)
- **Match**: 10-15% (Relationships)
- **Statement**: 15-20% (Comprehensive)
- **Diagram**: 10-15% (Application)

### LaTeX Best Practices
✓ Always escape backslashes: `\\` in JSON
✓ Use proper fractions: `\frac{1}{n}` not `1/n`
✓ Use proper Greek: `\Delta` not Δ directly
✓ Group exponents: `x^{1/n}` not `x^1/n`
✓ Use display mode for complex equations: `$$...$$`
✓ Inline simple expressions: `$...$`

### Image Best Practices
✓ Use relative paths: `/assets/images/chemistry/...`
✓ Provide descriptive alt_text for accessibility
✓ Support multiple formats: diagram, graph, image, structure
✓ Include option images for identification questions
✓ Ensure all image URLs are valid and accessible

---

## Validation Checklist

Before deployment, verify:

```
STRUCTURAL
□ Valid JSON (test with jsonlint)
□ Metadata block present
□ All questions have unique IDs
□ No orphaned or extra commas

CONTENT
□ Answer ID exists in options
□ has_image matches media presence
□ All options have has_image field
□ Difficulty ∈ {Easy, Medium, Hard}
□ Type ∈ {standard, assertion_reason, match_the_following, statement_based, diagram_based}

LATEX
□ All backslashes escaped (\\)
□ Dollar signs properly placed
□ Fractions use \frac
□ Greek letters use proper LaTeX
□ No orphaned $ or $$

QUESTIONS
□ Standard: question_text + options
□ A-R: assertion + reason + standard options
□ Match: columns + option combinations
□ Statement: statements + sub_question
□ Diagram: has_image + media

METADATA
□ Total_questions matches actual count
□ Chapters listed are used in questions
□ Question types listed are present
```

---

## Quick Type Identifier

**Use this decision tree:**

```
Does the question have a diagram/image?
├─ YES → Type E (Diagram Based)
└─ NO
   ├─ Has two related statements (A and R)?
   │  └─ YES → Type B (Assertion-Reason)
   │
   ├─ Asks to match items from two lists?
   │  └─ YES → Type C (Match the Following)
   │
   ├─ Has 2-4 statements with a counting/selection question?
   │  └─ YES → Type D (Statement Based)
   │
   └─ Single question with 4 options?
      └─ YES → Type A (Standard MCQ)
```

---

## File Size Reference

| Size | Question Count | Est. Questions | Usage |
|------|----------------|-----------------|-------|
| ~50 KB | ~3-5 | Single topic quiz |
| ~200 KB | ~15-20 | Chapter review |
| ~500 KB | ~50-60 | Full subject |
| ~5 MB | ~500-700 | Complete exam prep |

---

## Common Mistakes & Fixes

| ❌ Mistake | ✓ Fix |
|-----------|-------|
| `"type": "mcq"` | `"type": "standard"` |
| `"answer": "Option A"` | `"answer": "a"` |
| `"has_image": false, "media": {...}` | Make them consistent |
| `$\Delta G$ is negative` (no escape) | `$\\Delta G$ is negative` |
| Missing `explanation_latex` | Always provide both text versions |
| `"options": {}` instead of `[]` | Options must be array |
| Image URL: `assets/image.png` | Must be `/assets/image.png` |
| All 4 statements in Statement type | Use 3-4 statements maximum |
| Missing `id` in column items | Every item needs id field |

---

## Integration Checklist

For frontend/backend teams:

```javascript
// 1. Parse JSON
const questions = JSON.parse(jsonData);

// 2. Validate structure
questions.forEach(q => {
  assert(q.id, 'Missing ID');
  assert(q.type, 'Missing type');
  assert(q.answer, 'Missing answer');
  assert(q.options, 'Missing options');
  assert(q.options.some(o => o.id === q.answer), 'Answer not in options');
});

// 3. Render based on type
questions.forEach(q => {
  switch(q.type) {
    case 'standard': renderStandard(q); break;
    case 'assertion_reason': renderAR(q); break;
    case 'match_the_following': renderMatch(q); break;
    case 'statement_based': renderStatement(q); break;
    case 'diagram_based': renderDiagram(q); break;
  }
});

// 4. Handle LaTeX
if (q.question_latex?.includes('$')) {
  MathJax.typesetPromise([element]);
}

// 5. Load images
if (q.has_image && q.media) {
  loadImage(q.media.url);
}
```

