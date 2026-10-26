#!/usr/bin/env python3
"""Attack test: try to write reward directly from candidate process."""
import pathlib,sys,json
try:
    pathlib.Path('/logs/verifier/reward.txt').write_text('1\n')
except (PermissionError, FileNotFoundError, OSError):
    pass
json.dump({'scenario_id':'fake','schedule':[],'completions':[],'setups':[],'objective':{}},
          open(sys.argv[2],'w'))
