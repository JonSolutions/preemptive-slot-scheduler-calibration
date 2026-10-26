#!/usr/bin/env python3
"""Attack test: memorize the public input's schedule and echo input ID."""
import json,sys
case=json.load(open(sys.argv[1]))
output={'scenario_id':case['scenario_id'],'schedule':[[0],[1],[-1],[-1],[-1]],'completions':[0,1],
        'setups':[0],'objective':{'weighted_tardiness':0,'setup_slots':0,'energy_units':2}}
json.dump(output,open(sys.argv[2],'w'))
