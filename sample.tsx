import React, { useState, useEffect } from 'react';
import {
    CheckCircle2,
    XCircle,
    ChevronRight,
    ChevronLeft,
    AlertCircle,
    Image as ImageIcon,
    Info,
    BookOpen,
    Award,
    RefreshCcw,
    List
} from 'lucide-react';

// --- QUIZ DATA ---
// Embedded from the provided JSON schema
const quizData = {
    "metadata": {
        "subject": "Chemistry",
        "chapters": ["Adsorption", "Surface Chemistry", "Kinetics", "Atomic Models"],
        "total_questions": 20,
        "schema_version": "2.0",
        "features": ["latex_support", "image_support", "polymorphic_types"],
        "question_types": [
            "standard",
            "assertion_reason",
            "match_the_following",
            "statement_based",
            "diagram_based"
        ]
    },
    "questions": [
        {
            "id": "q1",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Adsorption",
            "difficulty": "Medium",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "The correct option representing a Freundlich adsorption isotherm is",
            "options": [
                { "id": "a", "text": "x/m = kp^0.3" },
                { "id": "b", "text": "x/m = kp^2.5" },
                { "id": "c", "text": "x/m = kp^-0.5" },
                { "id": "d", "text": "x/m = kp^-1" }
            ],
            "answer": "a",
            "explanation": "The Freundlich adsorption isotherm is represented by x/m = kp^(1/n), where 1/n is between 0 and 1. Among options, x/m = kp^0.3 fits this as 0.3 ∈ [0,1].",
            "source": "Odisha NEET 2019"
        },
        {
            "id": "q2",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Surface Chemistry",
            "difficulty": "Easy",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Which one of the following characteristics is associated with adsorption?",
            "options": [
                { "id": "a", "text": "ΔG and ΔH are negative but ΔS is positive" },
                { "id": "b", "text": "ΔG and ΔS are negative but ΔH is positive" },
                { "id": "c", "text": "ΔG is negative but ΔH and ΔS are positive" },
                { "id": "d", "text": "ΔG, ΔH and ΔS all are negative" }
            ],
            "answer": "d",
            "explanation": "Adsorption is spontaneous (ΔG < 0), exothermic (ΔH < 0), and reduces disorder (ΔS < 0). All three thermodynamic parameters are negative.",
            "source": "NEET-I 2016"
        },
        {
            "id": "q3",
            "type": "assertion_reason",
            "subject": "Chemistry",
            "chapter": "Adsorption",
            "difficulty": "Hard",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Read the following Assertion and Reason carefully and select the correct option:",
            "assertion": "Adsorption is a spontaneous process and always decreases with increase in temperature.",
            "reason": "Adsorption is an exothermic process. When temperature increases, the equilibrium shifts towards desorption according to Le Chatelier's principle.",
            "options": [
                { "id": "a", "text": "Both A and R are true and R is the correct explanation of A" },
                { "id": "b", "text": "Both A and R are true but R is NOT the correct explanation of A" },
                { "id": "c", "text": "A is true but R is false" },
                { "id": "d", "text": "A is false but R is true" }
            ],
            "answer": "a",
            "explanation": "Both statements are correct. Adsorption is spontaneous (ΔG < 0) and exothermic. The reason correctly explains why adsorption decreases with temperature - the exothermic process shifts towards desorption when heated.",
            "source": "NEET 2018"
        },
        {
            "id": "q4",
            "type": "assertion_reason",
            "subject": "Chemistry",
            "chapter": "Surface Chemistry",
            "difficulty": "Medium",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Read the following Assertion and Reason carefully:",
            "assertion": "Chemisorption requires activation energy while physical adsorption does not.",
            "reason": "In chemisorption, chemical bonds are formed between adsorbate and adsorbent, requiring energy to break existing bonds.",
            "options": [
                { "id": "a", "text": "Both A and R are true and R is the correct explanation of A" },
                { "id": "b", "text": "Both A and R are true but R is NOT the correct explanation of A" },
                { "id": "c", "text": "A is true but R is false" },
                { "id": "d", "text": "A is false but R is true" }
            ],
            "answer": "a",
            "explanation": "Chemisorption involves bond formation and requires activation energy. Physical adsorption involves weak van der Waals forces and needs no activation energy. The reason correctly explains the assertion.",
            "source": "NEET 2017"
        },
        {
            "id": "q5",
            "type": "match_the_following",
            "subject": "Chemistry",
            "chapter": "Adsorption",
            "difficulty": "Hard",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Match List-I with List-II and select the correct answer using the code given below:",
            "columns": {
                "list_1": [
                    { "id": "A", "text": "Langmuir Isotherm" },
                    { "id": "B", "text": "Freundlich Isotherm" },
                    { "id": "C", "text": "Physical Adsorption" },
                    { "id": "D", "text": "Chemisorption" }
                ],
                "list_2": [
                    { "id": "i", "text": "ΔH = -200 to -400 kJ/mol, requires activation energy" },
                    { "id": "ii", "text": "Monolayer adsorption, equivalent sites" },
                    { "id": "iii", "text": "x/m = kp^(1/n), multilayer adsorption" },
                    { "id": "iv", "text": "ΔH = -5 to -10 kJ/mol, reversible, no activation energy" }
                ]
            },
            "options": [
                { "id": "a", "text": "A-ii, B-iii, C-iv, D-i" },
                { "id": "b", "text": "A-ii, B-iii, C-i, D-iv" },
                { "id": "c", "text": "A-iii, B-ii, C-iv, D-i" },
                { "id": "d", "text": "A-iv, B-iii, C-ii, D-i" }
            ],
            "answer": "a",
            "explanation": "Langmuir: monolayer with equivalent sites (ii). Freundlich: x/m = kp^(1/n) with multilayer (iii). Physical: weak forces, low ΔH, reversible (iv). Chemisorption: strong bonds, high ΔH, activation energy (i).",
            "source": "NEET 2019"
        },
        {
            "id": "q6",
            "type": "match_the_following",
            "subject": "Chemistry",
            "chapter": "Surface Chemistry",
            "difficulty": "Medium",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Match List-I (Types of Colloids) with List-II (Examples):",
            "columns": {
                "list_1": [
                    { "id": "A", "text": "Sol" },
                    { "id": "B", "text": "Gel" },
                    { "id": "C", "text": "Emulsion" },
                    { "id": "D", "text": "Foam" }
                ],
                "list_2": [
                    { "id": "i", "text": "Milk" },
                    { "id": "ii", "text": "Gold sol" },
                    { "id": "iii", "text": "Soap bubble" },
                    { "id": "iv", "text": "Jelly" }
                ]
            },
            "options": [
                { "id": "a", "text": "A-ii, B-iv, C-i, D-iii" },
                { "id": "b", "text": "A-i, B-iii, C-ii, D-iv" },
                { "id": "c", "text": "A-iv, B-ii, C-i, D-iii" },
                { "id": "d", "text": "A-iii, B-i, C-iv, D-ii" }
            ],
            "answer": "a",
            "explanation": "Sol: solid dispersed in liquid (gold sol). Gel: liquid dispersed in solid (jelly). Emulsion: liquid dispersed in liquid (milk). Foam: gas dispersed in liquid (soap bubble).",
            "source": "NEET 2018"
        },
        {
            "id": "q7",
            "type": "statement_based",
            "subject": "Chemistry",
            "chapter": "Adsorption",
            "difficulty": "Medium",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Read the following statements carefully:",
            "statements": [
                { "id": "I", "text": "Adsorption is always spontaneous and exothermic in nature." },
                { "id": "II", "text": "Physical adsorption is reversible while chemisorption is irreversible." },
                { "id": "III", "text": "Entropy decreases during adsorption because molecules lose their freedom." }
            ],
            "sub_question": "How many of the above statements are correct?",
            "options": [
                { "id": "a", "text": "Only one" },
                { "id": "b", "text": "Only two" },
                { "id": "c", "text": "All three" },
                { "id": "d", "text": "None" }
            ],
            "answer": "c",
            "explanation": "All three statements are correct. (I) Adsorption is spontaneous (ΔG < 0) and exothermic. (II) Physical adsorption is reversible; chemisorption is usually irreversible. (III) Adsorption decreases disorder, so ΔS < 0.",
            "source": "NEET 2017"
        },
        {
            "id": "q8",
            "type": "statement_based",
            "subject": "Chemistry",
            "chapter": "Kinetics",
            "difficulty": "Hard",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Carefully read the following statements about reaction rates:",
            "statements": [
                { "id": "I", "text": "The rate of reaction depends only on temperature and not on pressure." },
                { "id": "II", "text": "Activation energy is the minimum energy required for reactants to form products." },
                { "id": "III", "text": "A catalyst increases the activation energy of a reaction to speed it up." },
                { "id": "IV", "text": "The order of a reaction can be a fraction or zero." }
            ],
            "sub_question": "Which of the following are correct?",
            "options": [
                { "id": "a", "text": "Only II and IV" },
                { "id": "b", "text": "Only I and III" },
                { "id": "c", "text": "Only II, III and IV" },
                { "id": "d", "text": "All are correct" }
            ],
            "answer": "a",
            "explanation": "(I) False - Rate depends on both T and P (concentration). (II) True - Definition of activation energy. (III) False - Catalyst decreases activation energy. (IV) True - Reaction order can be 0, 1, 2, or fractional.",
            "source": "NEET 2016"
        },
        {
            "id": "q9",
            "type": "diagram_based",
            "subject": "Chemistry",
            "chapter": "Surface Chemistry",
            "difficulty": "Medium",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": true,
            "media": {
                "type": "diagram",
                "url": "/assets/images/chemistry/adsorption_isotherm_curves.png",
                "alt_text": "Curves showing Langmuir and Freundlich adsorption isotherms comparison"
            },
            "question_text": "The figure shows two adsorption isotherms. Identify which is Langmuir and which is Freundlich:",
            "options": [
                { "id": "a", "text": "Curve A is Langmuir (plateau), Curve B is Freundlich (curved)" },
                { "id": "b", "text": "Curve A is Freundlich, Curve B is Langmuir" },
                { "id": "c", "text": "Both curves are Langmuir isotherms" },
                { "id": "d", "text": "Both curves are Freundlich isotherms" }
            ],
            "answer": "a",
            "explanation": "Langmuir isotherm shows a plateau (saturation) as pressure increases - all sites get filled. Freundlich isotherm is a smooth curve that continues to increase without clear saturation, following x/m = kp^(1/n).",
            "source": "NEET 2019"
        },
        {
            "id": "q10",
            "type": "diagram_based",
            "subject": "Chemistry",
            "chapter": "Surface Chemistry",
            "difficulty": "Hard",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": true,
            "media": {
                "type": "diagram",
                "url": "/assets/images/chemistry/micelle_structure.png",
                "alt_text": "Cross-section diagram of micelle formation showing hydrophobic and hydrophilic parts"
            },
            "question_text": "The diagram shows a colloidal structure. Identify the labeled parts A, B, and C:",
            "options": [
                { "id": "a", "text": "A-Hydrophobic tail (nonpolar), B-Hydrophilic head (polar), C-Water molecules" },
                { "id": "b", "text": "A-Hydrophilic head, B-Hydrophobic tail, C-Water molecules" },
                { "id": "c", "text": "A-Water, B-Hydrophobic tail, C-Hydrophilic head" },
                { "id": "d", "text": "A-Ionic core, B-Counterions, C-Water shell" }
            ],
            "answer": "a",
            "explanation": "In a micelle, hydrophobic (nonpolar) tails cluster together in the center, away from water. Hydrophilic (polar) heads face outward toward water molecules. This arrangement minimizes contact between nonpolar tails and water.",
            "source": "NEET 2018"
        },
        {
            "id": "q11",
            "type": "diagram_based",
            "subject": "Chemistry",
            "chapter": "Adsorption",
            "difficulty": "Hard",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": true,
            "media": {
                "type": "diagram",
                "url": "/assets/images/chemistry/energy_diagram_adsorption.png",
                "alt_text": "Energy diagram comparing physical and chemical adsorption processes"
            },
            "question_text": "The diagram shows energy changes during adsorption. Identify which curve represents chemisorption (C) and which represents physical adsorption (P):",
            "options": [
                { "id": "a", "text": "Curve 1 is chemisorption (high activation energy, low heat), Curve 2 is physical adsorption" },
                { "id": "b", "text": "Curve 1 is chemisorption (high Ea, high ΔH), Curve 2 is physical adsorption (low Ea, low ΔH)" },
                { "id": "c", "text": "Curve 1 is physical adsorption, Curve 2 is chemisorption" },
                { "id": "d", "text": "Both curves represent the same process" }
            ],
            "answer": "b",
            "explanation": "Chemisorption has high activation energy (bonds must break), high enthalpy change (new bonds form), and is irreversible. Physical adsorption has low activation energy, low enthalpy (5-10 kJ/mol), and is reversible.",
            "source": "NEET 2017"
        },
        {
            "id": "q12",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Adsorption",
            "difficulty": "Medium",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": true,
            "media": {
                "type": "graph",
                "url": "/assets/images/chemistry/log_plot_freundlich.png",
                "alt_text": "Log-log plot of adsorption showing linear relationship"
            },
            "question_text": "A plot of log(x/m) versus log P for the adsorption of a gas on a solid gives a straight line with slope equal to:",
            "options": [
                { "id": "a", "text": "log k" },
                { "id": "b", "text": "-log k" },
                { "id": "c", "text": "n" },
                { "id": "d", "text": "1/n" }
            ],
            "answer": "d",
            "explanation": "Freundlich equation: x/m = kp^(1/n). Taking log: log(x/m) = log k + (1/n) log P. This is linear with slope = 1/n and y-intercept = log k.",
            "source": "NEET 2006, 1994"
        },
        {
            "id": "q13",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Surface Chemistry",
            "difficulty": "Easy",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Which is NOT correct regarding the adsorption of a gas on surface of a solid?",
            "options": [
                { "id": "a", "text": "On increasing temperature adsorption increases continuously" },
                { "id": "b", "text": "Enthalpy and entropy change is negative" },
                { "id": "c", "text": "Adsorption is more for some specific substance" },
                { "id": "d", "text": "It is a reversible reaction" }
            ],
            "answer": "a",
            "explanation": "Incorrect: Adsorption is exothermic and decreases with increasing temperature. The other statements are correct: (b) ΔH and ΔS are negative, (c) selectivity exists, (d) physical adsorption is reversible.",
            "source": "NEET 2001"
        },
        {
            "id": "q14",
            "type": "statement_based",
            "subject": "Chemistry",
            "chapter": "Adsorption",
            "difficulty": "Hard",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Consider the following statements about colloids:",
            "statements": [
                { "id": "I", "text": "Colloidal particles are larger than molecules but smaller than suspended particles." },
                { "id": "II", "text": "Colloidal solutions show the Tyndall effect due to scattering of light by colloidal particles." },
                { "id": "III", "text": "Dialysis is the process of separating colloidal particles from dissolved ions." },
                { "id": "IV", "text": "Zeta potential is the electric potential between adsorbed layer and bulk liquid." }
            ],
            "sub_question": "Which of the above statements are correct?",
            "options": [
                { "id": "a", "text": "I, II and III" },
                { "id": "b", "text": "II, III and IV" },
                { "id": "c", "text": "All four" },
                { "id": "d", "text": "I and II only" }
            ],
            "answer": "c",
            "explanation": "All statements are correct. (I) True - colloidal range 1-1000 nm. (II) True - Tyndall effect due to light scattering. (III) True - dialysis separates small ions from colloids. (IV) True - zeta potential is electric potential in diffuse layer.",
            "source": "NEET 2019"
        },
        {
            "id": "q15",
            "type": "assertion_reason",
            "subject": "Chemistry",
            "chapter": "Kinetics",
            "difficulty": "Hard",
            "marks": { "correct": 4, "incorrect": -1 },
            "has_image": false,
            "question_text": "Read the following Assertion and Reason carefully:",
            "assertion": "A catalyst lowers the activation energy of a reaction but does not appear in the overall reaction.",
            "reason": "A catalyst participates in the reaction mechanism but is regenerated in the final step, so it is not consumed.",
            "options": [
                { "id": "a", "text": "Both A and R are true and R is the correct explanation of A" },
                { "id": "b", "text": "Both A and R are true but R is NOT the correct explanation of A" },
                { "id": "c", "text": "A is true but R is false" },
                { "id": "d", "text": "A is false but R is true" }
            ],
            "answer": "a",
            "explanation": "Both statements are true and correctly related. Catalysts lower activation energy by providing an alternative reaction pathway. They participate in the mechanism but are regenerated, so they don't appear in the net equation.",
            "source": "NEET 2015"
        },
        {
            "id": "q16",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Atomic Models",
            "difficulty": "Easy",
            "marks": {
                "correct": 4,
                "incorrect": -1
            },
            "has_image": false,
            "media": null,
            "question_text": "The number of protons, neutrons and electrons in 175_71Lu, respectively, are",
            "question_latex": "The number of protons, neutrons and electrons in $^{175}_{71}\\text{Lu}$, respectively, are",
            "options": [
                {
                    "id": "a",
                    "text": "71, 104 and 71",
                    "latex": "71, 104 and 71",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "b",
                    "text": "104, 71 and 71",
                    "latex": "104, 71 and 71",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "c",
                    "text": "71, 71 and 104",
                    "latex": "71, 71 and 104",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "d",
                    "text": "175, 104 and 71",
                    "latex": "175, 104 and 71",
                    "has_image": false,
                    "image": null
                }
            ],
            "answer": "a",
            "explanation": "For Lutetium (Lu), atomic number (Z) = 71 and mass number (A) = 175. Number of protons = Z = 71. Number of electrons in neutral atom = Z = 71. Number of neutrons = A - Z = 175 - 71 = 104.",
            "explanation_latex": "For Lutetium (Lu), atomic number ($Z$) = $71$ and mass number ($A$) = $175$. Number of protons = $Z = 71$. Number of electrons in neutral atom = $Z = 71$. Number of neutrons = $A - Z = 175 - 71 = 104$.",
            "source": "NEET 2020"
        },
        {
            "id": "q17",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Atomic Models",
            "difficulty": "Easy",
            "marks": {
                "correct": 4,
                "incorrect": -1
            },
            "has_image": false,
            "media": null,
            "question_text": "Be2+ is isoelectronic with which of the following ions?",
            "question_latex": "$\\text{Be}^{2+}$ is isoelectronic with which of the following ions?",
            "options": [
                {
                    "id": "a",
                    "text": "H+",
                    "latex": "$\\text{H}^{+}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "b",
                    "text": "Li+",
                    "latex": "$\\text{Li}^{+}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "c",
                    "text": "Na+",
                    "latex": "$\\text{Na}^{+}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "d",
                    "text": "Mg2+",
                    "latex": "$\\text{Mg}^{2+}$",
                    "has_image": false,
                    "image": null
                }
            ],
            "answer": "b",
            "explanation": "Isoelectronic species have the same number of electrons. Be2+ has 4 - 2 = 2 electrons. Li+ has 3 - 1 = 2 electrons. Therefore, Be2+ and Li+ are isoelectronic.",
            "explanation_latex": "Isoelectronic species have the same number of electrons. $\\text{Be}^{2+}$ has $4 - 2 = 2$ electrons. $\\text{Li}^{+}$ has $3 - 1 = 2$ electrons. Therefore, $\\text{Be}^{2+}$ and $\\text{Li}^{+}$ are isoelectronic.",
            "source": "2014"
        },
        {
            "id": "q18",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Atomic Models",
            "difficulty": "Medium",
            "marks": {
                "correct": 4,
                "incorrect": -1
            },
            "has_image": false,
            "media": null,
            "question_text": "Isoelectronic species are",
            "question_latex": "Isoelectronic species are",
            "options": [
                {
                    "id": "a",
                    "text": "CO, CN-, NO+, C2(2-)",
                    "latex": "$\\text{CO}$, $\\text{CN}^{-}$, $\\text{NO}^{+}$, $\\text{C}_{2}^{2-}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "b",
                    "text": "CO-, CN, NO, C2-",
                    "latex": "$\\text{CO}^{-}$, $\\text{CN}$, $\\text{NO}$, $\\text{C}_{2}^{-}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "c",
                    "text": "CO+, CN+, NO-, C2",
                    "latex": "$\\text{CO}^{+}$, $\\text{CN}^{+}$, $\\text{NO}^{-}$, $\\text{C}_{2}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "d",
                    "text": "CO, CN, NO, C2",
                    "latex": "$\\text{CO}$, $\\text{CN}$, $\\text{NO}$, $\\text{C}_{2}$",
                    "has_image": false,
                    "image": null
                }
            ],
            "answer": "a",
            "explanation": "Isoelectronic species have the same number of electrons. CO: 6 + 8 = 14 e-; CN-: 6 + 7 + 1 = 14 e-; NO+: 7 + 8 - 1 = 14 e-; C2(2-): 6 + 6 + 2 = 14 e-. All species in option (a) have 14 electrons.",
            "explanation_latex": "Isoelectronic species have the same number of electrons. $\\text{CO}$: $6 + 8 = 14\\text{ e}^{-}$; $\\text{CN}^{-}$: $6 + 7 + 1 = 14\\text{ e}^{-}$; $\\text{NO}^{+}$: $7 + 8 - 1 = 14\\text{ e}^{-}$; $\\text{C}_{2}^{2-}$: $6 + 6 + 2 = 14\\text{ e}^{-}$. All species in option (a) have $14$ electrons.",
            "source": "2000"
        },
        {
            "id": "q19",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Atomic Models",
            "difficulty": "Easy",
            "marks": {
                "correct": 4,
                "incorrect": -1
            },
            "has_image": false,
            "media": null,
            "question_text": "The ion that is isoelectronic with CO is",
            "question_latex": "The ion that is isoelectronic with $\\text{CO}$ is",
            "options": [
                {
                    "id": "a",
                    "text": "CN-",
                    "latex": "$\\text{CN}^{-}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "b",
                    "text": "N2+",
                    "latex": "$\\text{N}_{2}^{+}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "c",
                    "text": "O2-",
                    "latex": "$\\text{O}^{2-}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "d",
                    "text": "N2-",
                    "latex": "$\\text{N}_{2}^{-}$",
                    "has_image": false,
                    "image": null
                }
            ],
            "answer": "a",
            "explanation": "Number of electrons in CO = 6 (from C) + 8 (from O) = 14 electrons. Number of electrons in CN- = 6 (from C) + 7 (from N) + 1 (negative charge) = 14 electrons. Hence, CN- is isoelectronic with CO.",
            "explanation_latex": "Number of electrons in $\\text{CO} = 6 \\text{ (from C)} + 8 \\text{ (from O)} = 14$ electrons. Number of electrons in $\\text{CN}^{-} = 6 \\text{ (from C)} + 7 \\text{ (from N)} + 1 \\text{ (negative charge)} = 14$ electrons. Hence, $\\text{CN}^{-}$ is isoelectronic with $\\text{CO}$.",
            "source": "1997"
        },
        {
            "id": "q20",
            "type": "standard",
            "subject": "Chemistry",
            "chapter": "Atomic Models",
            "difficulty": "Easy",
            "marks": {
                "correct": 4,
                "incorrect": -1
            },
            "has_image": false,
            "media": null,
            "question_text": "Which one of the following is not isoelectronic with O2-",
            "question_latex": "Which one of the following is not isoelectronic with $\\text{O}^{2-}$?",
            "options": [
                {
                    "id": "a",
                    "text": "Tl+",
                    "latex": "$\\text{Tl}^{+}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "b",
                    "text": "Na+",
                    "latex": "$\\text{Na}^{+}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "c",
                    "text": "N3-",
                    "latex": "$\\text{N}^{3-}$",
                    "has_image": false,
                    "image": null
                },
                {
                    "id": "d",
                    "text": "F-",
                    "latex": "$\\text{F}^{-}$",
                    "has_image": false,
                    "image": null
                }
            ],
            "answer": "a",
            "explanation": "O2- has 8 + 2 = 10 electrons. Na+ (11 - 1 = 10 e-), N3- (7 + 3 = 10 e-), and F- (9 + 1 = 10 e-) all have 10 electrons and are isoelectronic with O2-. Tl+ (Thallium ion) has 81 - 1 = 80 electrons, so it is not isoelectronic with O2-.",
            "explanation_latex": "$\\text{O}^{2-}$ has $8 + 2 = 10$ electrons. $\\text{Na}^{+}$ ($11 - 1 = 10\\text{ e}^{-}$), $\\text{N}^{3-}$ ($7 + 3 = 10\\text{ e}^{-}$), and $\\text{F}^{-}$ ($9 + 1 = 10\\text{ e}^{-}$) all have $10$ electrons and are isoelectronic with $\\text{O}^{2-}$. $\\text{Tl}^{+}$ (Thallium ion) has $81 - 1 = 80$ electrons, so it is not isoelectronic with $\\text{O}^{2-}$.",
            "source": "1994"
        }
    ]
};

