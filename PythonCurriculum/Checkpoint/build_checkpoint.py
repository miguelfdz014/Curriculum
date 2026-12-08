#!/usr/bin/env python3
# The line above is a "shebang". It tells macOS/Linux which program runs this
# file if you ever run it directly (./build_checkpoint.py) instead of with
# python3 build_checkpoint.py.

"""Build a checkpoint of the PythonCurriculum modules as a PDF and Markdown.

Usage (from anywhere):
    python3 PythonCurriculum/Checkpoint/build_checkpoint.py
    python3 PythonCurriculum/Checkpoint/build_checkpoint.py --all
    python3 PythonCurriculum/Checkpoint/build_checkpoint.py --preview DIR

The first checkpoint contains every module. After that, a checkpoint only
contains modules that are NEW or UPDATED since the last checkpoint, so the
same unchanged module (e.g. Workshop 2) is never exported twice. Use --all to
force a full snapshot anyway.

The default run writes Checkpoint-NN_YYYY-MM-DD.pdf and .md next to this
script and records the checkpoint in manifest.json. --preview writes to DIR
and does NOT record anything, so it is safe for testing.

Only the standard library is used. The PDF is printed by Google Chrome in
headless mode (Chrome runs invisibly, with no window). Module order comes
from order.txt.
"""
# The text in triple quotes above is a "docstring": a string placed first in
# a file (or function) that documents it. argparse reuses its first line as
# the --help description further down.


# =============================================================================
#  Imports: tools from Python's standard library (nothing to install)
# =============================================================================

import argparse     # reads command-line options like --preview and --all
import datetime     # gives today's date for the file name
import difflib      # compares two lists of lines (used for workshop steps)
import getpass      # tells us the Mac account name (for the privacy check)
import hashlib      # makes a "fingerprint" of each file to detect changes
import html         # escapes text so <, > and & display safely in HTML
import json         # reads and writes manifest.json
import re           # regular expressions: patterns for matching text
import shutil       # shutil.which() finds programs installed on the system
import subprocess   # runs another program (Chrome) from Python
import sys          # sys.exit() and sys.stderr (where warnings are printed)
import tempfile     # creates a temporary folder that cleans itself up
from pathlib import Path  # Path objects make file paths easy to work with


# =============================================================================
#  Settings and constants
# =============================================================================
# Names written in ALL_CAPS are constants: values set once and never changed.

# __file__ is the path of this script. .resolve() turns it into a full path,
# and .parent is the folder it lives in (Checkpoint/).
HERE = Path(__file__).resolve().parent
CURRICULUM = HERE.parent                 # the PythonCurriculum/ folder
ORDER_FILE = HERE / 'order.txt'          # "/" joins paths on Path objects
MANIFEST_FILE = HERE / 'manifest.json'
TITLE = 'Python Curriculum'

# Places Chrome might be installed. The script uses the first one it finds.
CHROME_CANDIDATES = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    'google-chrome', 'chromium', 'chromium-browser',
]

# The four kinds of module, and how each one is labelled in the PDF.
# A dictionary maps a key (left of the colon) to a value (right of it).
KIND_LABELS = {
    'lesson': 'Lesson',
    'workshop': 'Workshop',
    'lab': 'Lab',
    'test': 'Test',
}

# --- Regular expressions --------------------------------------------------
# re.compile() prepares a pattern once so it can be reused quickly.
# A raw string r'...' keeps backslashes as-is, which regex patterns need.
#   ^ = start of line   $ = end of line   \s = any space   * = zero or more
#   {20,} = 20 or more of the thing before it

# "# =====..." (20+ equals signs): the big banner around a module title.
RULE_H1 = re.compile(r'^#\s*={20,}\s*$')
# "# -----..." (20+ dashes): the smaller banner around a section title.
RULE_H2 = re.compile(r'^#\s*-{20,}\s*$')
# A list item: up to 3 spaces, then "-", "*" or "1." and a space.
# The (...) parts are "groups" we can read back later with .group(n).
LIST_ITEM = re.compile(r'^(\s{0,3})([-*]|\d+\.)\s+(.*)$')
# A review-question line such as "Q1: ..." or "A: ...".
QA_LINE = re.compile(r'^(Q\d*|A)\s*:\s*(.*)$')
# A rough test for "this line looks like Python code" (an assignment, a call,
# an if/for/while line...). Used when a snippet can't be compiled.
CODE_LIKE = re.compile(
    r'^\s*(#|[\w.\[\]\'"]+\s*[-+*/%]?=[^=]|print\(|if |elif |else:|for |'
    r'while |def |return |import |from |[\w.]+\(.*\)\s*(#.*)?$)')


# =============================================================================
#  Data model: small classes that hold the parsed content
# =============================================================================
# A class is a blueprint for objects. __init__ runs when an object is
# created, and "self" is the object being built.

class Block:
    """One piece of content to draw on the page.

    kind is one of: p (paragraph), ul/ol (bullet/numbered list), pre
    (monospace text), code, task, note, output, diff (workshop step code).
    """

    def __init__(self, kind, **data):
        # **data collects any extra keyword arguments into a dictionary, e.g.
        # Block('p', text='Hi') gives data = {'text': 'Hi'}.
        self.kind = kind
        # Copy each key into the object, so we can write block.text later.
        self.__dict__.update(data)


class Section:
    """A part of a file under one banner title (e.g. "Step 3")."""

    def __init__(self, level, title):
        self.level = level      # 1 = big "===" banner, 2 = small "---" one
        self.title = title
        self.lines = []         # the raw lines of the file under this title
        self.blocks = []        # those lines turned into Block objects


class Module:
    """One note file, e.g. Variables/Variables.py."""

    def __init__(self, name, path):
        self.name = name                    # the folder name, e.g. Variables
        self.path = path
        self.text = path.read_text(encoding='utf-8')
        self.line_count = len(self.text.splitlines())
        # sha256 turns the whole file into a 64-character fingerprint. If even
        # one character changes, the fingerprint changes, which is how we
        # know a module was updated since the last checkpoint.
        self.sha = hashlib.sha256(self.text.encode()).hexdigest()
        self.kind = detect_kind(name)       # lesson, workshop, lab or test
        self.kind_label = KIND_LABELS[self.kind]
        self.is_workshop = self.kind == 'workshop'
        self.title = name
        self.intro = []          # blocks before the first section
        self.sections = []
        self.questions = []      # review questions as {'q': ..., 'a': ...}
        self.final_code = None   # a workshop's full program
        self.unit = None         # filled in from order.txt
        self.number = None       # e.g. "2.3"
        self.status = None       # None, 'new' or 'updated' (vs last checkpoint)
        self.anchor = 'm-' + name.lower()   # id used for links in the PDF


