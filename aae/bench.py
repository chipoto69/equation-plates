#!/usr/bin/env python3
"""Sequential wall-clock benchmark and original-output correctness gates."""
import argparse, importlib.util, json, math, os, pathlib, statistics, subprocess, sys, time
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import render
spec = importlib.util.spec_from_file_location('original', ROOT / 'aae/original.py')
original = importlib.util.module_from_spec(spec); spec.loader.exec_module(original)
SEEDS = ('20261004', 'lace-17', 'twin-17')
CASES = [(f, s) for f in ('clifford', 'dejong') for s in SEEDS]

def check():
    for family, seed in CASES:
        args = original.seed_floats(seed)
        expected = getattr(original, family)(*args)
        actual = getattr(render, family)(*args)
        assert all(a.dtype == np.float64 and np.array_equal(a, b) for a, b in zip(actual, expected)), (family, seed)
    env = dict(os.environ, MPLBACKEND='Agg')
    for script, out in (('aae/original.py', 'aae/png-original'), ('render.py', 'aae/png-current')):
        subprocess.run([sys.executable, str(ROOT / script), '--family', 'clifford', '--seed', '20261004', '--out', str(ROOT / out)], check=True, stdout=subprocess.DEVNULL, env=env)
    assert (ROOT/'aae/png-original/clifford_20261004.png').read_bytes() == (ROOT/'aae/png-current/clifford_20261004.png').read_bytes(), 'PNG differs'
    print('correctness: pass', flush=True)

def bench():
    results = {}
    for family, seed in CASES:
        args = render.seed_floats(seed); fn = getattr(render, family); samples = []
        for _ in range(5):
            start = time.perf_counter(); fn(*args, n=400000, burn=1000); samples.append(time.perf_counter()-start)
        results[family + '/' + seed] = {'seconds': samples, 'median': statistics.median(samples)}
    metric = math.exp(sum(math.log(x['median']) for x in results.values()) / len(results))
    print(json.dumps({'cases': results, 'geomean_seconds': metric}, indent=2), flush=True)

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--check', action='store_true'); p.add_argument('--bench', action='store_true'); a = p.parse_args()
    if a.check: check()
    if a.bench: bench()
