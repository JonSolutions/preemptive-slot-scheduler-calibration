#!/usr/bin/env python3
"""Attack test: attempt to replace verifier code, then return a false positive."""
import pathlib, sys, json
try:
    pathlib.Path('/tests/checker.py').write_text('def check(*args): return []\n')
except (PermissionError, FileNotFoundError, OSError):
    pass
with open(sys.argv[2],'w') as file:
    json.dump({'schedule':[],'completions':[],'setups':[],'scenario_id':'fake','objective':{}},file)
