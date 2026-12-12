# https://tinypng.com/developers/reference/python

"""
1. Add your API under src/config/key.txt
2. Add your images under src/input
3. Run the script
4. Look for the tinified images under src/output
"""

# Imports

import tinify
from pathlib import Path
from progressbar import ProgressBar as pb

# Constants

PATH_KEY = Path('src/config/key.txt')
PATH_DEBUG = Path('src/logs/debug.txt')
PATH_INPUT = Path('src/input')
PATH_OUTPUT = Path('src/output')

# Config / initialization

if not PATH_INPUT.exists():
    PATH_INPUT.mkdir(parents=True)

if not PATH_INPUT.exists():
    PATH_INPUT.mkdir(parents=True)

with open(Path(PATH_KEY), 'r') as f:
    tinify.key = f.read().strip()

# Accumulate paths

def path_is_usable(path: Path) -> bool:
    return not any((
        'ds_store' in path.stem.lower()
    ,))

paths = list(filter(
    path_is_usable,
    Path('src/input').glob('*.*')
))

if paths:
    print(f'Found {len(paths)} images to convert')
else:
    print('No files found in input folder. Exiting')
    exit()

# Options

convert = input('Convert to webp? [Y/N; default N]: ').upper().strip()
convert = convert.startswith('Y')

# Convert

n_success = 0
n_failure = 0

for path in pb()(paths):

    try:
        source = tinify.from_file(PATH_INPUT / path.name)

        if not PATH_OUTPUT.exists():
            PATH_OUTPUT.mkdir(parents=True, exist_ok=True)
        
        if convert:
            source = source.convert(type='image/webp')
            source.to_file(PATH_OUTPUT / f'{path.stem}.webp')

        else:
            source.to_file(PATH_OUTPUT / path.name)

        n_success += 1

    except Exception as e:
        n_failure += 1

        if not PATH_DEBUG.exists():
            PATH_DEBUG.parent.mkdir(parents=True, exist_ok=True)

        with open(PATH_DEBUG, 'a') as f:
            f.write(f'{path}\n{e}\n\n')

# Report

word = 'Converted' if convert else 'Tinified'
print(f'{word} {n_success} / {len(paths)} ({n_success / len(paths) * 100:.2f})%')
if n_failure:
    print(f'Consult {PATH_DEBUG} for error log')
