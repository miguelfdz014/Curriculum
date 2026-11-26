# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A personal learning repo for study notes, practice exercises and projects, not a single application. Python is the only language so far, in `PythonCurriculum/`. JavaScript, SQL, Node.js, HTML and CSS will be added later.

- Each language gets its own top-level folder, named like the existing one (e.g. `JavaScriptCurriculum/`, `SQLCurriculum/`). Confirm the folder name with the user before creating the first one.
- Keep each folder self-contained. A Node.js project can have its own `package.json` inside its folder. The root `.gitignore` already covers `node_modules/`, `.env` and Python caches.
- There is no repo-wide build, lint or test command. Use whatever tooling belongs to the folder you're working in.

## Python notes (`PythonCurriculum/`)

Each program lives in its own folder with the same name as the file: `PythonCurriculum/<Name>/<Name>.py`. A new note gets a new folder named the same way.

There is no dependency setup. A file can be run directly (`python3 PythonCurriculum/<Name>/<Name>.py`) or checked for syntax (`python3 -m py_compile <file>`), but most files are entirely comments and print nothing.

Two kinds of files:
- **Topic notes** (e.g. `AugmentedAssignments.py`, `IntegersAndFloats.py`): explain one concept and end with review questions.
- **Workshops** (`WorkShop1.py`–`WorkShop4.py`): step-by-step exercises. Each step's task is written as a comment. Some workshops end with a block of live, uncommented code that puts the steps together.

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
```

- Wrap lines at 79 characters. Use two blank lines between sections.
- Write code examples as commented-out lines, with the expected output in a trailing `# ...` comment. Run the examples to confirm the outputs are correct.
- Workshops use `# Step N` section headers in place of topic names.
- Name files and their folders in PascalCase with no hyphens or underscores, e.g. `FormatNumbersInFStrings/FormatNumbersInFStrings.py`.
- For notes in other languages, use the same layout (title banner, sections, review questions) written in that language's comment syntax (`//` in JS, `--` in SQL, `/* */` in CSS, `<!-- -->` in HTML). Real projects are ordinary code and don't follow this format.

## Git workflow

Each note or update goes on its own `docs/<kebab-topic>` branch (e.g. `docs/augmented-assignments`) and is merged into `main` through a GitHub PR. Commit messages are short and imperative, e.g. "Add Augmented Assignments notes".
