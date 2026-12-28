#!/usr/bin/env python3
"""Checks the translation files: known IDs, one line each, valid UTF-8, text only. Exit code 1 on problems."""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
line_re = re.compile(r'^([A-Z][0-9]{3}_[0-9]{3}|[A-Z][A-Z0-9_]*) =(?: (.*))?$')
template = root / 'subtitles' / '_template.txt'
known = [m.group(1) for m in map(line_re.match, template.read_text('utf-8').splitlines()) if m]
problems = 0

def bad(path, n, msg):
    global problems
    problems += 1
    print(f'{path.relative_to(root)}:{n}: {msg}')

for path in sorted((root / 'subtitles').glob('*.txt')):
    if path.name == '_template.txt':
        continue
    if not re.fullmatch(r'[a-z]{2,3}(-[A-Za-z]{2,4})?\.txt', path.name):
        bad(path, 0, 'name it by its language code, like de.txt or pt-BR.txt')
    try:
        text = path.read_bytes().decode('utf-8')
    except UnicodeDecodeError as e:
        bad(path, 0, f'not UTF-8 ({e})')
        continue
    seen, filled = set(), 0
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        m = line_re.match(line.split('    #')[0].rstrip() if '    #' in line else line)
        if not m:
            bad(path, n, 'expected "ID = text"')
            continue
        sid, val = m.group(1), (m.group(2) or '').strip()
        if sid not in known:
            bad(path, n, f'unknown ID {sid}')
        if sid in seen:
            bad(path, n, f'{sid} appears twice')
        seen.add(sid)
        if val:
            filled += 1
            if len(val) > 400:
                bad(path, n, 'very long subtitle (over 400 characters)')
    print(f'{path.name}: {filled} of {len(known)} texts translated')

sys.exit(1 if problems else 0)
