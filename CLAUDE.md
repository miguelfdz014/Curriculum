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

Four kinds of files. The checkpoint script tells them apart by folder name, so keep the prefixes exact:
- **Topic notes / lessons** (e.g. `AugmentedAssignments.py`, `IntegersAndFloats.py`): explain one concept and end with review questions.
- **Workshops** (`WorkShop1.py`–`WorkShop5.py`): step-by-step exercises from the course. Each step's task is written as a comment. Some workshops end with a block of live, uncommented code that puts the steps together.
- **Labs** (`Lab<Name>/Lab<Name>.py`, e.g. `LabTipCalculator`): the course gives a problem with no steps, and the user works out the program on their own. Use a `Lab: Build a ...` title banner, a section with the problem or user stories (copied from the course), then a `My Solution` section with the user's live, runnable code. Optional extra sections: `What I Learned` or `Review Questions`.
- **Tests** (`Test<Name>/Test<Name>.py`, e.g. `TestGuessNumber`): the user's own practice programs, made outside the course. They are ordinary code and may skip the banners (the checkpoint then builds a title from the folder name). A title banner and a short `Goal` section are welcome but not required.

The prefix must be followed by a capital letter or a digit (`LabTipCalculator`, `Test1`), so a lesson named e.g. `Labels` or `Testing` stays a lesson.

When writing code for the user (scripts, solutions, tools), comment it for a Python beginner: explain what each line or block does and name the Python feature being used. Never put personal or security-sensitive details in notes or generated files: no home folder paths, account names, emails, real names, passwords or API keys. Use relative paths.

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

## Checkpoints (`PythonCurriculum/Checkpoint/`)

A checkpoint is a dated snapshot of every module as one PDF plus a matching Markdown file. The user imports them into NotebookLM (PDF or Markdown) and Notion (Markdown, which imports as editable pages) to review their progress. `Checkpoint/` is not a note, so it is the one folder without a `<Name>.py` file.

- Build one with `python3 PythonCurriculum/Checkpoint/build_checkpoint.py`. It writes `Checkpoint-NN_YYYY-MM-DD.pdf` and `.md`, numbering each checkpoint one higher than the last, and records it in `manifest.json` (a hash of each module, plus which modules it included).
- **No-repeat rule:** checkpoint 01 holds every module. Each later checkpoint holds only the modules that are **new** or **updated** (hash changed) since the previous checkpoint, tagged NEW or UPDATED, plus a "What's New" page. An unchanged module is never exported twice. If nothing changed, the script makes no checkpoint and says so. `--all` forces a full snapshot.
- **Privacy guard:** before writing anything, the script stops if the output would contain the home folder path, the Mac account name or any `/Users/...` path. Don't weaken this check. If it fires, remove the detail from the note.
- To test changes to the script or the layout, use `--preview <dir>` (add `--html` to keep the HTML). It does not touch `manifest.json`. Don't rerun the normal build just to test: every run records a new checkpoint. To test the no-repeat rule, copy `PythonCurriculum/` to a temporary folder and build there.
- `build_checkpoint.py` is heavily commented for a learner. Keep that style when changing it: every new function or tricky line gets a plain-English comment.
- Never edit or regenerate a past checkpoint. Each one is a record of that day.
- **Order:** `Checkpoint/order.txt` lists the modules in learning order, grouped into units (`## Unit name`). When a new lesson, workshop or lab is added, add its folder name to its unit in `order.txt`. Tests go under a `## My Practice Programs` unit at the end (create it when the first test is added). When a unit is added or a unit gains topics, also update the Progress table in `README.md`. A module missing from the list still goes in the build, but at the end under "Not Yet Ordered", and the script prints a warning.
- The script uses only the standard library and prints the PDF with headless Google Chrome. It reads the house note format above: `===` and `---` banners become headings, comment text becomes paragraphs and lists, a comment group that compiles as Python becomes a code block, indented tables keep their columns, `Task:`, `Note:` and `Important:` paragraphs become callouts, and Review Questions become Q&A cards (plus an appendix). Notes that keep to the house format render correctly with no script changes.
- Workshops show each step's prose and task, then only the lines that step adds (compared with the previous step's code), with the enclosing `if`/`else` header dimmed for context. The full program follows at the end, taken from a `Final solution` banner section if there is one, otherwise from the last step.

## Git workflow

Each note or update goes on its own `docs/<kebab-topic>` branch (e.g. `docs/augmented-assignments`) and is merged into `main` through a GitHub PR. Commit messages are short and imperative, e.g. "Add Augmented Assignments notes".