def detect_kind(name):
    """Work out the kind of module from its folder name.

    WorkShop1      -> workshop
    LabTipCalc     -> lab   ("Lab" + a capital letter or a digit)
    TestMyProgram  -> test  ("Test" + a capital letter or a digit)
    anything else  -> lesson

    Requiring a capital letter or digit after the prefix stops a lesson such
    as "Labels" or "Testing" from being mistaken for a lab or a test.
    """
    if name.lower().startswith('workshop'):
        return 'workshop'
    if re.match(r'Lab[A-Z0-9]', name):
        return 'lab'
    if re.match(r'Test[A-Z0-9]', name):
        return 'test'
    return 'lesson'


def title_from_name(name):
    """Make a readable title from a folder name, for files with no banner.

    "TestTipCalculator" -> "Tip Calculator"
    """
    # Remove a leading "Lab" or "Test" (the kind label already says it).
    rest = re.sub(r'^(Lab|Test)(?=[A-Z0-9])', '', name)
    # Put a space before each capital letter that follows a lowercase letter
    # or digit. (?<=...) and (?=...) look around a position without using up
    # any characters, so only a space gets inserted.
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])', ' ', rest) or name


# =============================================================================
#  Parsing: turning a commented .py file into sections and blocks
# =============================================================================

def strip_comment(line):
    """Remove the leading '#' and one space after it: '# hi' -> 'hi'."""
    s = line.lstrip()               # lstrip() removes spaces on the left
    if s.startswith('#'):
        s = s[1:]                   # slicing: everything after character 0
        if s.startswith(' '):
            s = s[1:]
    return s.rstrip()               # rstrip() removes spaces on the right


def split_sections(text):
    """Split a file into its banner sections.

    Returns three things (a tuple): the module title, the lines before the
    first section, and a list of Section objects.
    """
    lines = text.splitlines()
    sections = []
    current = Section(0, '')        # level 0 = text before any banner
    i = 0
    # A while loop (instead of for) because a banner uses up several lines at
    # once, so we move i forward by hand.
    while i < len(lines):
        line = lines[i]
        # Which banner rule (if any) does this line match? This is Python's
        # "conditional expression": A if condition else B.
        rule = RULE_H1 if RULE_H1.match(line) else (
            RULE_H2 if RULE_H2.match(line) else None)
        if rule:
            # A banner is: rule line, 1-3 title lines, the same rule again.
            j = i + 1
            title_lines = []
            while j < len(lines) and not rule.match(lines[j]) and \
                    lines[j].lstrip().startswith('#') and j - i <= 4:
                title_lines.append(strip_comment(lines[j]).strip())
                j += 1
            if j < len(lines) and rule.match(lines[j]) and title_lines:
                sections.append(current)        # close the previous section
                level = 1 if rule is RULE_H1 else 2
                # A title can wrap onto two lines; join them with a space.
                current = Section(level, ' '.join(t for t in title_lines if t))
                i = j + 1                       # jump past the whole banner
                continue
        current.lines.append(line)
        i += 1
    sections.append(current)

    # Drop empty sections. any(...) is True if at least one line has text.
    sections = [s for s in sections
                if s.title or any(l.strip() for l in s.lines)]

    # The first big banner is the module's title; its text is the intro.
    title, intro = '', []
    if sections and sections[0].level == 1:
        title = sections[0].title
        intro = sections[0].lines
        sections = sections[1:]
    elif sections and sections[0].level == 0:
        intro = sections[0].lines       # a file with no title banner
        sections = sections[1:]
    return title, intro, sections


def dedent(text):
    """Remove the indentation that every line shares."""
    lines = text.split('\n')
    # A list comprehension: build a list from a loop in one line.
    indents = [len(l) - len(l.lstrip()) for l in lines if l.strip()]
    cut = min(indents) if indents else 0
    return '\n'.join(l[cut:] for l in lines)


def looks_like_code(lines):
    """Guess whether some commented-out lines are Python code or prose."""
    body = [l for l in lines if l.strip()]
    if not body:
        return False
    if all(l.lstrip().startswith('#') for l in body):
        return False            # only comments, e.g. an expected-output note
    # Best test: ask Python itself. compile() checks the syntax without
    # running anything. Prose like "Example code:" is a SyntaxError.
    try:
        compile(dedent('\n'.join(lines)), '<note>', 'exec')
        return True
    except (SyntaxError, ValueError):
        pass                    # not valid on its own; try the rough test
    # Some examples are deliberately broken code (to show an error), so fall
    # back to: does every line at least LOOK like code?
    return all(CODE_LIKE.match(l) for l in body)


def trim_blank(lines):
    """Remove empty lines from the start and end of a list of lines."""
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


def groups(lines):
    """Split lines into groups separated by truly blank lines."""
    out, cur = [], []
    for line in lines:
        if line.strip():
            cur.append(line)
        elif cur:               # a blank line ends the current group
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def parse_blocks(lines):
    """Turn the raw lines of one section into a list of Blocks."""
    blocks = []
    for g in groups(lines):
        if all(l.lstrip().startswith('#') for l in g):
            # Every line is a comment: either commented-out code, or prose.
            stripped = [strip_comment(l) for l in g]
            if looks_like_code(stripped):
                add_code(blocks, stripped, live=False)
            else:
                blocks.extend(parse_prose(stripped))
        else:
            # Real ("live") code that Python would run.
            add_code(blocks, [l.rstrip() for l in g], live=True)
    return merge_pre(blocks)


def add_code(blocks, lines, live):
    """Add code, joining it to the previous code block when they touch."""
    lines = trim_blank(lines)
    # blocks[-1] is the last item in the list.
    if blocks and blocks[-1].kind == 'code' and blocks[-1].live == live:
        blocks[-1].lines += [''] + lines
    else:
        blocks.append(Block('code', lines=lines, live=live))


def merge_pre(blocks):
    """Join monospace blocks that are only split by a blank line."""
    out = []
    for b in blocks:
        if b.kind == 'pre' and out and out[-1].kind == 'pre':
            out[-1].lines += [''] + b.lines
        else:
            out.append(b)
    return out


