# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal learning repo for study notes, practice exercises and projects, not a single application. Python is the only language so far, in `PythonCurriculum/`. JavaScript, SQL, Node.js, HTML and CSS will be added later.

- Each language gets its own top-level folder, named like the existing one (e.g. `JavaScriptCurriculum/`, `SQLCurriculum/`). Confirm the folder name with the user before creating the first one.
- Keep each folder self-contained. A Node.js project can have its own `package.json` inside its folder. The root `.gitignore` already covers `node_modules/`, `.env` and Python caches.
- There is no repo-wide build, lint or test command. Use whatever tooling belongs to the folder you're working in.

## Python notes (`PythonCurriculum/`)

Each program lives in its own folder with the same name as the file: `PythonCurriculum/<Name>/<Name>.py`. A new note gets a new folder named the same way.

There is no dependency setup. A file can be run directly (`python3 PythonCurriculum/<Name>/<Name>.py`) or checked for syntax (`python3 -m py_compile <file>`), and prints the output of the live code at its end. Everything above that code is comments.

Four kinds of files, told apart by folder name, so keep the prefixes exact:
- **Topic notes / lessons** (e.g. `AugmentedAssignments.py`, `IntegersAndFloats.py`): explain one concept, then have review questions, and end with a `Mini Program` of live code. The program's screenshot is `<Name>_output.png`, in the same folder.
- **Workshops** (`WorkShop1.py`–`WorkShop5.py`): step-by-step exercises from the course. Each step's task is written as a comment. Some workshops end with a block of live, uncommented code that puts the steps together.
- **Labs** (`Lab01/Lab01.py`, `Lab02/Lab02.py`, ...; numbered in course order with two digits, screenshots named to match, e.g. `Lab01_output.png` and `Lab01_tests.png`): the course gives a problem with no steps, and the user works out the program on their own. Use a `Lab 01: Build a ...` title banner, a section with the problem or user stories (copied from the course), then a `My Solution` section with the user's live, runnable code. Optional extra sections: `What I Learned` or `Review Questions`.
- **Tests** (`Test<Name>/Test<Name>.py`, e.g. `TestGuessNumber`): the user's own practice programs, made outside the course. They are ordinary code and may skip the banners. A title banner and a short `Goal` section are welcome but not required.

`Lab` must be followed by its two-digit number, and `Test` by a capital letter or a digit (`TestGuessNumber`, `Test1`), so a lesson named e.g. `Labels` or `Testing` stays a lesson.

When writing code for the user (scripts, solutions, tools), comment it for a Python beginner: explain what each line or block does and name the Python feature being used. Never put personal or security-sensitive details in notes or generated files: no home folder paths, account names, emails, real names, passwords or API keys. Use relative paths.

When a new lesson, workshop or lab is added, also add it to its unit in the Progress table in `README.md`.

## Note format (follow this when creating or cleaning up notes)

The usual job is turning a rough, untracked notes file into this house style. Keep all of the user's content and fix spelling and grammar.

```
# =============================================================================
#  Title Phrased as a Question?
# =============================================================================
#
# Intro paragraph.


# -----------------------------------------------------------------------------
#  Section Name
# -----------------------------------------------------------------------------
# Explanation text.

# code_example = 1
# print(code_example)  # expected output


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: Question?
# A:  Answer.


# =============================================================================
#  Mini Program: Name
# =============================================================================
# What the program does and what it proves from the lesson.
#
# The code below is left uncommented so you can run this file.

live_code = 1
print(live_code)  # 1
```

- Wrap lines at 79 characters. Use two blank lines between sections.
- Write code examples as commented-out lines, with the expected output in a trailing `# ...` comment. Run the examples to confirm the outputs are correct.
- The mini program always comes last, so live code never mixes with the notes. Keep it short and simple, with fixed values (no `input()`) and mostly ideas taught in that lesson or earlier ones. Explain anything newer in the comments.
- The screenshot shows the program's real output in the same dark terminal window style as the workshop ones. Retake it when the output changes.
- Workshops use `# Step N` section headers in place of topic names.
- Name files and their folders in PascalCase with no hyphens or underscores, e.g. `FormatNumbersInFStrings/FormatNumbersInFStrings.py`.
- For notes in other languages, use the same layout (title banner, sections, review questions, mini program) written in that language's comment syntax (`//` in JS, `--` in SQL, `/* */` in CSS, `<!-- -->` in HTML). Real projects are ordinary code and don't follow this format.

## Git workflow

Each note or update goes on its own `docs/<kebab-topic>` branch (e.g. `docs/augmented-assignments`) and is merged into `main` through a GitHub PR. Commit messages are short and imperative, e.g. "Add Augmented Assignments notes".
