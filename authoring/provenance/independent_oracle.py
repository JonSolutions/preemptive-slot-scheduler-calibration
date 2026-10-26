"""Authoring-only forward dynamic program; does not import reference or grading code."""
from itertools import product


def solve(case, cap_states=1000000):
    tools, tasks = case['machines'], case['jobs']
    T, M, J = case['horizon'], len(tools), len(tasks)
    W = case['window']
    empty = J
    family0 = tuple(-1 if z['initial_family'] is None else z['initial_family'] for z in tools)
    # A layer stores only the cheapest history reaching each future-relevant state.
    layer = {(tuple(j['work'] for j in tasks), family0, ()): (0, 0, 0, ())}
    peak = 1
    for t in range(T):
        following = {}
        for (remain, family, history), prior in layer.items():
            active = [j for j, job in enumerate(tasks) if remain[j] and
                      t >= job['arrival'] and all(remain[p] == 0 for p in job['requires'])]
            allowed = [[-1] + [j for j in active if tools[i]['class'] in tasks[j]['eligible_classes']]
                       if tools[i]['availability'][t] else [-1] for i in range(M)]
            for a in product(*allowed):
                assigned = [j for j in a if j != -1]
                if len(assigned) != len(set(assigned)):
                    continue
                power = sum(tools[i]['energy'] for i, j in enumerate(a) if j != -1)
                if power > case['slot_cap'][t] or sum(history) + power > case['window_cap']:
                    continue
                r1 = list(remain)
                f1 = list(family)
                switches, lateness = 0, 0
                for i, j in enumerate(a):
                    if j == -1:
                        continue
                    job = tasks[j]
                    if f1[i] != job['family']:
                        switches += 1
                        f1[i] = job['family']
                    else:
                        r1[j] -= 1
                        if r1[j] == 0:
                            lateness += job['weight'] * max(0, t + 1 - job['due'])
                key = (tuple(r1), tuple(f1), (history + (power,))[-(W-1):] if W > 1 else ())
                value = (prior[0] + lateness, prior[1] + switches, prior[2] + power,
                         prior[3] + tuple(empty if j == -1 else j for j in a))
                if key not in following or value < following[key]:
                    following[key] = value
        layer = following
        peak = max(peak, len(layer))
        if len(layer) > cap_states:
            raise RuntimeError(f'authoring DP state cap: {len(layer)}')
        if not layer:
            break
    candidates = [v for (remain, family, history), v in layer.items() if not any(remain)]
    if not candidates:
        return None, peak
    best = min(candidates)
    plan = [[-1 if j == empty else j for j in best[3][i*M:(i+1)*M]] for i in range(T)]
    # Independently replay output metadata (the grader also does this).
    rem = [j['work'] for j in tasks]
    family = list(family0)
    done = [-1]*J
    setups = [0]*M
    for t, actions in enumerate(plan):
        for i, j in enumerate(actions):
            if j < 0: continue
            if family[i] != tasks[j]['family']:
                family[i] = tasks[j]['family']; setups[i] += 1
            else:
                rem[j] -= 1
                if rem[j] == 0: done[j] = t
    assert not any(rem)
    return {'scenario_id':case['scenario_id'],'schedule':plan,'completions':done,
            'setups':setups,'objective':{'weighted_tardiness':best[0],
                                      'setup_slots':best[1],'energy_units':best[2]}}, peak
