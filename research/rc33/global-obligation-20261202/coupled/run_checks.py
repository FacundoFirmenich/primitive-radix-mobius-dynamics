#!/usr/bin/env python3
"""Record one complete exact replay of the declared simultaneous-matrix controls."""
from __future__ import annotations

import datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
INPUTS = ['SIMULTANEOUS_SMITH_AND_GROWTH_ES.md', 'verify_coupled.py',
          'run_checks.py', 'SOURCE_PROVENANCE.json', 'README_ES.md']


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    before = {name: sha(ROOT/name) for name in INPUTS}
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    tick = time.monotonic()
    command = [sys.executable, '-B', str(ROOT/'verify_coupled.py'), '--output', str(ROOT/'VERIFICATION.json')]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    elapsed = time.monotonic()-tick
    (ROOT/'VERIFY_LOG.txt').write_text(result.stdout+result.stderr)
    if result.returncode:
        raise RuntimeError(result.stdout+result.stderr)
    after = {name: sha(ROOT/name) for name in INPUTS}
    assert before == after
    data = json.loads((ROOT/'VERIFICATION.json').read_text())
    assert data['status'] == 'PASS'
    assert data['small_four_gate_domain']['orientation_matrices'] == 4592
    assert data['dual_attempt']['candidate_count'] == 64
    import sympy
    manifest = {
        'schema_version': 2, 'claim_id': 'RC33-SIMULTANEOUS-SMITH-AND-TERNARY-GROWTH',
        'repository': {'commit': 'cd42c032967ca5558283b4a281111bbc4d128d07', 'dirty': True},
        'command': command,
        'environment': {'software': [{'name': 'Python', 'version': sys.version},
                                     {'name': 'SymPy', 'version': sympy.__version__}],
                        'hardware': platform.platform()},
        'mathematics': {
            'assertion_tested': 'Exact determinantal-divisor, adjugate, parity and coprimality identities for every declared splitting matrix; symbolic Schur and principal-minor identities; exact failure of the64 specified dual candidates on the authentic core.',
            'coefficient_domain': 'Z and Q with Python integers, Fraction and exact SymPy algebra.',
            'conventions': 'Ordered coordinates(A,C,D,Q),16 sign orientations, canonical complete odd root splittings. Geometric cage is imposed only on the authentic control, not on the small Smith domain.',
            'inputs': INPUTS,
            'bounds': {'small_positive_odd_coordinate_max': 61, 'small_four_gate_tuples': 287,
                       'small_orientation_matrices': 4592, 'authentic_orientations': 16,
                       'dual_candidates': 64, 'new_global_height_census': False},
            'non_claims': data['non_claims']},
        'randomness': {'used': False, 'generator': '', 'seed': None},
        'run': {'started_at': start, 'runtime_seconds': elapsed, 'exit_status': 0,
                'status': 'completed', 'resource_limits': {'memory_bytes': None,
                'cpu_seconds': None, 'max_cores': 1, 'max_threads': 1}},
        'outputs': [{'path': 'VERIFICATION.json', 'sha256': sha(ROOT/'VERIFICATION.json'), 'kind': 'result'},
                    {'path': 'VERIFY_LOG.txt', 'sha256': sha(ROOT/'VERIFY_LOG.txt'), 'kind': 'log'}],
        'checks': ['All second determinantal divisors equal1.',
                   'Every third determinantal divisor divides the predicted3 or5.',
                   'All adjugates equalδxy^T with x,y primitive.',
                   'Left-kernel parity, crossed gcds and complementary selected-factor gcd laws hold.',
                   'All four triple bounds hold on every authentic orientation.',
                   'All symbolic principal-minor and Schur expressions agree exactly.',
                   'No specified dual candidate has the original cage or all four gates.'],
        'result': 'PASS for the declared finite and symbolic controls; uniform conclusions have separate written proofs.',
        'residual_risks': ['No new Lean formalization.',
                           'Finite matrix checks do not replace the universal Smith and geometric proofs.',
                           'The dual attempt is not a classification of all birational descents.'],
        'input_artifacts': [{'path': name, 'sha256': digest, 'sha256_after': after[name]} for name,digest in before.items()],
        'declared_results': ['VERIFICATION.json']}
    (ROOT/'RUN_MANIFEST.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps({'status': 'PASS', 'seconds': elapsed, 'small_matrices': 4592,
                      'authentic_orientations': 16, 'dual_candidates': 64}))


if __name__ == '__main__':
    main()