def parse_prose(lines):
    """Turn comment text into paragraphs, lists, callouts and code."""
    # Step 1: split into paragraphs at empty lines.
    paras, cur = [], []
    for line in lines:
        if line.strip():
            cur.append(line)
        elif cur:
            paras.append(cur)
            cur = []
    if cur:
        paras.append(cur)

    blocks = []
    for para in paras:
        # "Expected output:" keeps its lines exactly, like a terminal.
        if para[0].strip().startswith('Expected output'):
            blocks.append(Block('output', lines=para[1:]))
            continue
        # An indented paragraph with lined-up columns is a table: keep the
        # spacing. re.search finds the pattern anywhere in the line; here
        # \S {2,}\S means "text, two or more spaces, text".
        if all(l[:1] == ' ' for l in para) and any(
                re.search(r'\S {2,}\S', l) for l in para):
            blocks.append(Block('pre', lines=list(para)))
            continue

        # Step 2: read the paragraph line by line. "mode" remembers what we
        # are in the middle of: a paragraph, a list, or indented code.
        mode = None
        for line in para:
            indent = len(line) - len(line.lstrip())
            item = LIST_ITEM.match(line)
            if item and mode != 'pre':
                # A new list item. item.group(2) is "-", "*" or e.g. "3.".
                kind = 'ol' if item.group(2)[0].isdigit() else 'ul'
                if not (blocks and blocks[-1].kind == kind and mode == 'list'):
                    # Numbered lists remember their first number, so a list
                    # split by a code example continues 1, 2, 3 correctly.
                    start = int(item.group(2)[:-1]) if kind == 'ol' else 1
                    blocks.append(Block(kind, items=[], start=start))
                blocks[-1].items.append(item.group(3).strip())
                mode = 'list'
            elif mode == 'list' and indent > 0:
                # An indented line right after an item continues that item.
                blocks[-1].items[-1] += ' ' + line.strip()
            elif indent >= 4 or (mode == 'pre' and indent > 0):
                # Indented 4+ spaces inside prose: a small code example.
                if mode != 'pre':
                    blocks.append(Block('pre', lines=[]))
                    mode = 'pre'
                blocks[-1].lines.append(line)
            elif mode == 'p':
                blocks[-1].text += ' ' + line.strip()   # same paragraph
            else:
                blocks.append(Block('p', text=line.strip()))
                mode = 'p'

    # Step 3: paragraphs that start with a label become coloured callouts.
    for b in blocks:
        if b.kind == 'p':
            m = re.match(r'^(Task|Important|Note|Tip)\s*:\s*(.*)$', b.text)
            if m:
                b.label = m.group(1)
                b.kind = 'task' if b.label == 'Task' else 'note'
                b.text = m.group(2)
        if b.kind == 'pre':
            b.lines = dedent('\n'.join(b.lines)).split('\n')
            b.is_code = looks_like_code(b.lines)  # colour it only if code
    return blocks


def parse_questions(lines):
    """Read "Q1: ... / A: ..." pairs from the Review Questions section."""
    qs = []
    for raw in lines:
        s = strip_comment(raw) if raw.lstrip().startswith('#') else raw
        if not s.strip():
            continue
        m = QA_LINE.match(s.strip())
        if m and m.group(1).startswith('Q'):
            qs.append({'q': m.group(2).strip(), 'a': ''})   # a new question
        elif m and qs:
            qs[-1]['a'] = m.group(2).strip()                # its answer
        elif qs:
            # A wrapped line continues the answer (or the question, if the
            # answer hasn't started yet).
            key = 'a' if qs[-1]['a'] else 'q'
            qs[-1][key] += ' ' + s.strip()
    return qs


def parse_module(module):
    """Fill in a Module's title, intro, sections and questions."""
    title, intro, sections = split_sections(module.text)
    module.title = title or title_from_name(module.name)
    module.intro = parse_blocks(intro)
    for s in sections:
        if s.level == 1 and s.title.lower().startswith('review question'):
            module.questions = parse_questions(s.lines)
            continue
        s.blocks = parse_blocks(s.lines)
        module.sections.append(s)
    if module.is_workshop:
        shape_workshop(module)


# =============================================================================
#  Workshops: show each step's new code, then the full final program
# =============================================================================
# Each workshop step repeats all the code so far plus a few new lines. To
# avoid printing the same code 20 times, we compare each step with the one
# before it and show only what was added.

def norm(line):
    """Prepare a line for comparison, ignoring how comments are lined up.

    'print(x)      # 5' and 'print(x)  # 5' count as the same line.
    Leading spaces are kept, because indentation matters in Python.
    """
    # partition splits a string into (before, separator, after).
    code, sep, comment = line.partition('  #')
    return (code.rstrip() + (' #' + comment.strip() if sep else '')).rstrip()


def code_diff(prev, cur):
    """Compare the previous step's code with this step's.

    Returns (rows, number_of_new_lines). Each row is a pair (state, line)
    where state is 'new', 'context' (shown faded) or 'gap' (code skipped).
    """
    # SequenceMatcher finds the parts two lists have in common.
    sm = difflib.SequenceMatcher(None, [norm(l) for l in prev],
                                 [norm(l) for l in cur], autojunk=False)
    new = set()     # a set holds unique values: the indexes of new lines
    # get_opcodes() describes how to turn prev into cur: "equal", "insert",
    # "delete" or "replace", with index ranges. j1:j2 is the range in cur.
    for tag, _i1, _i2, j1, j2 in sm.get_opcodes():
        if tag in ('insert', 'replace'):
            new.update(j for j in range(j1, j2) if cur[j].strip())
    if not new:
        return [], 0

    show = {}       # line index -> 'new' or 'context'
    for j in sorted(new):
        show[j] = 'new'
        # For an indented new line, also show the lines it sits inside (like
        # its "if ...:" header), so you can tell where the code goes.
        indent = len(cur[j]) - len(cur[j].lstrip())
        k = j - 1
        while indent > 0 and k >= 0:
            line = cur[k]
            ind = len(line) - len(line.lstrip())
            if line.strip() and ind < indent and \
                    not line.lstrip().startswith('#'):
                show.setdefault(k, 'context')   # don't overwrite 'new'
                indent = ind
            k -= 1

    # Build the rows, adding a "gap" marker where unchanged code is skipped.
    rows, last = [], None
    for j in sorted(show):
        if last is not None and j > last + 1:
            skipped = cur[last + 1:j]
            rows.append(('gap', '') if any(l.strip() for l in skipped)
                        else ('context', ''))
        rows.append((show[j], cur[j]))
        last = j
    if min(show) > 0 and any(l.strip() for l in cur[:min(show)]):
        rows.insert(0, ('gap', ''))     # code skipped before the first row
    if last < len(cur) - 1 and any(l.strip() for l in cur[last + 1:]):
        rows.append(('gap', ''))        # code skipped after the last row
    return rows, len(new)


