# Comprehensive NEET Question Bank - JSON Schema Examples
## All 5 Question Types with LaTeX & Image Support

---

## Overview

This document provides detailed examples of all 5 question types supported by the enhanced NEET question bank schema. The dataset includes 15 questions covering Chemistry topics (Adsorption, Surface Chemistry, Kinetics) with varying difficulty levels.

---

## Question Type Distribution

| Type | Count | Examples | Difficulty Range |
|------|-------|----------|-------------------|
| **Type A: Standard MCQ** | 4 | Q1, Q2, Q12, Q13 | Easy to Medium |
| **Type B: Assertion-Reason** | 3 | Q3, Q4, Q15 | Medium to Hard |
| **Type C: Match the Following** | 2 | Q5, Q6 | Medium to Hard |
| **Type D: Statement Based** | 3 | Q7, Q8, Q14 | Medium to Hard |
| **Type E: Diagram Based** | 3 | Q9, Q10, Q11 | Medium to Hard |
| **TOTAL** | **15** | - | - |

---

## TYPE A: STANDARD MCQ

### Purpose
Single question with 4 multiple choice options. Most straightforward format.

### Structure
```json
{
  "id": "string",
  "type": "standard",
  "question_text": "string",
  "question_latex": "string",
  "options": [
    {
      "id": "a",
      "text": "string",
      "latex": "string",
      "has_image": false/true,
      "image": null or {...}
    }
  ],
  "answer": "a",
  "explanation": "string",
  "explanation_latex": "string"
}
```

### Examples from Dataset

#### Q1: Standard MCQ with LaTeX Equations
- **Topic**: Adsorption
- **Difficulty**: Medium
- **LaTeX Focus**: Mathematical equations for isotherms
- **Feature**: All options contain mathematical formulas

**Question**: *The correct option representing a Freundlich adsorption isotherm is*

**Options**:
- a) $$\frac{x}{m} = kp^{0.3}$$ ✓ **CORRECT**
- b) $$\frac{x}{m} = kp^{2.5}$$
- c) $$\frac{x}{m} = kp^{-0.5}$$
- d) $$\frac{x}{m} = kp^{-1}$$

**Answer**: a | **Source**: Odisha NEET 2019

---

#### Q2: Standard MCQ with Greek Symbols
- **Topic**: Surface Chemistry
- **Difficulty**: Easy
- **LaTeX Focus**: Thermodynamic symbols (Δ)
- **Feature**: Multiple thermodynamic parameters

**Question**: *Which one of the following characteristics is associated with adsorption?*

**Options**:
- a) $\Delta G$ and $\Delta H$ are negative but $\Delta S$ is positive
- b) $\Delta G$ and $\Delta S$ are negative but $\Delta H$ is positive
- c) $\Delta G$ is negative but $\Delta H$ and $\Delta S$ are positive
- d) $\Delta G$, $\Delta H$, and $\Delta S$ are all negative ✓ **CORRECT**

**Answer**: d | **Source**: NEET-I 2016

---

#### Q12: Standard MCQ with Graph/Image
- **Topic**: Adsorption
- **Difficulty**: Medium
- **Has Image**: true
- **Media Type**: graph
- **Feature**: References accompanying visual diagram

**Question**: *A plot of $\log(x/m)$ versus $\log P$ for the adsorption of a gas on a solid gives a straight line with slope equal to:*

**Options**:
- a) $\log k$
- b) $-\log k$
- c) $n$
- d) $\frac{1}{n}$ ✓ **CORRECT**

**Answer**: d | **Source**: NEET 2006, 1994 | **Image**: /assets/images/chemistry/log_plot_freundlich.png

---

## TYPE B: ASSERTION-REASON

### Purpose
Two statements: an Assertion (A) and a Reason (R). Student must evaluate both truth and relationship.

### Structure
```json
{
  "id": "string",
  "type": "assertion_reason",
  "assertion": "string",
  "assertion_latex": "string",
  "reason": "string",
  "reason_latex": "string",
  "options": [
    {
      "id": "a",
      "text": "Both A and R are true and R is the correct explanation of A",
      "latex": "Both A and R are true and R is the correct explanation of A",
      "has_image": false,
      "image": null
    },
    // ... options b, c, d follow standard format
  ],
  "answer": "a"
}
```

