#!/usr/bin/env python3
"""Compare the verses with their source, ValmikiRamayanam-GitaPress, and copy them again if asked.

usage: python3 check_source.py [--write] [--source ../ValmikiRamayanam-GitaPress] [file.tex ...]

A verse is found by its number (%kanda-sarga-verse, with ab or cd for a half). Without files, every stotra here is
checked. Files of stotra-sangrahah that carry these numbers can be named too."""
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
args = sys.argv[1:]
write = '--write' in args and not args.remove('--write')
source = here.parent / 'ValmikiRamayanam-GitaPress'
if '--source' in args:
    i = args.index('--source'); source = Path(args[i + 1]); del args[i:i + 2]
files = [Path(a) for a in args] or sorted(f for d in ('sangraha', 'kanda-*', 'parayana') for f in here.glob(f'{d}/*.tex'))
LINE = re.compile(r'\{(.*)\}(\s*)(?:%(\d+-\d+-\d+)(ab|cd)?\b(.*))?$')


def verses(lines):
    """(number, half, [line numbers]) of each numbered verse"""
    at = []
    for n, l in enumerate(lines):
        if re.match(r'\\\w*shloka\*?\s*$', l): at = []
        m = LINE.match(l)
        if m:
            at.append(n)
            if m[3]: yield m[3], m[4], at; at = []


text = lambda l: LINE.match(l)[1]
SRC = {}
for f in source.glob('TeX/*/*.tex'):
    ls = f.read_text(encoding='utf-8').splitlines()
    SRC.update({k: [text(ls[n]) for n in at] for k, _, at in verses(ls)})
if not SRC: sys.exit(f'no verses in {source}')
seen = differ = 0
for f in files:
    lines = f.read_text(encoding='utf-8').split('\n'); changed = 0
    for k, half, at in verses(lines):
        want = SRC[k]; want = want[:1] if half == 'ab' else want[1:] if half == 'cd' else want; seen += 1
        if len(want) != len(at): print(f'{f.name} {k}: {len(at)} lines here, {len(want)} in the source'); differ += 1; continue
        for n, w in zip(at, want):
            if text(lines[n]) != w:
                changed += 1
                if not write: print(f'{f.name} {k}{half or ""}\n   here   {text(lines[n])}\n   source {w}')
                lines[n] = '{' + w + '}' + lines[n][lines[n].rindex('}') + 1:]
    differ += changed
    if changed and write: f.write_text('\n'.join(lines), encoding='utf-8'); print(f'{f.name}: {changed} lines')
print(seen, 'verses,', differ, 'lines', 'copied again' if write else 'different')
sys.exit(bool(differ) and not write)
