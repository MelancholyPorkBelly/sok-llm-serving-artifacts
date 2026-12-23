from __future__ import annotations
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
BODY_FILES = ['en123.tex', 'en45.tex', 'en67.tex', 'en810.tex', 'en_evidence.tex', 'en_defenses.tex']


def display_intervals(text: str):
    """Return all table/figure environments, including their notes and captions."""
    intervals = []
    for env in ('table', 'figure'):
        for match in re.finditer(r'\\begin\{' + env + r'\*?\}', text):
            end = text.find(r'\end{' + env, match.end())
            if end >= 0:
                intervals.append((match.start(), end + len(r'\end{' + env)))
    return intervals


def citation_spans(text: str):
    for match in re.finditer(r'\\cite\{([^}]+)\}', text):
        yield match.start(), [x.strip() for x in match.group(1).split(',')]


all_keys = set()
substantive_keys = set()
for name in BODY_FILES:
    text = (ROOT / name).read_text(encoding='utf-8')
    intervals = display_intervals(text)
    for start, keys in citation_spans(text):
        in_display = any(a <= start <= b for a, b in intervals)
        for key in keys:
            all_keys.add(key)
            if not in_display:
                substantive_keys.add(key)

horizon_signals = {'r27'}
display_only = all_keys - substantive_keys
archival_substantive = substantive_keys - horizon_signals
archival_display_only = display_only - horizon_signals
assert len(all_keys) == 211, len(all_keys)
assert len(archival_substantive) == 127, len(archival_substantive)
assert len(archival_display_only) == 83, len(archival_display_only)
assert len(display_only) == 83, len(display_only)
print(f'all cited keys = {len(all_keys)} (210 archival + 1 horizon signal)')
print(f'substantive-prose archival keys = {len(archival_substantive)}')
print(f'display-only archival keys = {len(archival_display_only)}')
print('counting rule = citations inside tables/figures/notes are display-only; all others are substantive prose')
