#!/usr/bin/env python3
"""Dispatch engine: greedy recovery currently misses global schedule tradeoffs."""
import json
import sys


def simulate(s):
    machines, jobs = s['machines'], s['jobs']
    count = len(machines)
    left = [j['work'] for j in jobs]
    families = [(-1 if m['initial_family'] is None else m['initial_family']) for m in machines]
    completions = [-1]*len(jobs)
    setups = [0]*count
    draws = []
    schedule = []
    for t in range(s['horizon']):
        row = [-1]*count
        ready = [j for j, job in enumerate(jobs) if left[j] and job['arrival'] <= t
                 and all(left[p] == 0 for p in job['requires'])]
        ready.sort(key=lambda j: (jobs[j]['due'], -jobs[j]['weight'], left[j], j))
        power = 0
        used = set()
        for j in ready:
            available = [i for i, m in enumerate(machines) if row[i] == -1 and
                         m['availability'][t] and m['class'] in jobs[j]['eligible_classes'] and
                         power + m['energy'] <= s['slot_cap'][t] and
                         power + m['energy'] + sum(draws[-(s['window']-1):] if s['window']>1 else []) <= s['window_cap']]
            if not available: continue
            i = min(available, key=lambda k: (families[k] != jobs[j]['family'], machines[k]['energy'], k))
            row[i] = j
            power += machines[i]['energy']
            used.add(j)
        # All decisions for the slot use the state at its beginning.
        for i, j in enumerate(row):
            if j == -1: continue
            if families[i] != jobs[j]['family']:
                families[i] = jobs[j]['family']
                setups[i] += 1
            else:
                left[j] -= 1
                if left[j] == 0: completions[j] = t
        draws.append(power)
        schedule.append(row)
    weighted = sum(job['weight']*max(0, (completions[j]+1 if completions[j]>=0 else s['horizon']+1)-job['due'])
                   for j, job in enumerate(jobs))
    return {'scenario_id':s['scenario_id'],'schedule':schedule,'completions':completions,
            'setups':setups,'objective':{'weighted_tardiness':weighted,
                                        'setup_slots':sum(setups),'energy_units':sum(draws)}}


def main():
    if len(sys.argv)!=3: raise SystemExit('usage: engine.py INPUT.json OUTPUT.json')
    with open(sys.argv[1], encoding='utf-8') as f: data=json.load(f)
    with open(sys.argv[2], 'w', encoding='utf-8') as f:
        json.dump(simulate(data),f,separators=(',',':'))
        f.write('\n')

if __name__=='__main__': main()
