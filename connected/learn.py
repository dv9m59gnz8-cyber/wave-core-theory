#!/usr/bin/env python3
"""Calculations for "Everything seems connected, or it was obvious all along".

All input values are ASSUMED. Nothing here is a measurement.
Only the standard library is used.

  python3 learn.py            print all tables and write results.json
"""
import json, math
from statistics import NormalDist
N = NormalDist()

# ---------- 1. More connections are reported: two different reasons ----------
def rates(d, c):
    """Equal-variance signal detection: hit rate and false-alarm rate."""
    return N.cdf(d/2 - c), N.cdf(-d/2 - c)

def report(d, c, related, pairs=100):
    h, f = rates(d, c)
    hits, false = pairs*related*h, pairs*(1-related)*f
    return dict(d=d, c=c, hit_rate=h, false_alarm_rate=f, reported=hits+false, correct=hits,
                wrong=false, share_correct=hits/(hits+false))

def criterion_for(d, related, reported, pairs=100):
    """Criterion at which a person with sensitivity d reports `reported` connections."""
    lo, hi = -6.0, 6.0
    for _ in range(200):
        m = (lo+hi)/2
        if report(d, m, related, pairs)['reported'] > reported: lo = m
        else: hi = m
    return (lo+hi)/2

def criterion_for_fa(d, fa): return -d/2 - N.inv_cdf(fa)

def two_reasons(d0, d1, fa, related):
    before = report(d0, criterion_for_fa(d0, fa), related)
    better = report(d1, criterion_for_fa(d1, fa), related)   # tells related from unrelated better, just as careful as before
    readier = report(d0, criterion_for(d0, related, better['reported']), related)   # only says "connected" more easily
    careful = report(d1, criterion_for(d1, related, before['reported']), related)   # better, and reports as many as before
    return dict(related=related, before=before, better=better, readier=readier, careful=careful)

# ---------- 2. The feeling follows the change, not the level ----------
def level(t, start, end, k): return end - (end-start)*math.exp(-k*t)

def feeling(t, start, end, k, r):
    """What the person now does, minus what the person has become used to.
    used-to level u follows the level s:  du/dt = r (s - u),  u(0) = s(0)."""
    g = end-start
    if abs(r-k) < 1e-9: return g*k*t*math.exp(-k*t)
    return g*k/(r-k)*(math.exp(-k*t)-math.exp(-r*t))

def peak(start, end, k, r):
    g = end-start
    if g == 0 or k == 0: return 0.0, 0.0
    if abs(r-k) < 1e-9: return 1/k, g*math.exp(-1)
    t = math.log(r/k)/(r-k)
    return t, feeling(t, start, end, k, r)

def rate_from_days(days):
    """Weekly rate at which 95 % of the distance is covered in `days`."""
    return math.log(20)/(days/7)

def weeks_above(start, end, k, r, limit, step=0.01, horizon=200):
    return sum(step for i in range(int(horizon/step)) if feeling(i*step, start, end, k, r) >= limit)

# ---------- 3. Small changes, often ----------
def after_uses(n, step=.01): return 1-(1-step)**n      # share of the distance covered after n uses

# ---------- 4. Connected does not mean important ----------
def strength(passed_on, steps): return passed_on**steps        # size of a change of 1 after `steps` steps
def all_conditions(p, steps): return p**steps                  # chance that the condition of every step is present

# ---------- 5. Several people with the same questions ----------
def steps_known(n, p=.3, comparable=1.0, steps=10):
    """Expected number of steps known to a group of n people. Everybody can use the own notes; of the notes
    of the others only the share `comparable` can be joined with them."""
    return steps*(1-(1-p)*(1-p*comparable)**(n-1))
def wrong_steps(n, each=.5): return each*n      # different wrong steps if nobody checks

# ---------- 6. Numbers of participants and of written predictions ----------
def n_for_r(rho, power=.8, alpha=.05):
    z = N.inv_cdf(1-alpha/2)+N.inv_cdf(power)
    return math.ceil((z/math.atanh(rho))**2+3)

def n_for_d(d, power=.8, alpha=.05):
    z = N.inv_cdf(1-alpha/2)+N.inv_cdf(power)
    return math.ceil(2*(z/d)**2)