### Standard Options for Assertion-Reason
1. **Option a**: Both A and R true + R explains A (Most specific, correct answer often here)
2. **Option b**: Both A and R true - R doesn't explain A
3. **Option c**: A true, R false
4. **Option d**: A false, R true

### Examples from Dataset

#### Q3: A-R Question with Thermodynamics
- **Topic**: Adsorption
- **Difficulty**: Hard
- **Focus**: Temperature effect and Le Chatelier's principle

**Assertion**: *Adsorption is a spontaneous process and always decreases with increase in temperature.*

**Reason**: *Adsorption is an exothermic process. When temperature increases, the equilibrium shifts towards desorption according to Le Chatelier's principle.*

**Analysis**:
- A = TRUE ✓ (Adsorption is spontaneous, ΔG < 0)
- R = TRUE ✓ (Correct explanation of temperature effect)
- R explains A? = YES ✓ (Exothermic nature explains temperature sensitivity)

**Answer**: a | **Source**: NEET 2018

---

#### Q4: A-R Question with Activation Energy
- **Topic**: Surface Chemistry
- **Difficulty**: Medium
- **Focus**: Chemisorption vs Physical Adsorption

**Assertion**: *Chemisorption requires activation energy while physical adsorption does not.*

**Reason**: *In chemisorption, chemical bonds are formed between adsorbate and adsorbent, requiring energy to break existing bonds.*

**Analysis**:
- A = TRUE ✓ (Chemisorption has activation energy)
- R = TRUE ✓ (Bond formation requires bond breaking)
- R explains A? = YES ✓

**Answer**: a | **Source**: NEET 2017

---

#### Q15: A-R Question with Catalysis
- **Topic**: Kinetics
- **Difficulty**: Hard
- **Focus**: Catalyst mechanism

**Assertion**: *A catalyst lowers the activation energy of a reaction but does not appear in the overall reaction.*

**Reason**: *A catalyst participates in the reaction mechanism but is regenerated in the final step, so it is not consumed.*

**Answer**: a | **Source**: NEET 2015

---

## TYPE C: MATCH THE FOLLOWING

### Purpose
Match items from List-I with items in List-II. Common in NEET, tests concept relationships.

### Structure
```json
{
  "id": "string",
  "type": "match_the_following",
  "columns": {
    "list_1": [
      {"id": "A", "text": "string", "latex": "string"},
      {"id": "B", "text": "string", "latex": "string"}
    ],
    "list_2": [
      {"id": "i", "text": "string", "latex": "string"},
      {"id": "ii", "text": "string", "latex": "string"}
    ]
  },
  "options": [
    {
      "id": "a",
      "text": "A-ii, B-i, C-iii, D-iv",
      "latex": "A-ii, B-i, C-iii, D-iv"
    }
  ]
}
```

### Examples from Dataset

#### Q5: Match Types of Adsorption (Polymorphic Matching)
- **Topic**: Adsorption
- **Difficulty**: Hard
- **Combinations**: 4 items each (24 possible combinations)

**List-I (Concepts)**:
- A: Langmuir Isotherm
- B: Freundlich Isotherm
- C: Physical Adsorption
- D: Chemisorption

**List-II (Characteristics)**:
- i: ΔH = -200 to -400 kJ/mol, requires activation energy
- ii: Monolayer adsorption, equivalent sites
- iii: $\frac{x}{m} = kp^{1/n}$, multilayer adsorption
- iv: ΔH = -5 to -10 kJ/mol, reversible, no activation energy

**Matching**:
- A (Langmuir) → ii (Monolayer, equivalent sites)
- B (Freundlich) → iii (x/m = kp^(1/n), multilayer)
- C (Physical) → iv (Low ΔH, reversible)
- D (Chemisorption) → i (High ΔH, activation energy needed)

**Answer**: a (A-ii, B-iii, C-iv, D-i) | **Source**: NEET 2019

---

#### Q6: Match Colloidal Types
- **Topic**: Surface Chemistry
- **Difficulty**: Medium
- **Combinations**: 4 items each

