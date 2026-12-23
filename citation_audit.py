from __future__ import annotations
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
BODY_FILES = ['en123.tex', 'en45.tex', 'en67.tex', 'en810.tex', 'en_evidence.tex', 'en_defenses.tex']
MAPS = [('en45.tex', 'tab:mech-map'), ('en810.tex', 'tab:transfer-defense-map')]


def citation_spans(text: str):
    for match in re.finditer(r'\\cite\{([^}]+)\}', text):
        yield match.start(), match.end(), [x.strip() for x in match.group(1).split(',')]


def map_intervals(name: str, text: str):
    intervals = []
    labels = [label for file_name, label in MAPS if file_name == name]
    for label in labels:
        marker = r'\label{' + label + '}'
        end_marker = r'\end{table'
        label_pos = text.find(marker)
        if label_pos < 0:
            raise AssertionError(f'missing {label}')
        start = text.rfind(r'\begin{table', 0, label_pos)
        end = text.find(end_marker, label_pos)
        if start < 0 or end < 0:
            raise AssertionError(f'cannot locate table span {label}')
        intervals.append((start, end + len(end_marker)))
    return intervals


all_keys = set()
outside_map_keys = set()
map_keys = set()
for name in BODY_FILES:
    text = (ROOT / name).read_text(encoding='utf-8')
    intervals = map_intervals(name, text)
    for start, end, keys in citation_spans(text):
        in_map = any(a <= start <= b for a, b in intervals)
        for key in keys:
            all_keys.add(key)
            if in_map:
                map_keys.add(key)
            else:
                outside_map_keys.add(key)
map_only = map_keys - outside_map_keys
archival_horizon = {'r27'}
outside_count = len(outside_map_keys)
map_only_count = len(map_only)
assert len(all_keys) == 211, len(all_keys)
assert len(all_keys - archival_horizon) == 210, len(all_keys - archival_horizon)
assert outside_count == 132, outside_count
assert len(outside_map_keys - archival_horizon) == 131, len(outside_map_keys - archival_horizon)
assert map_only_count == 79, map_only_count
print(f'all cited keys = {len(all_keys)} (210 archival + 1 horizon signal)')
print(f'outside-map archival keys = {len(outside_map_keys - archival_horizon)}')
print(f'map-only archival keys = {map_only_count}')
print('counting rule = Table I footnotes count as outside-map citations')
