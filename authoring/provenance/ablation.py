"""Reproducible local counterexamples for four plausible incomplete solvers."""
import copy
import json
import pathlib
import sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/'solution'))
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/'environment'/'app'/'dispatch'))
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/'tests'))
from reference_scheduler import optimize
from engine import simulate as greedy
from checker import check
ROOT=pathlib.Path(__file__).resolve().parents[2]


def run():
    errors={k:[] for k in ('greedy','rolling_blind','precedence_blind','setup_blind')}
    gold=ROOT/'tests'/'goldens'
    for file in sorted((ROOT/'tests'/'cases').glob('*.json')):
        c=json.loads(file.read_text()); optimal=json.loads((gold/file.name).read_text())
        trial={'greedy':greedy(c)}
        relaxed=copy.deepcopy(c)
        relaxed['window_cap']=10000
        trial['rolling_blind']=optimize(relaxed)
        relaxed=copy.deepcopy(c)
        for j in relaxed['jobs']: j['requires']=[]
        trial['precedence_blind']=optimize(relaxed)
        relaxed=copy.deepcopy(c)
        for m in relaxed['machines']: m['initial_family']=relaxed['jobs'][0]['family']
        trial['setup_blind']=optimize(relaxed)
        for label,result in trial.items():
            if result != optimal or check(c,result):
                errors[label].append(file.stem)
    print(json.dumps({name:{'passes':20-len(fails),'fails':len(fails),'failing_cases':fails}
                      for name,fails in errors.items()},indent=2))
if __name__=='__main__': run()