def shape_workshop(module):
    """Swap each step's full code for just its new lines, and keep the
    complete program for a "Final Program" section at the end."""
    prev = []
    last_solution = None
    final_section = None
    for s in module.sections:
        if s.level == 1 and 'final' in s.title.lower():
            final_section = s       # e.g. "Final solution (uncommented...)"
            continue
        # enumerate() gives (index, item) pairs while looping.
        codes = [i for i, b in enumerate(s.blocks) if b.kind == 'code']
        if not codes:
            continue
        idx = codes[-1]             # a step's LAST code block is its answer
        cur = s.blocks[idx].lines
        rows, n_new = code_diff(prev, cur)
        s.blocks[idx] = Block('diff', rows=rows, n_new=n_new, first=not prev)
        prev = cur
        last_solution = cur
    if final_section is not None:
        module.sections.remove(final_section)
        module.final_code = final_section
    elif last_solution:
        final = Section(1, 'Final Program')
        final.blocks = [Block('code', lines=last_solution, live=True)]
        module.final_code = final


# =============================================================================
#  Order (order.txt) and history (manifest.json)
# =============================================================================

def discover():
    """Find every module: a folder <Name> that contains <Name>.py."""
    found = {}
    for d in sorted(CURRICULUM.iterdir()):      # iterdir() lists a folder
        f = d / (d.name + '.py')
        if d.is_dir() and f.is_file():
            found[d.name] = f
    return found


def load_order(found):
    """Read order.txt and return a list of units, each with its modules."""
    units, current, listed = [], None, set()
    for raw in ORDER_FILE.read_text().splitlines():
        line = raw.strip()
        # Skip blank lines and "# comments" (but not "## Unit" headings).
        if not line or (line.startswith('#') and not line.startswith('##')):
            continue
        if line.startswith('##'):
            current = {'title': line.lstrip('#').strip(), 'modules': []}
            units.append(current)
            continue
        if line not in found:
            # print(..., file=sys.stderr) prints to the error stream, so
            # warnings stand out from normal output.
            print(f'warning: order.txt lists {line}, which has no '
                  f'{line}/{line}.py', file=sys.stderr)
            continue
        if current is None:
            current = {'title': 'Modules', 'modules': []}
            units.append(current)
        current['modules'].append(Module(line, found[line]))
        listed.add(line)

    # Modules that exist but aren't in order.txt still get included.
    extra = [n for n in found if n not in listed]
    if extra:
        print('warning: not in order.txt, added at the end: '
              + ', '.join(extra), file=sys.stderr)
        units.append({'title': 'Not Yet Ordered',
                      'modules': [Module(n, found[n]) for n in extra]})

    # Number everything: unit 2's third module is "2.3".
    for u_i, unit in enumerate(units, 1):        # 1 = start counting at 1
        unit['number'] = u_i
        unit['anchor'] = f'unit-{u_i}'
        for m_i, m in enumerate(unit['modules'], 1):
            m.unit = unit
            m.number = f'{u_i}.{m_i}'
    return units


def load_manifest():
    """Read the history of past checkpoints (or start an empty one)."""
    if MANIFEST_FILE.exists():
        return json.loads(MANIFEST_FILE.read_text())
    return {'checkpoints': []}


def changes_since(manifest, modules):
    """Compare today's modules with the last checkpoint.

    Returns None for the very first checkpoint, otherwise a dictionary with
    the added, changed and removed modules.
    """
    if not manifest['checkpoints']:
        return None
    last = manifest['checkpoints'][-1]
    old = last['modules']       # {module name: fingerprint} at that time
    now = {m.name: m.sha for m in modules}   # a "dict comprehension"
    return {
        'since': last,
        'added': [m for m in modules if m.name not in old],
        'changed': [m for m in modules
                    if m.name in old and old[m.name] != m.sha],
        'removed': [n for n in old if n not in now],
    }


def pick_modules(units, changes, full):
    """The no-repeat rule: decide which modules go in this checkpoint.

    - First checkpoint, or --all: every module.
    - Otherwise: only modules that are new or were edited since the last
      checkpoint. Unchanged modules were already exported, so they are left
      out instead of appearing twice.

    Returns the units again, keeping only units that still have modules.
    """
    if changes is None or full:
        return units
    for m in changes['added']:
        m.status = 'new'
    for m in changes['changed']:
        m.status = 'updated'
    picked = []
    for u in units:
        mods = [m for m in u['modules'] if m.status]
        if mods:
            # {**u, ...} copies the dictionary u and replaces 'modules'.
            picked.append({**u, 'modules': mods})
    return picked


# =============================================================================
#  Privacy check
# =============================================================================

def find_private_info(text):
    """Look for personal details that should never end up in an export.

    Checks for your home folder path (it contains your Mac account name) and
    the account name itself. Returns a list of what was found.
    """
    found = []
    home = str(Path.home())             # e.g. /Users/<your account name>
    user = getpass.getuser()            # your Mac account name
    if home in text:
        found.append('your home folder path')
    # Only check names of 3+ letters, so a short name doesn't match by luck.
    if len(user) >= 3 and user.lower() in text.lower():
        found.append('your Mac account name')
    if re.search(r'/Users/[^/\s]+/', text):
        found.append('a /Users/... file path')
    return found


# =============================================================================
#  Inline text and syntax highlighting
# =============================================================================

# set() of words, made by splitting a long string at whitespace.
KEYWORDS = set('''False None True and as assert async await break class
continue def del elif else except finally for from global if import in is
lambda nonlocal not or pass raise return try while with yield match
case'''.split())
BUILTINS = set('''print type isinstance int float str bool len round abs pow
input range list dict set tuple min max sum sorted divmod id repr format
complex enumerate zip'''.split())

# One pattern with four named alternatives: (?P<name>...) names a group.
# re.X ("verbose") lets the pattern span lines and ignore the spaces in it.
TOKEN = re.compile(r'''
    (?P<comment>\#.*$)
  | (?P<string>[rRbBfFuU]{0,2}("""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|
       "(\\.|[^"\\])*"|'(\\.|[^'\\])*'))
  | (?P<number>\b\d+(\.\d+)?([eE][-+]?\d+)?j?\b)
  | (?P<name>[A-Za-z_]\w*)
''', re.X)