**List-I (Colloid Types)**:
- A: Sol
- B: Gel
- C: Emulsion
- D: Foam

**List-II (Examples)**:
- i: Milk
- ii: Gold sol
- iii: Soap bubble
- iv: Jelly

**Correct Matching**:
- A (Sol: solid in liquid) → ii (Gold sol)
- B (Gel: liquid in solid) → iv (Jelly)
- C (Emulsion: liquid in liquid) → i (Milk)
- D (Foam: gas in liquid) → iii (Soap bubble)

**Answer**: a | **Source**: NEET 2018

---

## TYPE D: STATEMENT BASED

### Purpose
Multiple statements (2-4) with a sub-question asking "How many are correct?", "Which are incorrect?", etc.

### Structure
```json
{
  "id": "string",
  "type": "statement_based",
  "question_text": "string",
  "statements": [
    {
      "id": "I",
      "text": "string",
      "latex": "string"
    }
  ],
  "sub_question": "How many of the above statements are correct?",
  "options": [
    {
      "id": "a",
      "text": "Only one",
      "latex": "Only one"
    }
  ]
}
```

### Common Sub-Questions
- "How many of the above statements are correct?"
- "Which of the following are correct?"
- "Which statements are incorrect?"

### Examples from Dataset

#### Q7: Adsorption Statements (3 statements)
- **Topic**: Adsorption
- **Difficulty**: Medium
- **Statement Count**: 3
- **Question Type**: "How many correct?"

**Statements**:
- I) Adsorption is always spontaneous and exothermic in nature. ✓ **TRUE**
- II) Physical adsorption is reversible while chemisorption is irreversible. ✓ **TRUE**
- III) Entropy decreases during adsorption because molecules lose their freedom. ✓ **TRUE**

**Sub-question**: How many of the above statements are correct?

**Options**:
- a) Only one
- b) Only two
- c) All three ✓ **CORRECT**
- d) None

**Answer**: c | **Source**: NEET 2017

---

#### Q8: Kinetics Statements (4 statements)
- **Topic**: Kinetics
- **Difficulty**: Hard
- **Statement Count**: 4
- **Question Type**: "Which are correct?"

**Statements**:
- I) The rate of reaction depends only on temperature and not on pressure. ✗ **FALSE**
  - *Reason: Rate depends on concentration (via pressure) and temperature*
  
- II) Activation energy is the minimum energy required for reactants to form products. ✓ **TRUE**
  - *Correct definition*
  
- III) A catalyst increases the activation energy of a reaction to speed it up. ✗ **FALSE**
  - *Reason: Catalyst decreases activation energy*
  
- IV) The order of a reaction can be a fraction or zero. ✓ **TRUE**
  - *Zero order, fractional order reactions exist*

**Sub-question**: Which of the following are correct?

**Options**:
- a) Only II and IV ✓ **CORRECT**
- b) Only I and III
- c) Only II, III and IV
- d) All are correct

**Answer**: a | **Source**: NEET 2016

---

#### Q14: Colloid Statements (4 statements)
- **Topic**: Surface Chemistry
- **Difficulty**: Hard
- **Statement Count**: 4

**Statements** (All TRUE):
- I) Colloidal particles are larger than molecules but smaller than suspended particles. ✓
- II) Colloidal solutions show Tyndall effect due to light scattering. ✓
- III) Dialysis separates colloidal particles from dissolved ions. ✓
- IV) Zeta potential is electric potential between adsorbed layer and bulk liquid. ✓

**Answer**: c (All four) | **Source**: NEET 2019

---

## TYPE E: DIAGRAM BASED

### Purpose
Questions with accompanying image/diagram of apparatus, structures, or graphs. Student identifies labeled parts or analyzes visual information.

### Structure
```json
{
  "id": "string",
  "type": "diagram_based",
  "has_image": true,
  "media": {
    "type": "diagram",
    "url": "/assets/images/...",
    "alt_text": "description"
  },
  "question_text": "string",
  "options": [
    {
      "id": "a",
      "text": "string",
      "latex": "string",
      "has_image": true/false,
      "image": {...}  // Optional: can have images too
    }
  ]
}
```

### Examples from Dataset