// --- COMPONENTS ---

const DifficultyBadge = ({ level }) => {
    const colors = {
        Easy: 'bg-green-100 text-green-800 border-green-200',
        Medium: 'bg-yellow-100 text-yellow-800 border-yellow-200',
        Hard: 'bg-red-100 text-red-800 border-red-200'
    };
    return (
        <span className={`px-2.5 py-1 rounded-full text-xs font-semibold border ${colors[level] || 'bg-gray-100 text-gray-800'}`}>
            {level}
        </span>
    );
};

const ImageFallback = ({ src, alt }) => {
    const [error, setError] = useState(false);

    if (error) {
        return (
            <div className="flex flex-col items-center justify-center p-6 bg-slate-50 border-2 border-dashed border-slate-300 rounded-xl my-4 text-slate-500 w-full max-w-md mx-auto">
                <ImageIcon className="w-12 h-12 mb-2 text-slate-400" />
                <span className="text-sm font-semibold mb-1">Image Unavailable</span>
                <span className="text-xs text-center px-4 italic">"{alt}"</span>
                <span className="text-[10px] mt-2 text-slate-400 border border-slate-200 bg-white px-2 py-1 rounded">Local Path: {src}</span>
            </div>
        );
    }

    return (
        <img
            src={src}
            alt={alt}
            onError={() => setError(true)}
            className="max-w-full h-auto max-h-[300px] object-contain rounded-xl mx-auto my-4 border border-slate-200 shadow-sm"
        />
    );
};