def highlight(line):
    """Wrap parts of a line of Python in coloured <span> tags."""
    out, pos = [], 0
    # finditer() walks over every match of the pattern in the line.
    for m in TOKEN.finditer(line):
        out.append(html.escape(line[pos:m.start()]))   # text between tokens
        text = html.escape(m.group(0))
        kind = m.lastgroup          # which named group matched
        if kind == 'name':
            word = m.group(0)
            if word in KEYWORDS:
                kind = 'kw'
            elif word in BUILTINS and line[m.end():m.end() + 1] == '(':
                kind = 'fn'         # a built-in function being called
            else:
                kind = None         # an ordinary name: no colour
        out.append(f'<span class="t-{kind}">{text}</span>' if kind else text)
        pos = m.end()
    out.append(html.escape(line[pos:]))
    return ''.join(out)


def inline_html(text):
    """Escape prose for HTML and style `code` and function() names."""
    parts = text.split('`')
    out = []
    for i, part in enumerate(parts):
        if i % 2:   # odd pieces were between backticks: `like this`
            out.append(f'<code>{html.escape(part)}</code>')
        else:
            esc = html.escape(part)
            # Also style words like print() or str.upper() as code.
            esc = re.sub(r'(?<![\w>])([A-Za-z_][\w.]*\(\))',
                         r'<code>\1</code>', esc)
            out.append(esc)
    return ''.join(out)


def inline_md(text):
    """The Markdown version of inline_html: wrap function() names in `."""
    if '`' in text:
        return text
    return re.sub(r'(?<![\w`])([A-Za-z_][\w.]*\(\))', r'`\1`', text)


# =============================================================================
#  HTML rendering (Chrome prints this HTML to the PDF)
# =============================================================================

def code_html(lines, cls='code'):
    body = '\n'.join(highlight(l) for l in trim_blank(list(lines)))
    return f'<pre class="{cls}">{body}</pre>'


def block_html(b):
    """Return the HTML for one Block."""
    if b.kind == 'p':
        return f'<p>{inline_html(b.text)}</p>'
    if b.kind in ('ul', 'ol'):
        items = ''.join(f'<li>{inline_html(t)}</li>' for t in b.items)
        start = f' start="{b.start}"' if b.start != 1 else ''
        return f'<{b.kind}{start}>{items}</{b.kind}>'
    if b.kind == 'pre':
        if b.is_code:
            return code_html(b.lines, 'code example')
        # chr(10) is the newline character (a backslash isn't allowed
        # inside an f-string's {} in older Python versions).
        return f'<pre class="plain">{html.escape(chr(10).join(b.lines))}</pre>'
    if b.kind == 'code':
        label = ('<div class="code-label">Runnable code</div>'
                 if b.live else '')
        return label + code_html(b.lines)
    if b.kind == 'task':
        return (f'<div class="task"><span class="label">Task</span>'
                f'<p>{inline_html(b.text)}</p></div>')
    if b.kind == 'note':
        return (f'<div class="note"><span class="label">{b.label}</span>'
                f'<p>{inline_html(b.text)}</p></div>')
    if b.kind == 'output':
        out = html.escape('\n'.join(b.lines))
        return (f'<div class="code-label">Expected output</div>'
                f'<pre class="output">{out}</pre>')
    if b.kind == 'diff':
        if not b.rows:
            return ('<p class="muted">No new lines in this step: existing '
                    'code was only removed or reformatted.</p>')
        plural = 's' if b.n_new != 1 else ''
        label = ('Code for this step' if b.first else
                 f'New in this step ({b.n_new} line{plural})')
        rows = []
        for state, line in b.rows:      # unpack each (state, line) pair
            if state == 'gap':
                rows.append('<span class="gap">···</span>')
            else:
                rows.append(f'<span class="{state}">{highlight(line)}</span>')
        return (f'<div class="code-label">{label}</div>'
                f'<pre class="code diff">{chr(10).join(rows)}</pre>')
    # raise stops the program with an error: a block kind we forgot.
    raise ValueError(b.kind)


def qa_html(questions):
    cards = []
    for i, q in enumerate(questions, 1):
        cards.append(
            f'<div class="qa"><div class="q"><span class="qn">Q{i}</span>'
            f'{inline_html(q["q"])}</div><div class="a"><span class="an">A'
            f'</span>{inline_html(q["a"])}</div></div>')
    return ''.join(cards)


def status_badge(m):
    """A small "NEW" or "UPDATED" tag for partial checkpoints."""
    if not m.status:
        return ''
    return f'<span class="badge {m.status}">{m.status}</span>'


def module_html(m):
    """Return the HTML for a whole module, starting on a new page."""
    rel = f'{m.name}/{m.name}.py'   # a relative path only: no personal info
    parts = [f'<section class="module kind-{m.kind}" id="{m.anchor}">',
             f'<div class="eyebrow">Unit {m.unit["number"]} · '
             f'{m.kind_label} {m.number}{status_badge(m)}</div>',
             f'<h2>{html.escape(m.title)}</h2>',
             f'<div class="source">{rel} · {m.line_count} lines</div>']
    if m.is_workshop:
        parts.append('<p class="muted how">Each step shows its task and only '
                     'the lines of code it adds, with the surrounding line '
                     'dimmed for context. The full program is at the end.'
                     '</p>')
    # "parts += [...]" adds every item of the new list to parts.
    parts += [block_html(b) for b in m.intro]
    for s in m.sections:
        cls = ' class="step"' if s.title.lower().startswith('step') else ''
        parts.append(f'<h3{cls}>{html.escape(s.title)}</h3>')
        parts += [block_html(b) for b in s.blocks]
    if m.final_code:
        parts.append('<h3 class="final">Final Program</h3>')
        parts += [block_html(b) for b in m.final_code.blocks]
    if m.questions:
        parts.append('<h3>Review Questions</h3>')
        parts.append(qa_html(m.questions))
    parts.append('</section>')
    return '\n'.join(parts)


def stats_html(modules, units):
    """The row of big numbers on the cover. Kinds with 0 modules are hidden,
    so Lab and Test only appear once you have some."""
    counts = [(len(units), 'units')]
    for kind, label in KIND_LABELS.items():     # .items() gives key, value
        n = sum(m.kind == kind for m in modules)   # True counts as 1
        if n:
            counts.append((n, label.lower() + 's'))
    counts.append((sum(len(m.questions) for m in modules),
                   'review questions'))
    counts.append((f'{sum(m.line_count for m in modules):,}',  # 5,012
                   'lines of notes'))
    return ''.join(f'<div><b>{n}</b><span>{label}</span></div>'
                   for n, label in counts)