#### Q9: Isotherm Curves Comparison
- **Topic**: Surface Chemistry
- **Difficulty**: Medium
- **Question Type**: Graph interpretation
- **Image Type**: diagram

**Media**: /assets/images/chemistry/adsorption_isotherm_curves.png

**Question**: *The figure shows two adsorption isotherms. Identify which is Langmuir and which is Freundlich:*

**Options**:
- a) Curve A is Langmuir (plateau), Curve B is Freundlich (curved) ✓ **CORRECT**
  - *Langmuir shows saturation (plateau at high P)*
  - *Freundlich shows continuous curve without clear saturation*
- b) Curve A is Freundlich, Curve B is Langmuir
- c) Both curves are Langmuir isotherms
- d) Both curves are Freundlich isotherms

**Answer**: a | **Source**: NEET 2019

---

#### Q10: Micelle Structure (With Option Images)
- **Topic**: Surface Chemistry
- **Difficulty**: Hard
- **Question Type**: Structure identification
- **Special Feature**: Options have images too!

**Media**: /assets/images/chemistry/micelle_structure.png (Main diagram)

**Question**: *The diagram shows a colloidal structure. Identify the labeled parts A, B, and C:*

**Options**:
- **a)** A-Hydrophobic tail (nonpolar), B-Hydrophilic head (polar), C-Water molecules ✓
  - **has_image**: true
  - **image_url**: /assets/images/chemistry/micelle_option_a.png
  
- **b)** A-Hydrophilic head, B-Hydrophobic tail, C-Water molecules
  - **has_image**: true
  - **image_url**: /assets/images/chemistry/micelle_option_b.png
  
- **c)** A-Water, B-Hydrophobic tail, C-Hydrophilic head
  - **has_image**: false
  
- **d)** A-Ionic core, B-Counterions, C-Water shell
  - **has_image**: false

**Answer**: a | **Source**: NEET 2018

**Learning Point**: In a micelle:
- Hydrophobic tails cluster together in center (away from water)
- Hydrophilic heads face outward (toward water)
- This minimizes contact between nonpolar regions and water

---

#### Q11: Energy Diagram (Reaction Pathway)
- **Topic**: Adsorption
- **Difficulty**: Hard
- **Question Type**: Energy profile analysis
- **Focus**: Comparing activation energies

**Media**: /assets/images/chemistry/energy_diagram_adsorption.png

**Question**: *The diagram shows energy changes during adsorption. Identify which curve represents chemisorption (C) and which represents physical adsorption (P):*

**Options**:
- a) Curve 1 is chemisorption (high $E_a$, low ΔH), Curve 2 is physical adsorption
  
- **b)** Curve 1 is chemisorption (high $E_a$, high $\Delta H$), Curve 2 is physical adsorption (low $E_a$, low $\Delta H$) ✓ **CORRECT**
  
- c) Curve 1 is physical adsorption, Curve 2 is chemisorption
  
- d) Both curves represent the same process

**Answer**: b | **Source**: NEET 2017

**Key Differences** (from options):

| Property | Physical Adsorption | Chemisorption |
|----------|-------------------|-----------------|
| Activation Energy | Low ($E_a$ ≈ 0) | High ($E_a$ large) |
| Enthalpy Change | Low ($\Delta H = -5$ to $-10$ kJ/mol) | High ($\Delta H = -200$ to $-400$ kJ/mol) |
| Reversibility | Reversible | Irreversible |
| Bonds | Van der Waals forces | Chemical bonds |

---

## SCHEMA COMPARISON TABLE

| Aspect | Standard | Assertion-Reason | Match | Statement | Diagram |
|--------|----------|------------------|-------|-----------|---------|
| **Options** | 4 (a,b,c,d) | 4 (standard) | 4+ pairs | 4+ | 4 (a,b,c,d) |
| **Fields** | question_text | assertion + reason | columns (list_1, list_2) | statements | has_image + media |
| **Complexity** | Low | Medium | High | Medium-High | High |
| **Time to Solve** | 1-2 min | 2-3 min | 3-5 min | 2-3 min | 2-4 min |
| **Image Support** | Optional | None | None | None | Required |
| **LaTeX Usage** | Heavy | Medium | Medium | Light-Medium | Medium |

