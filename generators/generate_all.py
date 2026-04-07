"""
Master runner — executes all 35 module generators and reports results.
Usage: python generate_all.py
"""

import importlib
import glob
import os
import sys
import time

def main():
    gen_dir = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, gen_dir)

    base_dir = os.path.dirname(gen_dir)
    docx_dir = os.path.join(base_dir, 'docx')
    md_dir = os.path.join(base_dir, 'markdown')
    os.makedirs(docx_dir, exist_ok=True)
    os.makedirs(md_dir, exist_ok=True)

    scripts = sorted(glob.glob(os.path.join(gen_dir, 'generate_*_*.py')))

    if not scripts:
        print('No generator scripts found.')
        return

    print(f'Found {len(scripts)} generator scripts.\n')

    successes = []
    failures = []

    for script in scripts:
        module_name = os.path.basename(script)[:-3]
        print(f'Running {module_name}...')
        start = time.time()
        try:
            mod = importlib.import_module(module_name)
            mod.generate()
            elapsed = time.time() - start
            successes.append((module_name, elapsed))
            print(f'  OK ({elapsed:.1f}s)\n')
        except Exception as e:
            elapsed = time.time() - start
            failures.append((module_name, str(e)))
            print(f'  FAILED: {e} ({elapsed:.1f}s)\n')

    print('=' * 60)
    print(f'Results: {len(successes)} succeeded, {len(failures)} failed')
    print(f'Total generators: {len(scripts)}')

    if failures:
        print('\nFailed generators:')
        for name, err in failures:
            print(f'  {name}: {err}')

    docx_count = len(glob.glob(os.path.join(docx_dir, '*.docx')))
    md_count = len(glob.glob(os.path.join(md_dir, '*.md')))
    print(f'\nOutput files: {docx_count} .docx, {md_count} .md')


if __name__ == '__main__':
    main()