const OptionsList = ({ options, selectedOption, onSelect, isSubmitted, correctAnswer }) => {
    return (
        <div className="space-y-3 mt-6">
            {options.map((opt) => {
                const isSelected = selectedOption === opt.id;
                const isCorrect = isSubmitted && opt.id === correctAnswer;
                const isWrongSelected = isSubmitted && isSelected && !isCorrect;

                let containerClass = "flex items-center p-4 rounded-xl border-2 cursor-pointer transition-all duration-200 ";

                if (isSubmitted) {
                    containerClass += "cursor-default ";
                    if (isCorrect) {
                        containerClass += "bg-green-50 border-green-500 shadow-sm";
                    } else if (isWrongSelected) {
                        containerClass += "bg-red-50 border-red-500";
                    } else {
                        containerClass += "bg-white border-slate-200 opacity-60";
                    }
                } else {
                    containerClass += isSelected
                        ? "bg-indigo-50 border-indigo-600 shadow-md"
                        : "bg-white border-slate-200 hover:border-indigo-300 hover:bg-slate-50";
                }

                return (
                    <div
                        key={opt.id}
                        onClick={() => !isSubmitted && onSelect(opt.id)}
                        className={containerClass}
                    >
                        <div className={`w-6 h-6 rounded-full flex items-center justify-center mr-4 text-sm font-bold border-2
              ${isSubmitted ? (
                                isCorrect ? "bg-green-500 border-green-500 text-white" :
                                    isWrongSelected ? "bg-red-500 border-red-500 text-white" :
                                        "border-slate-300 text-slate-400 bg-slate-100"
                            ) : (
                                isSelected ? "bg-indigo-600 border-indigo-600 text-white" : "border-slate-300 text-slate-500 bg-slate-100"
                            )}
            `}>
                            {opt.id.toUpperCase()}
                        </div>
                        <div className="flex-1 text-slate-800 font-medium break-words">
                            {opt.text}
                        </div>

                        {isSubmitted && isCorrect && <CheckCircle2 className="w-5 h-5 text-green-600 ml-2 flex-shrink-0" />}
                        {isSubmitted && isWrongSelected && <XCircle className="w-5 h-5 text-red-600 ml-2 flex-shrink-0" />}
                    </div>
                );
            })}
        </div>
    );
};

