<p align="center">
  <img src="assets/banner.svg" alt="Illustrated banner: me coding at a mossy fallen log in a sunlit overgrown forest alongside Claude, Codex, Gemini and Copilot, each tagged with a game-style HUD label" width="100%">
</p>

# Curriculum

My personal learning repo: study notes, practice exercises, and projects from my journey learning to code, with a little help from my AI coding crew (Claude, Codex, Gemini and Copilot).

Each language gets its own folder. Notes are written as heavily commented code, with examples and review questions, so they double as a quick reference.

## Languages

| Language | Folder | Status |
| --- | --- | --- |
| Python | [`PythonCurriculum/`](PythonCurriculum/) | In progress |
| JavaScript | — | Coming soon |
| SQL | — | Coming soon |
| Node.js | — | Coming soon |
| HTML & CSS | — | Coming soon |

## Python

Every program lives in its own folder with a matching file name, e.g. `PythonCurriculum/Variables/Variables.py`. There are four kinds:

| Kind | Folder name | What it is |
| --- | --- | --- |
| Lesson | `Variables`, `StringSlicing`, ... | Notes on one concept, with examples and review questions |
| Workshop | `WorkShop1`, `WorkShop2`, ... | Guided step-by-step exercises from the course |
| Lab | `Lab<Name>` | A course problem I solve on my own, with no steps |
| Test | `Test<Name>` | My own practice programs, built outside the course |

### Progress

| Unit | Topics |
| --- | --- |
| 1. Python Basics | What Python is, variables, data types, `type()` and `isinstance()`, `print()` · Workshop 1 |
| 2. Working with Strings | Concatenation and interpolation, slicing · Workshop 2 |
| 3. String Methods | Common string methods · Workshop 3 |
| 4. Numbers | Integers and floats, augmented assignments, formatting numbers in f-strings · Workshop 4 |
| 5. Conditionals and Booleans | Comparison operators, truthy and falsy values, boolean operators, identity operators · Workshop 5 · Lab: Travel Weather Planner |
| 6. Functions | Built-in functions, defining and calling functions, parameters and arguments, positional and keyword arguments, return values, local and global scope · Workshop 6 · Workshop 7 · Workshop 8 |

### Checkpoints

Every so often I export my progress as a **checkpoint**: one nicely formatted PDF and a matching Markdown file, which I import into NotebookLM and Notion to review. They live in [`PythonCurriculum/Checkpoint/`](PythonCurriculum/Checkpoint/).

```bash
python3 PythonCurriculum/Checkpoint/build_checkpoint.py
```

- The first checkpoint has everything. Each later one only has what's **new** or **updated** since the last, so nothing is repeated.
- Workshops show each step's task and only the code it adds, then the full program at the end.
- Module order and units come from [`order.txt`](PythonCurriculum/Checkpoint/order.txt).
- It only needs Python and Google Chrome, which prints the PDF. Nothing to install.