def tail(n, k, p): return sum(math.comb(n, i)*p**i*(1-p)**(n-i) for i in range(k, n+1))

def needed(n, p, alpha=.05):
    """Smallest number correct out of n that a rule with success rate p reaches with probability <= alpha."""
    return next(k for k in range(n+1) if tail(n, k, p) <= alpha)

def main():
    R = {}
    R['two_reasons'] = [two_reasons(1.0, 2.0, .15, x) for x in (.1, .3, .5)]
    people = {
        'A. Large gap, quick change': (.2, .8, 18), 'B. Large gap, medium change': (.2, .8, 66),
        'C. Large gap, slow change': (.2, .8, 254), 'D. Small gap (already did it)': (.7, .8, 66),
        'E. Reads, does not use it': (.2, .2, 66)}
    R['people'] = {}
    for name, (s, e, days) in people.items():
        k = rate_from_days(days); t, f = peak(s, e, k, .2)
        R['people'][name] = dict(start=s, end=e, days=days, k=k, peak_week=t, peak=f, weeks_above_02=weeks_above(s, e, k, .2, .2),
                                 level_week_52=level(52, s, e, k), feeling_week_52=feeling(52, s, e, k, .2))
    R['robust'] = [dict(r=r, limit=l, over=[n[0] for n, (s, e, d) in people.items() if peak(s, e, rate_from_days(d), r)[1] >= l])
                   for r in (.05, .1, .2, .4, .8) for l in (.1, .2, .3)]
    R['uses'] = {str(n): after_uses(n) for n in (1, 10, 30, 100, 300)}
    R['chain_strength'] = {str(q): {str(k): strength(q, k) for k in (1, 3, 5, 10)} for q in (.5, .9, 1.0, 1.2)}
    R['chain_conditions'] = {str(q): {str(k): all_conditions(q, k) for k in (1, 3, 5, 10)} for q in (.5, .9)}
    N = (1, 2, 3, 5, 10)
    R['group'] = {'same questions': {str(n): steps_known(n) for n in N}, 'half comparable': {str(n): steps_known(n, comparable=.5) for n in N},
                  'all know the same': {str(n): 3.0 for n in N}, 'wrong, unchecked': {str(n): wrong_steps(n) for n in N},
                  'tenth person adds': steps_known(10)-steps_known(9)}
    R['participants'] = {'r': {str(x): n_for_r(x) for x in (.2, .3, .4)}, 'd_per_arm': {str(x): n_for_d(x) for x in (.3, .5, .8)}}
    R['written_predictions'] = [dict(n=n, rule=p, needed=needed(n, p)) for n in (20, 30, 50, 100) for p in (.5, .6, .7)]
    R['ten_percent_gain'] = [dict(n=n, rule=.6, person=.7, chance_to_reach=tail(n, needed(n, .6), .7)) for n in (30, 50, 100, 200)]
    return R

if __name__ == '__main__':
    R = main(); json.dump(R, open('results.json', 'w'), indent=1, ensure_ascii=False)
    for x in R['two_reasons']:
        print('related share', x['related'])
        for k in ('before', 'better', 'readier', 'careful'):
            y = x[k]; print(f"  {k:8} d'={y['d']:.1f} c={y['c']:.2f} reported={y['reported']:.1f} correct={y['correct']:.1f} wrong={y['wrong']:.1f} share correct={y['share_correct']:.0%} hit={y['hit_rate']:.0%} fa={y['false_alarm_rate']:.0%}")
    for n, y in R['people'].items(): print(f"{n:34} k={y['k']:.2f} peak {y['peak']:.2f} at week {y['peak_week']:.1f}; weeks>=.2: {y['weeks_above_02']:.1f}; level w52 {y['level_week_52']:.2f}; feeling w52 {y['feeling_week_52']:.3f}")
    for y in R['robust']: print('r', y['r'], 'limit', y['limit'], 'over:', ''.join(y['over']) or '-')
    print('uses', R['uses']); print('strength', R['chain_strength']); print('conditions', R['chain_conditions'])
    print('group', R['group'])
    print(R['participants']); [print(x) for x in R['written_predictions']+R['ten_percent_gain']]
