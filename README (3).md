# 🔺 Pattern Generator & Number Analyzer

> A beginner-friendly, menu-driven Python console application that generates number patterns (Pyramid, Left-Angled & Right-Angled Triangles) and analyzes a numeric range for even/odd classification and sum.

---

## 📑 Table of Contents

- [Objective](#-objective)
- [Problem Statement](#-problem-statement)
- [Program Flow](#-program-flow)
- [Menu Options](#-menu-options)
- [Sample Runs](#-sample-runs)
- [How to Run](#-how-to-run)
- [Known Issues](#-known-issues)
- [Author](#-author)

---

## 🎯 Objective

The goal of this project is to build a single, self-contained Python script that demonstrates core programming fundamentals — **loops, conditionals, `match-case` statements, and user input handling** — by combining two mini-utilities into one interactive console menu:

1. A **pattern printer** that draws number-based pyramid and triangle shapes.
2. A **range analyzer** that classifies numbers as even/odd and computes their sum.

---

## ❓ Problem Statement

Design a console program that:

- Displays a welcome banner and a list of options to the user.
- Accepts a menu choice (`1`–`4`) and prompts for further input based on that choice.
- **Option 1 — Pyramid:** Given a number `n`, print a centered pyramid of numbers `1..n`, one row taller each time.
- **Option 2 — Left-Angled Triangle:** Given a number `n`, print a left-aligned triangle of numbers `1..n`.
- **Option 3 — Right-Angled Triangle:** Given a number `n`, print a right-angled triangle of numbers `1..n`.
- **Option 4 — Analyze a Range of Numbers:** Given a start and end value, classify every number in the range as *Even* or *Odd*, then print the sum of the range.
- Gracefully handle invalid menu choices.
- Print a closing "thank you" message regardless of the option chosen.

---

## 🔄 Program Flow

```mermaid
flowchart TD
    A([Start]) --> B[Print Welcome Banner & Menu]
    B --> C[/User enters choice/]
    C --> D{match choies}

    D -->|1| E[Ask for n]
    E --> F[Print Pyramid Pattern]
    F --> K

    D -->|2| G[Ask for n]
    G --> H[Print Left-Angled Triangle]
    H --> K

    D -->|3| I[Ask for n]
    I --> J[Print Right-Angled Triangle]
    J --> K

    D -->|4| L[Ask for start a, end b]
    L --> M[Loop a to b: classify Even/Odd]
    M --> N[Compute & print Sum a+b]
    N --> K

    D -->|other| O[Print 'Not Valid' message]
    O --> K

    K[Print Closing Banner]
    K --> Z([End])
```

**Step-by-step:**

1. Program starts and prints a decorative welcome banner.
2. The full menu (options 1–4) is displayed.
3. `input()` captures the user's choice and converts it to an `int`.
4. A `match choies:` block routes execution to the matching `case`.
5. Each pattern option asks for a single integer `n` and prints a nested-loop pattern.
6. The range-analysis option asks for a start and end value, loops through the range checking `i % 2`, then prints the total sum.
7. Any choice outside `1–4` falls into the `case _:` default and prints an "invalid choice" message.
8. Every path converges on a final "Thank you for visiting my project" banner.

---

## 📋 Menu Options

| # | Option | Input Required | Output |
|---|--------|-----------------|--------|
| 1 | Pyramid | Rows `n` | Centered pyramid of numbers `1..n` |
| 2 | Left-Angled Triangle | Rows `n` | Left-aligned triangle of numbers `1..n` |
| 3 | Right-Angled Triangle | Rows `n` | Right-angled triangle of numbers `1..n` |
| 4 | Analyze a Range of Numbers | Start `a`, End `b` | Even/Odd tag for each number + total sum |

---

## 🖥️ Sample Runs

**Option 1 — Pyramid (n = 5)**
```
    1
   1 2
  1 2 3
 1 2 3 4
1 2 3 4 5
```

**Option 4 — Analyze a Range (10 → 20)**
```
Number  10 is  :   Even
Number  11 is  :   Odd
...
Number  20 is  :   Even

Sum of all Number from 10 to 20 is : 30
```

---

## ▶️ How to Run

```bash
python jaydip_py_logic.py
```

Then follow the on-screen prompts:
1. Enter a number between `1` and `4` to pick a mode.
2. Enter the additional value(s) requested (pattern size, or start/end of range).
3. View the generated pattern or analysis in the console.

---

## 🐛 Known Issues

- **Option 3 (Right-Angled Triangle)** currently uses the exact same drawing logic as **Option 2 (Left-Angled Triangle)**, so both produce identical left-aligned output instead of a true mirrored right-angled shape.
- Minor spelling inconsistencies in prompts/labels (e.g., *"choies"* → *choice*, *"Anlyze"* → *Analyze*, *"Traingle"* → *Triangle*, *"Raw"* → *Row*) — cosmetic only, does not affect functionality.
- No input validation for non-numeric entries; entering text instead of a number will raise a `ValueError`.

---

## 👤 Author

**Jaydeep Sarvaiya**
*Console-based Python mini-project — Pattern Generator & Number Analyzer*

---

<p align="center"><b>*** Thank you for visiting this project ***</b></p>
