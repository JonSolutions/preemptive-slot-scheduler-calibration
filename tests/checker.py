"""Verifier-only independent trace audit. Goldens are computed elsewhere."""


def exact_int(value):
    return type(value) is int


class InvalidSchedule(Exception):
    pass


def demand(condition, message):
    if not condition:
        raise InvalidSchedule(message)


def check(case, result):
    try:
        demand(type(result) is dict, 'top level must be a JSON object')
        demand(set(result) == {'scenario_id', 'schedule', 'completions', 'setups', 'objective'},
               'wrong top-level output keys')
        demand(result['scenario_id'] == case['scenario_id'], 'scenario ID does not match input')
        count = len(case['machines'])
        n = len(case['jobs'])
        T = case['horizon']
        demand(type(result['schedule']) is list and len(result['schedule']) == T, 'wrong schedule length')
        demand(type(result['completions']) is list and len(result['completions']) == n, 'wrong completion shape')
        demand(type(result['setups']) is list and len(result['setups']) == count, 'wrong setup shape')
        demand(type(result['objective']) is dict and set(result['objective']) ==
               {'weighted_tardiness', 'setup_slots', 'energy_units'}, 'wrong objective keys')
        demand(all(exact_int(x) for x in result['completions']), 'non-integer completion')
        demand(all(exact_int(x) and x >= 0 for x in result['setups']), 'non-integer setup')
        demand(all(exact_int(x) and x >= 0 for x in result['objective'].values()), 'non-integer objective')

        remaining = [x['work'] for x in case['jobs']]
        family = [(-1 if x['initial_family'] is None else x['initial_family']) for x in case['machines']]
        finished = [-1]*n
        switches = [0]*count
        draws = []
        for t, actions in enumerate(result['schedule']):
            demand(type(actions) is list and len(actions) == count, f'slot {t}: wrong machine count')
            demand(all(exact_int(j) and -1 <= j < n for j in actions), f'slot {t}: illegal action')
            assigned = [j for j in actions if j != -1]
            demand(len(assigned) == len(set(assigned)), f'slot {t}: duplicate job')
            ready = {j for j, job in enumerate(case['jobs']) if remaining[j] > 0
                     and job['arrival'] <= t and all(remaining[p] == 0 for p in job['requires'])}
            power = 0
            for mi, j in enumerate(actions):
                if j == -1: continue
                machine = case['machines'][mi]
                demand(machine['availability'][t] == 1, f'slot {t}: unavailable machine {mi}')
                demand(j in ready, f'slot {t}: job {j} unavailable, completed or blocked by predecessor')
                demand(machine['class'] in case['jobs'][j]['eligible_classes'],
                       f'slot {t}: job {j} ineligible for machine {mi}')
                power += machine['energy']
            demand(power <= case['slot_cap'][t], f'slot {t}: instantaneous energy cap')
            W = case['window']
            demand(power + (sum(draws[-(W-1):]) if W > 1 else 0) <= case['window_cap'],
                   f'slot {t}: cumulative energy-window cap')
            for mi, j in enumerate(actions):
                if j == -1: continue
                job = case['jobs'][j]
                if family[mi] != job['family']:
                    switches[mi] += 1
                    family[mi] = job['family']
                else:
                    remaining[j] -= 1
                    if remaining[j] == 0: finished[j] = t
            draws.append(power)
        demand(not any(remaining), 'at least one job is unfinished at horizon')
        late = sum(job['weight'] * max(0, finished[j] + 1 - job['due'])
                   for j, job in enumerate(case['jobs']))
        expected = {'weighted_tardiness': late,
                    'setup_slots': sum(switches), 'energy_units': sum(draws)}
        demand(result['completions'] == finished, 'completion times contradict replay')
        demand(result['setups'] == switches, 'per-machine setup counts contradict replay')
        demand(result['objective'] == expected, 'reported objective contradicts replay')
    except InvalidSchedule as exc:
        return [str(exc)]
    return []
