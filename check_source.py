#!/usr/bin/env python3
"""Compare the verses here with the full text they come from, and copy them again if asked.

usage: python3 check_source.py [--write] [--source ../ValmikiRamayanam-GitaPress] [file.tex ...]

A verse is found by its number: %kanda-sarga-verse after it, with ab or cd for a half, or the printed number of an
\\anno...shloka. A verse made of the second half of one and the first half of the next is found by the first number.
Without files, every .tex file here is read. Only the words of the verse are compared and copied: titles,
colophons, notes, \\footnotemark and the zero-width marks stay as they are.

source-exceptions.tsv lists the places that differ on purpose (file, verse or *, reason). They are left alone.

Three things are only reported, never written, since they need an eye:
  another verse?   the text under that number is quite different, so the number may be wrong
  other lines      the verse is parted into lines differently
  by hand          the word that changed carries a footnote

--write also notes the commit of the source in source-commit.txt. The exit code is 1 while anything is left to do."""
import re
import subprocess
import sys
from difflib import SequenceMatcher
from pathlib import Path

here = Path(__file__).resolve().parent
NUMBERED = re.compile(r'\{(.*)\}\s*%\s*(\d+-\d+-\d+)(ab|cd)?\b.*$')
ANNOTATED = re.compile(r'\{(.*)\}\{([०-९]+-[०-९]+-[०-९]+)\}\s*(?:%.*)?$')
PLAIN = re.compile(r'\{(.*)\}\s*$')
MARK = re.compile(r'\\footnotemark(?:\[[^\]]*\])?(?:\{\})?')
DIGITS = str.maketrans('०१२३४५६७८९', '0123456789')
LIKE = 0.6  # below this the two are taken for different verses


def bare(t):
    return re.sub('[\u200c\u200d]', '', MARK.sub('', t))


def alike(ours, want):
    return SequenceMatcher(None, bare(''.join(ours)), ''.join(want), autojunk=False).ratio()


def verses(lines):
    """(number, half, [(line number, text)]) of each numbered verse"""
    at = []
    for n, l in enumerate(lines):
        if re.match(r'\s*\\\w*shloka\*?\s*$', l): at = []
        m = ANNOTATED.match(l) or NUMBERED.match(l)
        if m:
            yield m[2].translate(DIGITS), (m[3] if m.re is NUMBERED else None), at + [(n, m[1])]
            at = []
        elif m := PLAIN.match(l):
            at.append((n, m[1]))


def copied(ours, want):
    """want, with the marks of ours; None if a word that carries a footnote has changed"""
    a, b = ours.split(' '), want.split(' ')
    out = []
    for op, i, j, k, l in SequenceMatcher(None, [bare(w) for w in a], b, autojunk=False).get_opcodes():
        if op == 'equal': out += a[i:j]
        elif any(MARK.search(w) for w in a[i:j]): return None
        else: out += b[k:l]
    return ' '.join(out)


def main():
    args = sys.argv[1:]
    write = '--write' in args and not args.remove('--write')
    source = here.parent / 'ValmikiRamayanam-GitaPress'
    if '--source' in args:
        i = args.index('--source'); source = Path(args[i + 1]); del args[i:i + 2]
    files = [Path(a).resolve() for a in args] or sorted(here.rglob('*.tex'))
    name = lambda f: str(f.relative_to(here)) if f.is_relative_to(here) else str(f)

    master = {}
    for f in source.glob('TeX/*/*.tex'):
        for k, _, at in verses(f.read_text(encoding='utf-8').splitlines()):
            if k in master: sys.exit(f'{k} stands twice in {source}')
            master[k] = [t for _, t in at]
    if not master: sys.exit(f'no verses in {source}')

    exceptions = {}
    listed = here / 'source-exceptions.tsv'
    if listed.exists():
        for row in listed.read_text(encoding='utf-8').splitlines()[1:]:
            if row.strip(): file, verse, _ = row.split('\t', 2); exceptions[file, verse] = False

    seen = excepted = lines_changed = todo = 0
    for f in files:
        whole = (name(f), '*')
        if whole in exceptions: exceptions[whole] = True; continue
        lines = f.read_text(encoding='utf-8').split('\n'); changed = 0
        for k, half, at in verses(lines):
            seen += 1
            ours = [t for _, t in at]
            want = master.get(k)
            if want and half: want = want[:1] if half == 'ab' else want[1:]
            elif want and alike(ours, want) < LIKE:
                sarga, verse = k.rsplit('-', 1)
                across = want[1:] + master.get(f'{sarga}-{int(verse) + 1}', [])[:1]
                if len(across) == len(ours) and alike(ours, across) >= LIKE: want = across
            if want and [bare(t) for t in ours] == want: continue
            if (name(f), k) in exceptions: exceptions[name(f), k] = True; excepted += 1; continue
            place = f'{name(f)}:{at[-1][0] + 1} {k}{half or ""}'
            problem = None
            if not want: problem = 'no such verse in the source'
            elif alike(ours, want) < LIKE: problem = 'another verse?'
            elif len(want) != len(ours): problem = 'other lines'
            if problem:
                todo += 1; print(f'{place}  {problem}\n   here   {" / ".join(ours)}\n   source {" / ".join(want or [])}'); continue
            for (n, t), w in zip(at, want):
                if bare(t) == w: continue
                new = copied(t, w)
                print(f'{place}{"  by hand" if new is None else ""}\n   here   {t}\n   source {w}')
                if new is None or not write: todo += 1; continue
                lines[n] = lines[n].replace('{' + t + '}', '{' + new + '}', 1); changed += 1
        if changed: f.write_text('\n'.join(lines), encoding='utf-8'); lines_changed += changed
    if not args:
        for (file, verse), used in exceptions.items():
            if not used: print(f'source-exceptions.tsv: {file} {verse} is not needed any more')
    record = here / 'source-commit.txt'
    if write and (lines_changed or not record.exists()):
        git = lambda *a: subprocess.run(['git', '-C', str(source), *a], capture_output=True, text=True, check=True).stdout.strip()
        if git('status', '--porcelain', 'TeX'): print('the source has uncommitted changes: source-commit.txt not written')
        else: record.write_text(git('log', '-1', '--format=ValmikiRamayanam-GitaPress %H %cs') + '\n', encoding='utf-8')
    print(f'{seen} verses, {excepted} excepted, {lines_changed} lines copied, {todo} left to do')
    return bool(todo)


if __name__ == '__main__':
    sys.exit(main())
