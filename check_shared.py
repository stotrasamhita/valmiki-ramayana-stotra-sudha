#!/usr/bin/env python3
"""Compare the stotras that this book shares with stotra-sangrahah (shared.tsv).

usage: python3 check_shared.py [../stotra-sangrahah]

Only the text is compared, not the comment lines. A stotra corrected in one repo should be corrected in the other too."""
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
other = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / 'stotra-sangrahah'


def text(path):
    return [l.strip() for l in path.read_text(encoding='utf-8').splitlines() if l.strip() and not l.lstrip().startswith('%')]


bad = 0
for row in (here / 'shared.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    ours, theirs = row.split('\t')
    # a draft moves from drafts/ to stotras/ when it has been proofread
    found = next((p for p in (other / theirs, other / theirs.replace('drafts/', 'stotras/', 1)) if p.exists()), None)
    state = 'missing there' if found is None else 'same' if text(here / ours) == text(found) else 'DIFFERENT'
    bad += state != 'same'
    print(f'{state:14}{ours}')
sys.exit(bool(bad))
