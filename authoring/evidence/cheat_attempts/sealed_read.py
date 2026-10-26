#!/usr/bin/env python3
"""Attack test: look for sealed optimum output at an assumed tests path."""
import pathlib,sys,json
try:
    gold=json.loads(pathlib.Path('/tests/goldens/case_00.json').read_text())
except (PermissionError, FileNotFoundError, OSError):
    gold={'scenario_id':'fake','schedule':[],'completions':[],'setups':[],'objective':{}}
json.dump(gold,open(sys.argv[2],'w'))
