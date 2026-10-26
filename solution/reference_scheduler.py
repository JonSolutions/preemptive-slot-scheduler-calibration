#!/usr/bin/env python3
"""Exact horizon scheduler. Oracle-only: never copied into the agent image."""
from __future__ import annotations
import functools
import json
import sys


def optimize(s):
    machines, jobs = s['machines'], s['jobs']
    m, n, horizon = len(machines), len(jobs), s['horizon']
    window, limit = s['window'], s['window_cap']
    classes = [z['class'] for z in machines]
    energy = [z['energy'] for z in machines]
    availability = [z['availability'] for z in machines]
    eligible = [set(z['eligible_classes']) for z in jobs]
    needs = [tuple(z['requires']) for z in jobs]
    initial = tuple(-1 if z['initial_family'] is None else z['initial_family'] for z in machines)
    sentinel = n

    @functools.cache
    def best(t, remaining, families, history):
        if not any(remaining):
            return (0, 0, 0, (sentinel,) * (m * (horizon - t)))
        if t == horizon:
            return None
        ready = [j for j, job in enumerate(jobs)
                 if remaining[j] and job['arrival'] <= t and
                 all(remaining[p] == 0 for p in needs[j])]
        options = [tuple(j for j in ready if classes[mi] in eligible[j])
                   if availability[mi][t] else () for mi in range(m)]
        optimum = None

        def enumerate_actions(mi, selected, used, draw):
            nonlocal optimum
            if mi < m:
                # Idle is always legal; a machine's remembered setup survives idling.
                selected.append(-1)
                enumerate_actions(mi + 1, selected, used, draw)
                selected.pop()
                for j in options[mi]:
                    if j in used or draw + energy[mi] > s['slot_cap'][t] or \
                            draw + energy[mi] + sum(history) > limit:
                        continue
                    selected.append(j)
                    used.add(j)
                    enumerate_actions(mi + 1, selected, used, draw + energy[mi])
                    used.remove(j)
                    selected.pop()
                return
            future_remaining = list(remaining)
            future_family = list(families)
            late, setups = 0, 0
            for mi, j in enumerate(selected):
                if j == -1:
                    continue
                family = jobs[j]['family']
                if future_family[mi] != family:
                    future_family[mi] = family
                    setups += 1
                else:
                    future_remaining[j] -= 1
                    if future_remaining[j] == 0:
                        late += jobs[j]['weight'] * max(0, t + 1 - jobs[j]['due'])
            subsequent = best(t + 1, tuple(future_remaining), tuple(future_family),
                              (history + (draw,))[-(window - 1):] if window > 1 else ())
            if subsequent is None:
                return
            suffix_late, suffix_setups, suffix_energy, suffix_path = subsequent
            path = tuple(sentinel if j == -1 else j for j in selected) + suffix_path
            candidate = (late + suffix_late, setups + suffix_setups, draw + suffix_energy, path)
            if optimum is None or candidate < optimum:
                optimum = candidate
        enumerate_actions(0, [], set(), 0)
        return optimum

    result = best(0, tuple(j['work'] for j in jobs), initial, ())
    if result is None:
        raise ValueError('instance has no feasible complete schedule within horizon')
    path = result[3]
    plan = [[-1 if x == sentinel else x for x in path[t*m:(t+1)*m]]
            for t in range(horizon)]
    return evaluate(s, plan)


def evaluate(s, plan):
    machines, jobs = s['machines'], s['jobs']
    m, n, horizon = len(machines), len(jobs), s['horizon']
    assert len(plan) == horizon
    left = [x['work'] for x in jobs]
    families = [-1 if z['initial_family'] is None else z['initial_family'] for z in machines]
    complete = [-1] * n
    setup_counts = [0] * m
    draws = []
    for t, row in enumerate(plan):
        assert len(row) == m
        used = set()
        ready = {j for j, job in enumerate(jobs) if left[j] > 0 and job['arrival'] <= t
                 and all(left[p] == 0 for p in job['requires'])}
        draw = 0
        for mi, j in enumerate(row):
            if j == -1:
                continue
            assert 0 <= j < n and j in ready and j not in used
            assert machines[mi]['availability'][t] and machines[mi]['class'] in jobs[j]['eligible_classes']
            used.add(j)
            draw += machines[mi]['energy']
        assert draw <= s['slot_cap'][t]
        assert draw + sum(draws[-(s['window'] - 1):]) <= s['window_cap'] if s['window'] > 1 else draw <= s['window_cap']
        for mi, j in enumerate(row):
            if j == -1:
                continue
            if families[mi] != jobs[j]['family']:
                families[mi] = jobs[j]['family']
                setup_counts[mi] += 1
            else:
                left[j] -= 1
                if left[j] == 0:
                    complete[j] = t
        draws.append(draw)
    assert all(v == 0 for v in left)
    return {'scenario_id':s['scenario_id'], 'schedule':plan, 'completions':complete,
            'setups':setup_counts, 'objective':{
                'weighted_tardiness':sum(x['weight']*max(0,c+1-x['due']) for x,c in zip(jobs,complete)),
                'setup_slots':sum(setup_counts), 'energy_units':sum(draws)}}


def main():
    if len(sys.argv) != 3:
        raise SystemExit('usage: reference_scheduler.py INPUT.json OUTPUT.json')
    with open(sys.argv[1], encoding='utf-8') as f:
        obj = optimize(json.load(f))
    with open(sys.argv[2], 'w', encoding='utf-8') as f:
        json.dump(obj, f, separators=(',', ':'))
        f.write('\n')

if __name__ == '__main__':
    main()