def build_html(units, number, date, changes):
    """Assemble the full HTML document: cover, contents, modules, appendix."""
    modules = [m for u in units for m in u['modules']]  # nested comprehension
    label = f'Checkpoint {number:02d}'       # :02d pads to 2 digits: 01, 02
    partial = any(m.status for m in modules)

    # --- Table of contents ---
    toc = []
    for u in units:
        toc.append(f'<div class="toc-unit"><a href="#{u["anchor"]}">'
                   f'Unit {u["number"]} · {html.escape(u["title"])}</a></div>')
        for m in u['modules']:
            toc.append(f'<div class="toc-mod"><span class="toc-num">'
                       f'{m.number}</span><a href="#{m.anchor}">'
                       f'{html.escape(m.title)}</a>{status_badge(m)}'
                       f'<span class="toc-kind k-{m.kind}">{m.kind_label}'
                       f'</span></div>')

    if partial:
        since = changes['since']['number']
        note = (f'Only what is new or updated since Checkpoint {since:02d}: '
                f'{len(changes["added"])} new and {len(changes["changed"])} '
                f'updated module(s). Unchanged modules are in earlier '
                f'checkpoints, so nothing is repeated.')
    else:
        note = ('A snapshot of every lesson, workshop, lab and test in '
                '<code>PythonCurriculum/</code>, in learning order: notes, '
                'code examples, workshop steps and review questions.')

    body = [f'''
<section class="cover">
  <div class="cover-top">{TITLE}</div>
  <h1>{label}</h1>
  <div class="cover-date">{date:%B %-d, %Y}</div>
  <div class="stats">{stats_html(modules, units)}</div>
  <p class="cover-note">{note}</p>
</section>
<section class="toc">
  <h2 class="plain-h">Contents</h2>
  {''.join(toc)}
  <div class="toc-unit"><a href="#appendix">Appendix · All Review Questions</a></div>
</section>''']
    if changes:
        body.append(changes_html(changes))
    for u in units:
        body.append(f'<div class="unit-head" id="{u["anchor"]}">Unit '
                    f'{u["number"]}<span>{html.escape(u["title"])}</span>'
                    f'</div>')
        body += [module_html(m) for m in u['modules']]

    # --- Appendix: every review question in one place ---
    appendix = ['<section class="appendix" id="appendix">',
                '<h2>Appendix: All Review Questions</h2>',
                '<p class="muted">Every review question in this checkpoint, '
                'in one place for self-testing.</p>']
    for m in modules:
        if m.questions:
            appendix.append(f'<h3>{m.number} · {html.escape(m.title)}</h3>')
            appendix.append(qa_html(m.questions))
    appendix.append('</section>')
    body.append('\n'.join(appendix))

    css = CSS.replace('%FOOTER%', f'{TITLE} · {label}')
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<title>{TITLE} — {label}</title><style>{css}</style></head>'
            f'<body>{"".join(body)}</body></html>')


def changes_html(c):
    """The "What's New" page (from the second checkpoint on)."""
    rows = []
    for title, ms in (('New modules', c['added']),
                      ('Updated modules', c['changed'])):
        if ms:
            items = ''.join(f'<li><a href="#{m.anchor}">{m.number} · '
                            f'{html.escape(m.title)}</a></li>' for m in ms)
            rows.append(f'<h3>{title}</h3><ul>{items}</ul>')
    if c['removed']:
        items = ''.join(f'<li>{html.escape(n)}</li>' for n in c['removed'])
        rows.append(f'<h3>Removed</h3><ul>{items}</ul>')
    if not rows:
        rows.append('<p>No modules changed.</p>')
    since = c['since']
    return (f'<section class="changes"><h2 class="plain-h">What\'s New Since '
            f'Checkpoint {since["number"]:02d}</h2><p class="muted">Compared '
            f'with the checkpoint from {since["date"]}.</p>{"".join(rows)}'
            f'</section>')


