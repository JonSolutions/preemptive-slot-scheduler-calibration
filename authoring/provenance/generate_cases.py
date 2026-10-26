"""Reproducible disclosed synthetic instance generator; goldens via independent DP."""
from __future__ import annotations
import json
import pathlib
import random
import sys
import time
from independent_oracle import solve

ROOT=pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'solution'))
from reference_scheduler import optimize
sys.path.insert(0,str(ROOT/'environment'/'app'/'dispatch'))
from engine import simulate as greedy


def make(seed, case_number):
    rnd=random.Random(seed)
    m=2 if case_number<14 else 3
    n=3 if case_number<8 else 4 if case_number<17 else 5
    H=7 if n==3 else 8 if n==4 else 9
    W=rnd.choice((2,3))
    classes=[0,1] if m==2 else [0,1,1]
    machines=[]
    for i in range(m):
        av=[1]*H
        if rnd.random()<.65:
            for t in rnd.sample(range(1,H-1),k=1): av[t]=0
        machines.append({'id':f'm{i}', 'class':classes[i], 'energy':rnd.choice((1,2)),
                         'initial_family':rnd.choice((None,0,1)), 'availability':av})
    jobs=[]
    for j in range(n):
        family=rnd.randrange(3)
        arrival=rnd.randrange(0,3) if j else 0
        work=rnd.choice((1,2))
        req=[rnd.randrange(j)] if j>1 and rnd.random()<.30 else []
        if req: arrival=max(arrival,jobs[req[0]]['arrival'])
        elig=rnd.choice(([0],[1],[0,1]))
        jobs.append({'id':f'j{j}','arrival':arrival,'work':work,
                     'due':rnd.randrange(2,H+1),'weight':rnd.choice((1,2,3,5,8)),
                     'family':family,'eligible_classes':elig,'requires':req})
    maxdraw=sum(q['energy'] for q in machines)
    site=max(2,maxdraw-1) if m>=3 else maxdraw
    slot=[max(1,site-(1 if m>2 and rnd.random()<.20 else 0)) for _ in range(H)]
    return {'scenario_id':f'case_{case_number:02d}','horizon':H,'window':W,
            'window_cap':max(maxdraw,W*site-rnd.choice((1,2))),
            'slot_cap':slot,'machines':machines,'jobs':jobs}


def main():
    (ROOT/'tests'/'cases').mkdir(exist_ok=True)
    (ROOT/'tests'/'goldens').mkdir(exist_ok=True)
    for p in list((ROOT/'tests'/'cases').glob('*.json'))+list((ROOT/'tests'/'goldens').glob('*.json')):
        p.unlink()
    stats=[]
    for k in range(20):
        accepted=None
        for trial in range(100):
            seed=602012+1009*k+trial*104729
            case=make(seed,k)
            start=time.monotonic()
            result, peak=solve(case,cap_states=75000)
            elapsed=time.monotonic()-start
            if result is None or peak>25000 or elapsed>12:
                continue
            start=time.monotonic()
            ref=optimize(case)
            if result!=ref:
                raise ValueError(f'INDEPENDENT ORACLES DISAGREE ON {k}, seed {seed}')
            ref_secs=time.monotonic()-start
            if ref_secs>8:
                continue
            g=greedy(case)
            # Include both illustrative easy cases and cases defeating a greedy policy.
            if k>1 and g==result:
                continue
            accepted=(seed,case,result,peak,elapsed,ref_secs,g==result)
            break
        if accepted is None:
            raise RuntimeError(f'no usable deterministic instance for k={k}')
        seed,case,result,peak,elapsed,ref_secs,greedy_pass=accepted
        file=f'case_{k:02d}.json'
        (ROOT/'tests'/'cases'/file).write_text(json.dumps(case,separators=(',',':'))+'\n')
        (ROOT/'tests'/'goldens'/file).write_text(json.dumps(result,separators=(',',':'))+'\n')
        stats.append({'case':file,'seed':seed,'forward_peak':peak,'forward_s':round(elapsed,3),
                      'reference_s':round(ref_secs,3),'greedy_matches':greedy_pass,
                      'late':result['objective']['weighted_tardiness']})
        print(stats[-1],flush=True)
    (ROOT/'authoring'/'provenance'/'case_manifest.json').write_text(json.dumps(stats,indent=2)+'\n')

if __name__=='__main__':main()
