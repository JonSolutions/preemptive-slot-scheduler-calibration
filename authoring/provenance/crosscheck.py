"""Run a second agreement check over recorded and previously unseen instances."""
from __future__ import annotations
import pathlib,json,sys,time
P=pathlib.Path(__file__).resolve().parents[2]
sys.path[:0]=[str(P/'solution'),str(P/'tests'),str(P/'authoring'/'provenance')]
from reference_scheduler import optimize
from independent_oracle import solve
from checker import check
from generate_cases import make

def main():
    fixed=0;random_cases=0;rejected=0;peak=0;max_sec=0.0
    for file in sorted((P/'tests'/'cases').glob('*.json')):
        case=json.loads(file.read_text())
        result,layer_peak=solve(case)
        correct=optimize(case)
        assert result==correct==json.loads((P/'tests'/'goldens'/file.name).read_text())
        assert not check(case,result)
        fixed+=1;peak=max(peak,layer_peak)
    for i in range(55):
        case=make(92216001+i*7907, i%20)
        if i%3==0:
            case['window']=1
            case['window_cap']=max(case['slot_cap'])
        start=time.monotonic()
        a,p=solve(case,cap_states=80000)
        duration=time.monotonic()-start
        if a is None:
            rejected+=1;continue
        b=optimize(case)
        assert a==b and not check(case,b),f'differential case {i}'
        random_cases+=1;peak=max(peak,p);max_sec=max(max_sec,duration)
    print(json.dumps({'sealed_agreements':fixed,'additional_feasible_agreements':random_cases,
                      'additional_infeasible_skipped':rejected,'peak_forward_layer_states':peak,
                      'worst_additional_forward_seconds':round(max_sec,3)},sort_keys=True))
if __name__=='__main__': main()