# The page design. CSS (Cascading Style Sheets) controls how HTML looks.
# @page sets the paper size, margins, and the footer with page numbers.
CSS = r'''
@page {
  size: Letter;
  margin: 0.75in 0.8in 0.8in;
  @bottom-left { content: "%FOOTER%"; font: 8pt "Avenir Next"; color: #8a948f; }
  @bottom-right { content: counter(page); font: 8pt "Avenir Next"; color: #8a948f; }
}
@page :first { @bottom-left { content: none; } @bottom-right { content: none; } }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font: 10.5pt/1.55 Charter, Georgia, serif; color: #1f2522; margin: 0; }
a { color: inherit; text-decoration: none; }
h2, h3, .eyebrow, .source, .code-label, .label, .toc-unit, .toc-mod,
.unit-head, .stats, .cover-top, .cover-date, .qn, .an, .badge {
  font-family: "Avenir Next", Avenir, "Helvetica Neue", sans-serif;
}
h2 { font-size: 21pt; line-height: 1.2; font-weight: 600; margin: 4pt 0 2pt;
     color: #173b30; }
h3 { font-size: 12.5pt; font-weight: 600; color: #2f5d50; margin: 20pt 0 6pt;
     padding-bottom: 3pt; border-bottom: 1px solid #dde5e0;
     break-after: avoid; }
h3.step { font-size: 11pt; color: #173b30; border-bottom: none;
          margin-top: 18pt; text-transform: uppercase; letter-spacing: .06em; }
h3.final { font-size: 13pt; border-bottom: 2px solid #2f5d50; margin-top: 26pt; }
p { margin: 0 0 7pt; }
ul, ol { margin: 0 0 8pt; padding-left: 18pt; }
li { margin-bottom: 3pt; }
code { font: 0.86em Menlo, "SF Mono", monospace; background: #eef3f0;
       padding: 0.5pt 3pt; border-radius: 3px; color: #173b30; }
.muted { color: #66706b; font-size: 9.5pt; }
.how { font-style: italic; }

/* cover and contents */
.cover { height: 9.2in; display: flex; flex-direction: column;
         justify-content: center; break-after: page; }
.cover-top { font-size: 12pt; letter-spacing: .25em; text-transform: uppercase;
             color: #2f5d50; font-weight: 600; }
.cover h1 { font: 600 46pt/1.05 "Avenir Next", sans-serif; color: #173b30;
            margin: 10pt 0 6pt; }
.cover-date { font-size: 13pt; color: #66706b; }
.stats { display: flex; gap: 22pt; margin: 40pt 0 28pt; padding: 16pt 0;
         border-top: 2px solid #2f5d50; border-bottom: 1px solid #dde5e0; }
.stats div { display: flex; flex-direction: column; }
.stats b { font-size: 22pt; font-weight: 600; color: #173b30; }
.stats span { font-size: 8.5pt; color: #66706b; text-transform: uppercase;
              letter-spacing: .08em; }
.cover-note { max-width: 4.8in; color: #3d4742; }
.toc, .changes { break-after: page; }
.plain-h { margin-bottom: 14pt; }
.toc-unit { font-weight: 600; font-size: 11pt; color: #2f5d50;
            margin: 14pt 0 4pt; }
.toc-mod { display: flex; align-items: baseline; font-size: 10pt;
           padding: 2.5pt 0; border-bottom: 1px dotted #d4dcd7; }
.toc-num { width: 30pt; color: #8a948f; }
.toc-mod a { flex: 1; }
.toc-kind { font-size: 8pt; color: #8a948f; text-transform: uppercase;
            letter-spacing: .06em; margin-left: 8pt; }
.toc-kind.k-lab { color: #8a5a12; }
.toc-kind.k-test { color: #2f5f8f; }

/* "NEW" / "UPDATED" tags */
.badge { display: inline-block; font-size: 6.5pt; font-weight: 700;
         letter-spacing: .1em; text-transform: uppercase; padding: 1pt 4pt;
         border-radius: 3px; margin-left: 6pt; vertical-align: 1pt; }
.badge.new { background: #e3f1e8; color: #2f5d50; }
.badge.updated { background: #fdf0d5; color: #8a5a12; }

/* units and modules */
.unit-head { break-before: page; font-size: 10pt; color: #2f5d50;
             text-transform: uppercase; letter-spacing: .2em; font-weight: 600;
             padding: 0 0 26pt; }
.unit-head span { display: block; font-size: 26pt; letter-spacing: 0;
                  text-transform: none; color: #173b30; margin-top: 4pt;
                  padding-bottom: 12pt; border-bottom: 3px solid #2f5d50; }
.module { break-before: page; }
.unit-head + .module { break-before: avoid; }
.eyebrow { font-size: 8.5pt; text-transform: uppercase; letter-spacing: .14em;
           color: #2f5d50; font-weight: 600; }
.kind-lab .eyebrow { color: #8a5a12; }
.kind-test .eyebrow { color: #2f5f8f; }
.source { font-size: 8.5pt; color: #8a948f; margin-bottom: 14pt; }

/* code */
pre { font: 8.4pt/1.5 Menlo, "SF Mono", monospace; white-space: pre-wrap;
      margin: 0 0 10pt; padding: 8pt 10pt; border-radius: 4px; }
pre.code { background: #f4f6f5; border-left: 3px solid #2f5d50; }
pre.example { border-left-color: #a9bdb4; }
pre.plain { background: #fafbfa; border: 1px solid #e4eae6; color: #3d4742; }
pre.output { background: #1f2a26; color: #d7e7de; border-left: 3px solid #7fb59c; }
.code-label { font-size: 7.5pt; text-transform: uppercase; letter-spacing: .1em;
              color: #66706b; font-weight: 600; margin: 8pt 0 3pt;
              break-after: avoid; }
.t-comment { color: #7d8a84; font-style: italic; }
.t-string { color: #a0522d; }
.t-number { color: #7b4fa0; }
.t-kw { color: #1f5fa8; font-weight: bold; }
.t-fn { color: #2f7a5c; }
pre.diff .context { opacity: .45; }
pre.diff .new { background: #e3f1e8; display: inline-block; width: 100%;
                box-shadow: -10pt 0 0 #e3f1e8; }
pre.diff .gap { color: #7d8a84; font-weight: bold; letter-spacing: .2em; }

/* callouts */
.task, .note { border-radius: 4px; padding: 7pt 10pt 1pt; margin: 6pt 0 10pt;
               break-inside: avoid; }
.task { background: #fdf6e3; border-left: 3px solid #d9a521; }
.note { background: #eef4fb; border-left: 3px solid #5b8fc7; }
.label { display: block; font-size: 7.5pt; font-weight: 700;
         text-transform: uppercase; letter-spacing: .12em; color: #8a6a12;
         margin-bottom: 2pt; }
.note .label { color: #2f5f8f; }

/* review questions */
.qa { border: 1px solid #dde5e0; border-radius: 5px; margin: 0 0 7pt;
      break-inside: avoid; overflow: hidden; }
.qa .q { padding: 6pt 10pt; background: #f4f6f5; font-weight: 600; }
.qa .a { padding: 6pt 10pt; }
.qn, .an { display: inline-block; min-width: 22pt; font-size: 8pt;
           font-weight: 700; color: #2f5d50; }
.an { color: #a0522d; }
.appendix { break-before: page; }
.appendix h3 { font-size: 10.5pt; }
'''


# =============================================================================
#  Markdown rendering (for Notion and NotebookLM)
# =============================================================================
# Markdown is plain text with simple marks: # for headings, - for bullets,
# ``` around code, > for a quote box, ** for bold and _ for italics.

def block_md(b):
    """Return the Markdown for one Block."""
    if b.kind == 'p':
        return inline_md(b.text)
    if b.kind == 'ul':
        return '\n'.join(f'- {inline_md(t)}' for t in b.items)
    if b.kind == 'ol':
        return '\n'.join(f'{i}. {inline_md(t)}'
                         for i, t in enumerate(b.items, b.start))
    if b.kind == 'pre':
        lang = 'python' if b.is_code else 'text'
        return f'```{lang}\n' + '\n'.join(trim_blank(b.lines)) + '\n```'
    if b.kind == 'code':
        return '```python\n' + '\n'.join(trim_blank(b.lines)) + '\n```'
    if b.kind == 'task':
        return f'> **Task:** {inline_md(b.text)}'
    if b.kind == 'note':
        return f'> **{b.label}:** {inline_md(b.text)}'
    if b.kind == 'output':
        return ('**Expected output:**\n\n```text\n' + '\n'.join(b.lines)
                + '\n```')
    if b.kind == 'diff':
        if not b.rows:
            return '_No new lines in this step._'
        label = 'Code for this step' if b.first else 'New in this step'
        lines = ['# ...' if s == 'gap' else l for s, l in b.rows]
        return f'**{label}:**\n\n```python\n' + '\n'.join(lines) + '\n```'
    raise ValueError(b.kind)


def qa_md(questions):
    # Two spaces before a newline make a line break inside a paragraph.
    return '\n\n'.join(f'**Q{i}: {inline_md(q["q"])}**  \nA: '
                       f'{inline_md(q["a"])}'
                       for i, q in enumerate(questions, 1))


