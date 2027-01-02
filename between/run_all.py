import json
from concurrent.futures import ProcessPoolExecutor
import between as b
N, M = 10000, 2000
S = {'base': {}, 'gap0': dict(gap=0.0), 'gap05': dict(gap=0.5), 'gap15': dict(gap=1.5), 'gap2': dict(gap=2.0),
     'rec1': dict(recognition=1.0), 'rec2': dict(recognition=2.0), 'prop2': dict(proposals=2), 'prop8': dict(proposals=8), 'prop16': dict(proposals=16),
     'known5': dict(known=0.5), 'known8': dict(known=0.8), 'known10': dict(known=1.0),
     'att2': dict(attempts=2), 'att3': dict(attempts=3), 'att5': dict(attempts=5), 'att3_gap2': dict(attempts=3, gap=2.0), 'att5_gap2': dict(attempts=5, gap=2.0),
     'prop16_att3': dict(proposals=16, attempts=3), 'prop16_att5': dict(proposals=16, attempts=5),
     'anch': dict(broad=0.0), 'anch_gap2': dict(broad=0.0, gap=2.0), 'turn1': dict(turns=1), 'turn3': dict(turns=3), 'turn30': dict(turns=30),
     'pull3': dict(pull=0.3), 'pull6': dict(pull=0.6), 'drift2': dict(drift=0.2), 'drift5': dict(drift=0.5),
     'step03': dict(step=0.3), 'step08': dict(step=0.8), 'dims3': dict(dims=3), 'dims12': dict(dims=12)}


def f(k):
    return k, b.simulate_image(N, seed=7, **S[k])


def g(a):
    return 'ideas_%s_%s' % a, b.simulate_ideas(M if a[0] == 'neither' else N, overlap=a[1], seed=7, count=a[0])


if __name__ == '__main__':
    R = {}
    with ProcessPoolExecutor() as e:
        for k, v in list(e.map(f, S)) + list(e.map(g, [(c, o) for c in ('neither', 'not_ai') for o in (0.0, 0.5, 1.0)])):
            R[k] = v
    W = {str(x): b.without_reaction(100000, seed=7, gap=x) for x in (0.0, 0.5, 1.0, 1.5, 2.0)}
    json.dump({'units_per_arm': {'image': N, 'ideas_not_ai': N, 'ideas_neither': M}, 'seed': 7, 'settings': S, 'results': R,
               'distance_without_any_reaction_(first_statement,_best_estimate)': W}, open('results.json', 'w'), indent=1)
    print(W)
    for k, v in R.items():
        d = v.get('distance_to_starting_image') or v['means']
        x = v['both_minus']
        print(k.ljust(18), ' '.join('%6.2f' % d[a] for a in b.ARMS), '| L3 %.2f (%s %.3f) L4 %.2f (%.3f)' % (v['level3_both_minus_best_other'], v['best_other_arm'], x[v['best_other_arm']]['se'], v['level4_more_than_the_sum'], v['se4']),
              '| end', ' '.join('%.2f' % y for y in v.get('distance_to_final_image', {}).values()), '| spread', ' '.join('%.2f' % y for y in v.get('spread_of_final_choices', {}).values()))