---

## KEY RENDERING CONSIDERATIONS

### For Frontend Implementation

#### 1. Detect Question Type
```javascript
const questionType = question.type;

switch(questionType) {
  case 'standard':
    // Render 4 options vertically
    break;
  case 'assertion_reason':
    // Render A/R in boxes, then options
    break;
  case 'match_the_following':
    // Render as two columns with matching lines
    break;
  case 'statement_based':
    // Render statements numbered, then question text
    break;
  case 'diagram_based':
    // Render image at top, then options below
    break;
}
```

#### 2. Render LaTeX Content
```javascript
if (question.question_latex) {
  // Use MathJax or KaTeX
  <div className="latex-content" id="question-content">
    {question.question_latex}
  </div>
  
  // After rendering:
  MathJax.typesetPromise([document.getElementById('question-content')])
}
```

#### 3. Handle Images
```javascript
// Question-level image
if (question.has_image && question.media) {
  <img src={question.media.url} alt={question.media.alt_text} />
}

// Option-level image (especially for diagram questions)
options.forEach(option => {
  if (option.has_image && option.image) {
    <img src={option.image.url} alt={option.image.alt_text} />
  }
})
```

---

## DIFFICULTY PROGRESSION

### Easy Questions (Good for Warm-up)
- Q2: Standard MCQ - Thermodynamics symbols
- Q13: Standard MCQ - "Not correct" statement

### Medium Questions (Main Board)
- Q1: Standard MCQ - Mathematical equations
- Q3: Assertion-Reason - Adsorption temperature effect
- Q4: Assertion-Reason - Adsorption types
- Q6: Match - Colloid types
- Q7: Statement - Adsorption properties
- Q9: Diagram - Isotherm curves
- Q12: Standard MCQ with graph

### Hard Questions (Challenge/Deep Understanding)
- Q5: Match - Complex adsorption characteristics
- Q8: Statement - Kinetics misconceptions (4 statements)
- Q10: Diagram - Micelle with option images
- Q11: Diagram - Energy profiles
- Q14: Statement - Colloid properties (4 statements)
- Q15: Assertion-Reason - Catalyst mechanism

---

## PDF/MARKDOWN EXPORT TEMPLATE

```markdown
# NEET Chemistry - Question Bank

## [Chapter Name]

### Question [N] [Type] - [Difficulty]

**Type**: [Standard | Assertion-Reason | Match | Statement | Diagram]  
**Difficulty**: [Easy | Medium | Hard]  
**Source**: [NEET Year]  
**Marks**: +4 (correct), -1 (incorrect)

---

### Question Text

[question_latex or question_text]

[IF DIAGRAM: Include image with alt text]

---

### Options

A) [option A text/latex]
B) [option B text/latex]
C) [option C text/latex]
D) [option D text/latex]

---

### Correct Answer

**A** ← [Answer ID]

---

### Explanation

[explanation_latex or explanation]

---

[Page Break]
```

---

## Best Practices for Content Creators

### 1. When Writing Standard MCQ
- ✓ Make distractors plausible and common misconceptions
- ✓ Ensure all options have equal length (~same word count)
- ✓ Use LaTeX for mathematical expressions
- ✓ Avoid "All of the above" / "None of the above"

### 2. When Writing Assertion-Reason
- ✓ Ensure both A and R can stand independently
- ✓ Make sure the relationship is clear (if choosing option a)
- ✓ Create questions where both true but different explanations

### 3. When Creating Match Questions
- ✓ Ensure List-I and List-II are related but distinct
- ✓ Use 4 items (standard for NEET)
- ✓ Avoid giving away matches through synonyms
- ✓ Make unequal difficulty items

### 4. For Statement-Based Questions
- ✓ Mix true and false statements
- ✓ Use 3-4 statements (optimal cognitive load)
- ✓ Ensure statements test different subtopics
- ✓ Make statement wording precise to avoid ambiguity

### 5. For Diagram-Based Questions
- ✓ Provide high-quality, clear diagrams
- ✓ Label all relevant parts
- ✓ Include both main diagram and option images when possible
- ✓ Provide detailed alt-text for accessibility