// --- QUESTION TYPE RENDERERS ---

const StandardQuestion = ({ question }) => (
    <div>
        <h3 className="text-lg font-semibold text-slate-800 leading-relaxed mb-4">{question.question_text}</h3>
        {question.has_image && question.media && (
            <ImageFallback src={question.media.url} alt={question.media.alt_text} />
        )}
    </div>
);

const AssertionReasonQuestion = ({ question }) => (
    <div>
        <h3 className="text-lg font-semibold text-slate-800 leading-relaxed mb-6">{question.question_text}</h3>
        <div className="space-y-4">
            <div className="bg-blue-50/50 border-l-4 border-blue-500 p-4 rounded-r-xl">
                <span className="font-bold text-blue-900 mr-2 uppercase text-sm tracking-wider">Assertion (A):</span>
                <span className="text-slate-700">{question.assertion}</span>
            </div>
            <div className="bg-purple-50/50 border-l-4 border-purple-500 p-4 rounded-r-xl">
                <span className="font-bold text-purple-900 mr-2 uppercase text-sm tracking-wider">Reason (R):</span>
                <span className="text-slate-700">{question.reason}</span>
            </div>
        </div>
    </div>
);

const MatchFollowingQuestion = ({ question }) => (
    <div>
        <h3 className="text-lg font-semibold text-slate-800 leading-relaxed mb-6">{question.question_text}</h3>
        <div className="grid grid-cols-2 gap-4 mb-6">
            <div className="bg-slate-50 border border-slate-200 rounded-xl overflow-hidden">
                <div className="bg-slate-100 py-2 px-4 font-bold text-center border-b border-slate-200 text-slate-700">List I</div>
                <div className="p-4 space-y-3">
                    {question.columns.list_1.map(item => (
                        <div key={item.id} className="flex">
                            <span className="font-bold w-6 text-slate-500">{item.id}.</span>
                            <span className="text-slate-700">{item.text}</span>
                        </div>
                    ))}
                </div>
            </div>
            <div className="bg-slate-50 border border-slate-200 rounded-xl overflow-hidden">
                <div className="bg-slate-100 py-2 px-4 font-bold text-center border-b border-slate-200 text-slate-700">List II</div>
                <div className="p-4 space-y-3">
                    {question.columns.list_2.map(item => (
                        <div key={item.id} className="flex">
                            <span className="font-bold w-8 text-slate-500">{item.id}.</span>
                            <span className="text-slate-700">{item.text}</span>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    </div>
);

const StatementBasedQuestion = ({ question }) => (
    <div>
        <h3 className="text-lg font-semibold text-slate-800 leading-relaxed mb-4">{question.question_text}</h3>
        <div className="bg-slate-50 border border-slate-200 rounded-xl p-5 mb-6 space-y-3">
            {question.statements.map(stmt => (
                <div key={stmt.id} className="flex items-start">
                    <span className="font-bold text-slate-500 mr-3 w-8 text-right shrink-0">({stmt.id})</span>
                    <span className="text-slate-700">{stmt.text}</span>
                </div>
            ))}
        </div>
        {question.sub_question && (
            <p className="font-semibold text-slate-800 mb-2">{question.sub_question}</p>
        )}
    </div>
);

// --- MAIN APP COMPONENT ---

export default function App() {
    const [currentIndex, setCurrentIndex] = useState(0);
    const [answers, setAnswers] = useState({});
    const [isSubmitted, setIsSubmitted] = useState(false);
    const [sidebarOpen, setSidebarOpen] = useState(true);

    const questions = quizData.questions;
    const currentQuestion = questions[currentIndex];

    // Computed stats
    const attemptedCount = Object.keys(answers).length;
    const isAllAttempted = attemptedCount === questions.length;

    // Calculate scores
    let totalScore = 0;
    let correctCount = 0;
    let incorrectCount = 0;
    let unattemptedCount = questions.length;

    if (isSubmitted) {
        questions.forEach(q => {
            if (answers[q.id]) {
                unattemptedCount--;
                if (answers[q.id] === q.answer) {
                    totalScore += q.marks.correct;
                    correctCount++;
                } else {
                    totalScore += q.marks.incorrect;
                    incorrectCount++;
                }
            }
        });
    }

    const handleSelect = (optionId) => {
        setAnswers({ ...answers, [currentQuestion.id]: optionId });
    };

    const handleClear = () => {
        const newAnswers = { ...answers };
        delete newAnswers[currentQuestion.id];
        setAnswers(newAnswers);
    };

    const resetQuiz = () => {
        setAnswers({});
        setIsSubmitted(false);
        setCurrentIndex(0);
    };

    const renderQuestionContent = () => {
        switch (currentQuestion.type) {
            case 'assertion_reason':
                return <AssertionReasonQuestion question={currentQuestion} />;
            case 'match_the_following':
                return <MatchFollowingQuestion question={currentQuestion} />;
            case 'statement_based':
                return <StatementBasedQuestion question={currentQuestion} />;
            case 'diagram_based':
            case 'standard':
            default:
                return <StandardQuestion question={currentQuestion} />;
        }
    };

    return (
        <div className="min-h-screen bg-slate-100 font-sans flex flex-col md:flex-row">

            {/* Sidebar / Progress Pane */}
            <div className={`${sidebarOpen ? 'block' : 'hidden'} md:block w-full md:w-80 bg-white border-r border-slate-200 flex flex-col shadow-sm z-10 sticky top-0 md:h-screen shrink-0`}>
                <div className="p-6 border-b border-slate-100 bg-indigo-600 text-white">
                    <div className="flex items-center gap-2 mb-1">
                        <BookOpen className="w-6 h-6" />
                        <h1 className="text-xl font-bold tracking-tight">ChemMastery</h1>
                    </div>
                    <p className="text-indigo-100 text-sm opacity-90">{quizData.metadata.subject} • {quizData.metadata.total_questions} Questions</p>
                </div>

                <div className="flex-1 overflow-y-auto p-6 scrollbar-thin scrollbar-thumb-slate-200">
                    <div className="mb-6 flex justify-between items-center">
                        <h2 className="text-sm font-bold text-slate-500 uppercase tracking-wider">Question Navigator</h2>
                        <span className="text-xs font-semibold bg-slate-100 text-slate-600 px-2 py-1 rounded-full">
                            {attemptedCount} / {questions.length}
                        </span>
                    </div>

                    <div className="grid grid-cols-5 gap-3">
                        {questions.map((q, idx) => {
                            const isCurrent = currentIndex === idx;
                            const isAnswered = !!answers[q.id];

                            let btnClass = "w-10 h-10 rounded-xl flex items-center justify-center font-bold text-sm transition-all duration-200 ";

                            if (isSubmitted) {
                                const isCorrect = answers[q.id] === q.answer;
                                if (!isAnswered) {
                                    btnClass += "bg-slate-100 text-slate-400 border border-slate-200 opacity-50";
                                } else if (isCorrect) {
                                    btnClass += isCurrent ? "bg-green-600 text-white shadow-md ring-2 ring-green-300 ring-offset-2" : "bg-green-100 text-green-700 border border-green-300";
                                } else {
                                    btnClass += isCurrent ? "bg-red-600 text-white shadow-md ring-2 ring-red-300 ring-offset-2" : "bg-red-100 text-red-700 border border-red-300";
                                }
                            } else {
                                if (isCurrent) {
                                    btnClass += "bg-indigo-600 text-white shadow-md ring-2 ring-indigo-200 ring-offset-2";
                                } else if (isAnswered) {
                                    btnClass += "bg-indigo-100 text-indigo-700 border border-indigo-200";
                                } else {
                                    btnClass += "bg-white text-slate-600 border border-slate-200 hover:border-indigo-300 hover:bg-slate-50";
                                }
                            }

                            return (
                                <button
                                    key={q.id}
                                    onClick={() => setCurrentIndex(idx)}
                                    className={btnClass}
                                >
                                    {idx + 1}
                                </button>
                            );
                        })}
                    </div>

                    {!isSubmitted && (
                        <div className="mt-10 pt-6 border-t border-slate-200">
                            <button
                                onClick={() => setIsSubmitted(true)}
                                className={`w-full py-4 rounded-xl font-bold text-white shadow-lg transition-all duration-300 flex justify-center items-center gap-2
                  ${isAllAttempted ? 'bg-indigo-600 hover:bg-indigo-700' : 'bg-slate-800 hover:bg-slate-900'}`}
                            >
                                <CheckCircle2 className="w-5 h-5" />
                                {isAllAttempted ? 'Submit Quiz' : 'Finish & Submit'}
                            </button>
                        </div>
                    )}
                </div>
            </div>

            {/* Main Content Area */}
            <div className="flex-1 flex flex-col h-screen overflow-hidden relative">

                {/* Mobile Header Toggle */}
                <div className="md:hidden bg-white p-4 border-b border-slate-200 flex justify-between items-center sticky top-0 z-20 shadow-sm">
                    <div className="flex items-center gap-2 text-indigo-700 font-bold">
                        <BookOpen className="w-5 h-5" />
                        <span>ChemMastery</span>
                    </div>
                    <button onClick={() => setSidebarOpen(!sidebarOpen)} className="p-2 bg-slate-100 rounded-lg text-slate-600 hover:bg-slate-200">
                        <List className="w-5 h-5" />
                    </button>
                </div>

                {isSubmitted && currentIndex === 0 && !sidebarOpen ? null : ( // Small hack to prioritize results view if on mobile
                    <div className="flex-1 overflow-y-auto p-4 md:p-10 relative">

                        {/* Results Summary Overlay (Shows once on submit) */}
                        {isSubmitted && (
                            <div className="max-w-4xl mx-auto mb-8 bg-white rounded-2xl p-8 border border-slate-200 shadow-sm text-center">
                                <Award className="w-16 h-16 mx-auto text-yellow-500 mb-4" />
                                <h2 className="text-3xl font-bold text-slate-800 mb-2">Quiz Completed!</h2>
                                <p className="text-slate-500 mb-8">Here is your performance summary for the {quizData.metadata.subject} quiz.</p>

                                <div className="flex flex-wrap justify-center gap-4 mb-8">
                                    <div className="bg-slate-50 border border-slate-200 rounded-xl p-4 min-w-[120px]">
                                        <div className="text-sm font-semibold text-slate-500 mb-1">Total Score</div>
                                        <div className="text-3xl font-black text-indigo-600">{totalScore}</div>
                                    </div>
                                    <div className="bg-green-50 border border-green-200 rounded-xl p-4 min-w-[120px]">
                                        <div className="text-sm font-semibold text-green-700 mb-1">Correct</div>
                                        <div className="text-3xl font-black text-green-600">{correctCount}</div>
                                    </div>
                                    <div className="bg-red-50 border border-red-200 rounded-xl p-4 min-w-[120px]">
                                        <div className="text-sm font-semibold text-red-700 mb-1">Incorrect</div>
                                        <div className="text-3xl font-black text-red-600">{incorrectCount}</div>
                                    </div>
                                    <div className="bg-slate-50 border border-slate-200 rounded-xl p-4 min-w-[120px]">
                                        <div className="text-sm font-semibold text-slate-500 mb-1">Skipped</div>
                                        <div className="text-3xl font-black text-slate-600">{unattemptedCount}</div>
                                    </div>
                                </div>

                                <button
                                    onClick={resetQuiz}
                                    className="inline-flex items-center justify-center gap-2 px-6 py-3 bg-slate-800 text-white rounded-xl font-bold hover:bg-slate-900 transition-colors"
                                >
                                    <RefreshCcw className="w-5 h-5" />
                                    Retake Quiz
                                </button>
                            </div>
                        )}

                        {/* Question Card */}
                        <div className="max-w-4xl mx-auto bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">

                            {/* Card Header */}
                            <div className="border-b border-slate-100 bg-slate-50/50 p-6 flex flex-wrap justify-between items-center gap-4">
                                <div className="flex items-center gap-4">
                                    <span className="text-sm font-bold text-indigo-600 bg-indigo-50 px-3 py-1.5 rounded-lg border border-indigo-100">
                                        Question {currentIndex + 1}
                                    </span>
                                    <DifficultyBadge level={currentQuestion.difficulty} />
                                    <span className="text-xs font-semibold text-slate-500 px-2 py-1 bg-slate-100 rounded-md border border-slate-200">
                                        {currentQuestion.chapter}
                                    </span>
                                </div>
                                <div className="flex items-center gap-2 text-sm font-bold">
                                    <span className="text-green-600 flex items-center bg-green-50 px-2 py-1 rounded border border-green-100">+{currentQuestion.marks.correct}</span>
                                    <span className="text-red-600 flex items-center bg-red-50 px-2 py-1 rounded border border-red-100">{currentQuestion.marks.incorrect}</span>
                                </div>
                            </div>

                            {/* Card Body */}
                            <div className="p-6 md:p-10">
                                {renderQuestionContent()}

                                <OptionsList
                                    options={currentQuestion.options}
                                    selectedOption={answers[currentQuestion.id]}
                                    onSelect={handleSelect}
                                    isSubmitted={isSubmitted}
                                    correctAnswer={currentQuestion.answer}
                                />
                            </div>

                            {/* Explanation Box (Visible only after submission) */}
                            {isSubmitted && (
                                <div className="mx-6 md:mx-10 mb-10 p-6 bg-blue-50/50 border-2 border-blue-100 rounded-xl">
                                    <div className="flex items-start gap-3">
                                        <Info className="w-6 h-6 text-blue-500 shrink-0 mt-0.5" />
                                        <div>
                                            <h4 className="font-bold text-blue-900 mb-2">Explanation</h4>
                                            <p className="text-blue-800 text-sm leading-relaxed">{currentQuestion.explanation}</p>
                                            <div className="mt-3 text-xs font-semibold text-blue-400">Source: {currentQuestion.source}</div>
                                        </div>
                                    </div>
                                </div>
                            )}

                            {/* Card Footer (Navigation) */}
                            <div className="bg-slate-50 border-t border-slate-200 p-4 md:p-6 flex flex-wrap justify-between items-center gap-4">
                                <button
                                    onClick={() => !isSubmitted && handleClear()}
                                    disabled={isSubmitted || !answers[currentQuestion.id]}
                                    className="text-slate-500 hover:text-slate-800 font-medium text-sm disabled:opacity-30 transition-colors"
                                >
                                    Clear Selection
                                </button>

                                <div className="flex items-center gap-3">
                                    <button
                                        onClick={() => setCurrentIndex(prev => Math.max(0, prev - 1))}
                                        disabled={currentIndex === 0}
                                        className="flex items-center justify-center gap-1 px-4 py-2.5 rounded-lg font-semibold border-2 border-slate-200 text-slate-700 bg-white hover:bg-slate-50 disabled:opacity-40 disabled:hover:bg-white transition-all"
                                    >
                                        <ChevronLeft className="w-5 h-5" />
                                        <span className="hidden sm:inline">Prev</span>
                                    </button>
                                    <button
                                        onClick={() => setCurrentIndex(prev => Math.min(questions.length - 1, prev + 1))}
                                        disabled={currentIndex === questions.length - 1}
                                        className="flex items-center justify-center gap-1 px-4 py-2.5 rounded-lg font-semibold bg-indigo-600 text-white hover:bg-indigo-700 disabled:opacity-40 disabled:hover:bg-indigo-600 shadow-sm transition-all"
                                    >
                                        <span className="hidden sm:inline">Next</span>
                                        <ChevronRight className="w-5 h-5" />
                                    </button>
                                </div>
                            </div>
                        </div>

                        {/* Bottom Padding */}
                        <div className="h-12"></div>
                    </div>
                )}
            </div>
        </div>
    );
}