def build_md(units, number, date, changes):
    """Assemble the Markdown version of the checkpoint."""
    modules = [m for u in units for m in u['modules']]
    tag = lambda m: f' **[{m.status.upper()}]**' if m.status else ''
    # A lambda is a tiny one-line function: tag(m) returns the text above.
    out = [f'# {TITLE}: Checkpoint {number:02d}',
           f'_{date:%B %-d, %Y} · {len(modules)} modules · '
           f'{sum(len(m.questions) for m in modules)} review questions_']
    if any(m.status for m in modules):
        out.append(f'_Only modules that are new or updated since Checkpoint '
                   f'{changes["since"]["number"]:02d}. Unchanged modules are '
                   f'in earlier checkpoints._')
    out.append('## Contents')
    for u in units:
        out.append(f'**Unit {u["number"]}: {u["title"]}**\n\n' + '\n'.join(
            f'- {m.number} {m.title} ({m.kind_label}){tag(m)}'
            for m in u['modules']))
    if changes:
        out.append(f"## What's New Since Checkpoint "
                   f"{changes['since']['number']:02d}")
        for title, ms in (('New', changes['added']),
                          ('Updated', changes['changed'])):
            if ms:
                out.append(f'**{title}:**\n\n' + '\n'.join(
                    f'- {m.number} {m.title}' for m in ms))
        if changes['removed']:
            out.append('**Removed:** ' + ', '.join(changes['removed']))
        if not (changes['added'] or changes['changed'] or
                changes['removed']):
            out.append('No modules changed.')
    for u in units:
        out.append(f'---\n\n# Unit {u["number"]}: {u["title"]}')
        for m in u['modules']:
            out.append(f'## {m.number} {m.title}{tag(m)}')
            out.append(f'_{m.kind_label} · `{m.name}/{m.name}.py`_')
            if m.is_workshop:
                out.append('_Each step shows its task and only the code it '
                           'adds. The full program is at the end._')
            out += [block_md(b) for b in m.intro]
            for s in m.sections:
                out.append(f'### {s.title}')
                out += [block_md(b) for b in s.blocks]
            if m.final_code:
                out.append('### Final Program')
                out += [block_md(b) for b in m.final_code.blocks]
            if m.questions:
                out.append('### Review Questions')
                out.append(qa_md(m.questions))
    out.append('---\n\n# Appendix: All Review Questions')
    for m in modules:
        if m.questions:
            out.append(f'## {m.number} {m.title}')
            out.append(qa_md(m.questions))
    return '\n\n'.join(out) + '\n'


# =============================================================================
#  PDF printing and the main program
# =============================================================================

def find_chrome():
    for c in CHROME_CANDIDATES:
        path = c if Path(c).exists() else shutil.which(c)
        if path:
            return path
    sys.exit('error: Google Chrome or Chromium is needed to print the PDF.')


def print_pdf(html_text, pdf_path):
    """Save the HTML to a temporary file and let Chrome print it to PDF."""
    # "with" makes sure the temporary folder is deleted afterwards, even if
    # something goes wrong. Its path never appears inside the PDF.
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / 'checkpoint.html'
        src.write_text(html_text, encoding='utf-8')
        # subprocess.run() starts Chrome with these command-line options and
        # waits for it to finish. check=True raises an error if Chrome fails.
        subprocess.run([
            find_chrome(), '--headless', '--disable-gpu',
            '--no-pdf-header-footer',             # no URL or date printed
            '--generate-pdf-document-outline',    # clickable PDF bookmarks
            f'--user-data-dir={tmp}/profile',     # a throwaway Chrome profile
            f'--print-to-pdf={pdf_path}', src.as_uri(),
        ], check=True, capture_output=True)


def main():
    # argparse turns command-line words like --preview DIR into variables.
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--preview', metavar='DIR',
                    help='write the files to DIR and do not record the '
                         'checkpoint in manifest.json')
    ap.add_argument('--all', action='store_true',
                    help='include every module, even ones already exported')
    ap.add_argument('--html', action='store_true',
                    help='also keep the generated HTML')
    args = ap.parse_args()

    # 1. Find and read every module, in the order from order.txt.
    units = load_order(discover())
    modules = [m for u in units for m in u['modules']]
    for m in modules:
        parse_module(m)

    # 2. Compare with the last checkpoint and apply the no-repeat rule.
    manifest = load_manifest()
    number = len(manifest['checkpoints']) + 1
    date = datetime.date.today()
    changes = changes_since(manifest, modules)
    picked = pick_modules(units, changes, args.all)
    if not picked:
        last = manifest['checkpoints'][-1]['number']
        print(f'Nothing is new or updated since Checkpoint {last:02d}, so no '
              f'checkpoint was made. (Use --all for a full snapshot.)')
        return      # leave main() early: nothing to build

    # 3. Build the HTML (for the PDF) and the Markdown.
    html_text = build_html(picked, number, date, changes)
    md_text = build_md(picked, number, date, changes)

    # 4. Privacy check: refuse to write anything personal.
    problems = find_private_info(html_text + md_text)
    if problems:
        sys.exit('Stopped: the checkpoint would contain '
                 + ', '.join(problems) + '. Remove it from the notes and '
                 'run again. Nothing was written.')

    # 5. Write the files.
    out_dir = Path(args.preview).resolve() if args.preview else HERE
    out_dir.mkdir(parents=True, exist_ok=True)   # create the folder if needed
    stem = f'Checkpoint-{number:02d}_{date:%Y-%m-%d}'
    if args.html:
        (out_dir / f'{stem}.html').write_text(html_text, encoding='utf-8')
    (out_dir / f'{stem}.md').write_text(md_text, encoding='utf-8')
    print_pdf(html_text, out_dir / f'{stem}.pdf')

    # 6. Record the checkpoint (not for previews). Every module's fingerprint
    #    is saved, so the next checkpoint can tell what changed.
    included = [m.name for u in picked for m in u['modules']]
    if not args.preview:
        manifest['checkpoints'].append({
            'number': number,
            'date': date.isoformat(),
            'files': [f'{stem}.pdf', f'{stem}.md'],
            'included': included,
            'modules': {m.name: m.sha for m in modules},
        })
        MANIFEST_FILE.write_text(json.dumps(manifest, indent=2) + '\n')
    # Print only the file name, not the full path (it contains your
    # account name).
    print(f'Wrote {stem}.pdf and {stem}.md ({len(included)} of '
          f'{len(modules)} modules)')


# This is True only when the file is run directly (not imported by another
# file), so main() runs when you call python3 build_checkpoint.py.
if __name__ == '__main__':
    main()
