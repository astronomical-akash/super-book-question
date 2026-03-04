# NEET Question Bank JSON Schema 2.0
## Enhanced with LaTeX Support and Image Metadata

---

## Overview

This schema extends the polymorphic NEET question structure with:
- **LaTeX rendering support** for mathematical equations and symbols
- **Image metadata** for questions and options with image identification
- **Dual text representation** (plain text + LaTeX) for flexibility
- **Media support** for diagram-based questions

---

## Schema Structure

### 1. Metadata Section

```json
{
  "metadata": {
    "subject": "string",              // "Physics", "Chemistry", "Botany", "Zoology"
    "chapter": "string",              // Chapter name
    "total_questions": "number",      // Total count of questions
    "schema_version": "string",       // "2.0" - Current version
    "features": ["array"]             // ["latex_support", "image_support", "polymorphic_types"]
  }
}
```

---

## 2. Question Base Structure

Every question object contains these core fields:

```json
{
  "id": "string",                     // Unique identifier (e.g., "q1", "q2")
  "type": "string",                   // "standard", "assertion_reason", "match_the_following", "statement_based", "diagram_based"
  "subject": "string",                // Subject area
  "chapter": "string",                // Chapter/topic
  "difficulty": "string",             // "Easy", "Medium", "Hard"
  "marks": {
    "correct": 4,                     // Points for correct answer
    "incorrect": -1                   // Points for incorrect answer
  },
  "has_image": "boolean",             // Whether question contains image
  "media": {                          // Media object (if has_image = true)
    "type": "string",                 // "image", "diagram"
    "url": "string",                  // Path to media file
    "alt_text": "string"              // Accessibility description
  } or null,
  "question_text": "string",          // Plain text version of question
  "question_latex": "string",         // LaTeX-formatted version
  "options": [                        // Array of answer options
    {
      "id": "string",                 // "a", "b", "c", "d"
      "text": "string",                // Plain text option
      "latex": "string",              // LaTeX-formatted option
      "has_image": "boolean",         // Whether option contains image
      "image": {                      // Image metadata (if has_image = true)
        "type": "string",             // "image", "diagram", "graph"
        "url": "string",              // Path to image
        "alt_text": "string"          // Accessibility description
      } or null
    }
  ],
  "answer": "string",                 // Correct answer ID (e.g., "a")
  "explanation": "string",            // Plain text explanation
  "explanation_latex": "string",      // LaTeX-formatted explanation
  "source": "string"                  // Exam source (e.g., "NEET 2019")
}
```

---

## 3. Image Support Details

### Question-Level Images

```json
{
  "has_image": true,
  "media": {
    "type": "image",
    "url": "/assets/images/chemistry/freundlich_isotherm_graph.png",
    "alt_text": "Freundlich adsorption isotherm plot showing log(x/m) vs log P"
  }
}
```

### Option-Level Images (for Identification Questions)

```json
{
  "options": [
    {
      "id": "a",
      "text": "Male reproductive system - Part A",
      "latex": "Male reproductive system - Part A",
      "has_image": true,
      "image": {
        "type": "diagram",
        "url": "/assets/images/biology/male_repro_a.png",
        "alt_text": "Labeled diagram showing vas deferens"
      }
    }
  ]
}
```

---

## 4. LaTeX Field Naming Convention

| Field | Plain Text | LaTeX |
|-------|-----------|-------|
| Question | `question_text` | `question_latex` |
| Option | `text` | `latex` |
| Explanation | `explanation` | `explanation_latex` |

**Note:** All LaTeX should use inline format with `$...$` for inline equations and `$$...$$` for display equations.

---

## 5. Mathematical LaTeX Examples

### Fractions and Exponents
```latex
$\frac{x}{m} = kp^{1/n}$         // Freundlich equation
$$\frac{x}{m} = kp^{0.3}$$       // Display format
```

### Greek Letters and Symbols
```latex
$\Delta G$                        // Delta G
$\Delta H < 0$                    // Less than
$\Delta S < 0$                    // Less than
$0 < \frac{1}{n} < 1$           // Range notation
$\in [0,1]$                      // Element of set
```

### Logarithms
```latex
$\log(x/m)$                      // Logarithm of fraction
$\log k$                         // Logarithm of constant
$$\log\left(\frac{x}{m}\right) = \log k + \frac{1}{n} \log P$$
```

---

## 6. Question Type Examples

### Type A: Standard MCQ with LaTeX

```json
{
  "id": "q1",
  "type": "standard",
  "has_image": false,
  "media": null,
  "question_text": "Which represents Freundlich isotherm?",
  "question_latex": "Which represents Freundlich isotherm $\\frac{x}{m} = kp^{1/n}$?",
  "options": [
    {
      "id": "a",
      "text": "x/m = kp^0.3",
      "latex": "$$\\frac{x}{m} = kp^{0.3}$$",
      "has_image": false,
      "image": null
    }
  ]
}
```

