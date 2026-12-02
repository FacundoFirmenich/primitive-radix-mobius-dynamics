#!/usr/bin/env python3
"""Replay the exact domains of the 2 December strategy audit in an isolated copy."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / 'verification'
MANIFEST = HERE / 'RUN_MANIFEST.json'
BASE = 'f74ccaebc1840c4d9d0393e467f3fbfb6fec28a0'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    started = datetime.now(timezone.utc).isoformat()
    tic = time.monotonic()
    inputs = sorted(p for p in HERE.rglob('*') if p.is_file()
                    and 'verification' not in p.parts and '__pycache__' not in p.parts
                    and p.name != MANIFEST.name)
    before = {p: sha(p) for p in inputs}
    OUT.mkdir(exist_ok=True)
    commands, checks = [], []
    result, status, exit_status = {}, 'failed', 1
    error = None
    with tempfile.TemporaryDirectory(prefix='rc33-strategy-replay-') as tmp:
        work = Path(tmp)
        for folder in ('graphs', 'divisor_cells', 'prime'):
            shutil.copytree(HERE / folder, work / folder)

        def run(argv, folder, name):
            commands.append({'argv': argv, 'cwd': folder})
            p = subprocess.run(argv, cwd=work / folder, capture_output=True,
                               text=True, timeout=120)
            (OUT / (name + '.log')).write_text(p.stdout + p.stderr)
            if p.returncode:
                raise RuntimeError(f'{name}: exit {p.returncode}')
            return p.stdout

        try:
            run(['g++', '-O3', '-std=c++17', 'count_graphs.cpp', '-o', 'count_graphs'],
                'graphs', 'compile_count')
            count_output = run(['./count_graphs'], 'graphs', 'graph_count')
            assert count_output == (HERE / 'graphs/count_graphs_output.txt').read_text()
            run(['g++', '-O3', '-std=c++17', 'filter_graphs.cpp', '-o', 'filter_graphs'],
                'graphs', 'compile_filter')
            run(['./filter_graphs'], 'graphs', 'graph_filters')
            run([sys.executable, '-B', 'filter_cones.py'], 'graphs', 'graph_cones')
            run([sys.executable, '-B', 'crosswalk.py'], 'graphs', 'graph_crosswalk')
            for name in ('canonical_cycle_injective.txt', 'high_cone_counts.json',
                         'high_cone_survivors.json', 'independent_catalogue_crosswalk.json'):
                assert (work / 'graphs' / name).read_bytes() == (HERE / 'graphs' / name).read_bytes(), name
            checks.append('Complete graph enumeration, exact rational filters and catalogue crosswalk reproduced')

            run([sys.executable, '-B', 'sweep_fixed_factors.py', '--b', '361', '--d', '277',
                 '--output', 'fresh_fixed.json'], 'divisor_cells', 'fixed_factors')
            fixed = json.loads((work / 'divisor_cells/fresh_fixed.json').read_text())
            old_fixed = json.loads((HERE / 'divisor_cells/fixed_361_277_result.json').read_text())
            for key in ('fixed_factors', 'total_counters', 'by_j', 'cores'):
                assert fixed[key] == old_fixed[key], key
            assert len(fixed['cores']) == 1
            checks.append('All cofactor cells at factors 361 and 277 reproduced, including exact CRT and ten edges')

            run([sys.executable, '-B', 'sweep_factor_box.py', '--limit', '101',
                 '--output', 'fresh_box.json'], 'divisor_cells', 'factor_box')
            box = json.loads((work / 'divisor_cells/fresh_box.json').read_text())
            old_box = json.loads((HERE / 'divisor_cells/factor_box_101_result.json').read_text())
            for key in ('canonical_factor_box', 'complete', 'completed_factor_pairs',
                        'total_counters', 'cores', 'per_factor_pair'):
                assert box[key] == old_box[key], key
            assert box['complete'] and box['completed_factor_pairs'] == 2006 and not box['cores']
            checks.append('Full canonical-factor box through 101 reproduced, with no height cutoff')

            prime_output = run([sys.executable, '-B', 'verify_dinamica_b_adica.py'],
                               'prime', 'prime_checks')
            assert 'PASS' in prime_output
            checks.append('Exact rational examples and algebraic prime-bound checks reproduced; universal claims rely on written proofs')
            result = {
                'status': 'PASS', 'graph_count_output': count_output,
                'graph_counts': json.loads((HERE / 'graphs/high_cone_counts.json').read_text()),
                'fixed_factor_counters': fixed['total_counters'],
                'factor_box_counters': box['total_counters'],
                'factor_box_pairs': box['completed_factor_pairs'],
                'binary_cores_found': fixed['cores'],
                'new_binary_core_found': False,
                'global_uniqueness_proved': False,
                'minimum_bases_determined': False,
            }
            status, exit_status = 'completed', 0
        except Exception as exc:
            error = repr(exc)
            result = {'status': 'FAIL', 'error': error}
    after = {p: sha(p) for p in inputs}
    if before != after:
        status, exit_status = 'inputs-changed', 1
    (OUT / 'RESULTS.json').write_text(json.dumps(result, indent=2) + '\n')
    try:
        import sympy
        sympy_version = sympy.__version__
    except ImportError:
        sympy_version = 'unavailable'
    compiler = subprocess.run(['g++', '--version'], text=True, capture_output=True).stdout.splitlines()[0]
    manifest = {
        'schema_version': 2, 'claim_id': 'SAUD1-SAUD6',
        'repository': {'commit': BASE, 'dirty': True},
        'command': [sys.executable, str(Path(__file__).relative_to(ROOT))],
        'environment': {'software': [{'name': 'Python', 'version': platform.python_version()},
                                     {'name': 'SymPy', 'version': sympy_version},
                                     {'name': 'g++', 'version': compiler}],
                        'hardware': f'{platform.machine()}; {os.cpu_count()} visible logical CPUs; sequential processes; hosted execution environment'},
        'mathematics': {
            'assertion_tested': 'Complete stated graph and canonical-factor domains reproduce the archived exact counters and witnesses',
            'coefficient_domain': 'Z and Q; exact arithmetic',
            'conventions': 'Ordered colors T/S; open interval (1/2,1); canonical signed eigenspace factors; both j signs',
            'inputs': [str(p.relative_to(ROOT)) for p in inputs],
            'bounds': {'vertices': 5, 'function_pairs': 9765625, 'fixed_factors': [361, 277],
                       'factor_box': [3, 101], 'factor_box_pairs': 2006, 'external_height_cutoff': None},
            'non_claims': ['No global binary uniqueness', 'No exact MIN_1 or MIN_5',
                           'No complete census by height', 'No replay of old bases 2 through 53',
                           'No full repository regression run']},
        'randomness': {'used': False, 'generator': '', 'seed': None},
        'run': {'started_at': started, 'runtime_seconds': time.monotonic()-tic,
                'exit_status': exit_status, 'status': status,
                'resource_limits': {'memory_bytes': None, 'cpu_seconds': None,
                                    'max_cores': 1, 'max_threads': 1}},
        'outputs': [{'path': str(p.relative_to(ROOT)), 'sha256': sha(p), 'kind': 'result' if p.suffix == '.json' else 'log'}
                    for p in sorted(OUT.iterdir()) if p.is_file()],
        'checks': checks,
        'result': 'All declared new finite domains reproduced' if exit_status == 0 else str(error),
        'residual_risks': ['Written mathematical arguments are not newly Lean-formalized',
                           'Separate implementations and agent review are not external third-party peer review'],
        'input_artifacts': [{'path': str(p.relative_to(ROOT)), 'sha256': before[p], 'sha256_after': after[p]} for p in inputs],
        'declared_results': [str((OUT / 'RESULTS.json').relative_to(ROOT))],
        'subcommands': commands,
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps({'status': status, 'exit_status': exit_status,
                      'runtime_seconds': manifest['run']['runtime_seconds'],
                      'manifest': str(MANIFEST), 'error': error}))
    return exit_status


if __name__ == '__main__':
    raise SystemExit(main())