### Type B: Diagram-Based with Option Images

```json
{
  "id": "q_diagram",
  "type": "diagram_based",
  "has_image": true,
  "media": {
    "type": "diagram",
    "url": "/assets/images/biology/male_reproductive_system.png",
    "alt_text": "Male reproductive system diagram"
  },
  "question_text": "Identify parts A, B, C",
  "question_latex": "Identify parts $A$, $B$, $C$",
  "options": [
    {
      "id": "a",
      "text": "A-Vas deferens, B-Seminal vesicle, C-Prostate",
      "latex": "$A$-Vas deferens, $B$-Seminal vesicle, $C$-Prostate",
      "has_image": false,
      "image": null
    }
  ]
}
```

---

## 7. Rendering Guidelines

### For Frontend Implementation

#### 1. **Detect LaTeX Content**
```javascript
const hasLatex = question.question_latex.includes('$');
```

#### 2. **Render with MathJax or KaTeX**
```javascript
// Include MathJax CDN
<script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
<script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>

// Render question
<div className="question">
  {hasLatex ? 
    <div dangerouslySetInnerHTML={{__html: question.question_latex}} /> :
    <p>{question.question_text}</p>
  }
</div>
```

#### 3. **Handle Images**
```javascript
if (question.has_image && question.media) {
  <img src={question.media.url} alt={question.media.alt_text} />
}

if (option.has_image && option.image) {
  <img src={option.image.url} alt={option.image.alt_text} />
}
```

---

## 8. File Format Reference

| Element | Format | Example |
|---------|--------|---------|
| Inline equation | `$...$` | `$\frac{x}{m}$` |
| Display equation | `$$...$$` | `$$\Delta G = -RT \ln K$$` |
| Fraction | `\frac{numerator}{denominator}` | `\frac{1}{n}` |
| Subscript | `_{index}` | `x_{2}` |
| Superscript | `^{power}` | `p^{1/n}` |
| Greek letter | `\Delta`, `\Sigma`, etc. | `\Delta G` |
| Comparison | `<`, `>`, `\leq`, `\geq` | `\Delta S < 0` |

---

## 9. Complete Example: Question with All Features

```json
{
  "id": "q6",
  "type": "standard",
  "subject": "Chemistry",
  "chapter": "Adsorption",
  "difficulty": "Medium",
  "marks": {
    "correct": 4,
    "incorrect": -1
  },
  "has_image": true,
  "media": {
    "type": "image",
    "url": "/assets/images/chemistry/freundlich_plot.png",
    "alt_text": "Log-log plot of Freundlich adsorption isotherm"
  },
  "question_text": "A plot of log(x/m) versus log P gives a straight line. Slope equals",
  "question_latex": "A plot of $\\log(x/m)$ versus $\\log P$ gives a straight line. Slope equals",
  "options": [
    {
      "id": "a",
      "text": "log k",
      "latex": "$\\log k$",
      "has_image": false,
      "image": null
    },
    {
      "id": "d",
      "text": "1/n",
      "latex": "$\\frac{1}{n}$",
      "has_image": false,
      "image": null
    }
  ],
  "answer": "d",
  "explanation": "From x/m = kp^(1/n), taking log gives: log(x/m) = log k + (1/n) log P. Comparing with y = c + mx, slope = 1/n.",
  "explanation_latex": "From $\\frac{x}{m} = kp^{1/n}$, taking log gives: $$\\log\\left(\\frac{x}{m}\\right) = \\log k + \\frac{1}{n} \\log P$$. Comparing with $y = c + mx$, slope $= \\frac{1}{n}$.",
  "source": "NEET 2006"
}
```

---

## 10. Validation Checklist

Before deployment, verify:

- [ ] All questions have unique IDs
- [ ] `has_image` boolean matches presence of `media`/`image` objects
- [ ] All LaTeX is properly escaped (backslashes are `\\`)
- [ ] Image URLs are valid and accessible
- [ ] All options have `has_image` field
- [ ] Answer ID exists in options array
- [ ] `explanation_latex` properly formatted
- [ ] Marks object contains both `correct` and `incorrect`
- [ ] Difficulty is one of: "Easy", "Medium", "Hard"
- [ ] Type is one of polymorphic types

---

## 11. Version History

| Version | Date | Changes |
|---------|------|---------|
| 2.0 | 2026 | Added LaTeX support, image metadata for Q&O, dual text representation |
| 1.0 | 2025 | Initial polymorphic schema with base structure |

