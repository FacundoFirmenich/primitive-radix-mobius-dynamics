#!/usr/bin/env python3
"""Check frozen inputs and replay precisely the new structural audit domains.

No historical base prefix, previous large factor census, or Lean build is run.
All route scripts that generate files run in a temporary copy.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent
BASE_COMMIT = '4a69467b59f0ced21097d84400a8b12b9feeaca2'
GENERATED = {'VERIFICATION.json', 'RUN_MANIFEST.json', 'VERIFY_LOG.txt'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def stripped_times(obj):
    if isinstance(obj, dict):
        return {k: stripped_times(v) for k, v in obj.items()
                if k not in {'seconds', 'runtime_seconds'}}
    if isinstance(obj, list):
        return [stripped_times(v) for v in obj]
    return obj


def integrity():
    inventory = read(ROOT / 'INPUT_MANIFEST.json')
    entries = inventory['files']
    names = {x['path'] for x in entries}
    assert len(names) == len(entries), 'Duplicate inventory paths'
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
              if p.is_file()} - GENERATED
    assert actual == names | {'INPUT_MANIFEST.json'}, (actual ^ names)
    for item in entries:
        path = (ROOT / item['path']).resolve()
        assert path.is_relative_to(ROOT)
        assert path.stat().st_size == item['bytes'], item['path']
        assert sha(path) == item['sha256'], item['path']
    return {name: sha(ROOT / name) for name in sorted(names | {'INPUT_MANIFEST.json'})}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--manifest', type=Path)
    parser.add_argument('--log', type=Path)
    args = parser.parse_args()
    if args.manifest and not args.output:
        parser.error('--manifest requires --output')
    before = integrity()
    for target in (args.output, args.manifest, args.log):
        if target and target.resolve().is_relative_to(ROOT):
            name = target.resolve().relative_to(ROOT).as_posix()
            assert name in GENERATED, 'Output would alter a frozen input'
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    tick = time.monotonic()
    commands, logs = [], []

    def run(argv, cwd):
        sub_tick = time.monotonic()
        result = subprocess.run(list(map(str, argv)), cwd=cwd,
                                capture_output=True, text=True)
        commands.append({'argv': list(map(str, argv)), 'cwd': str(cwd),
                         'exit_status': result.returncode,
                         'runtime_seconds': time.monotonic() - sub_tick})
        logs.append('$ ' + ' '.join(map(str, argv)) + '\n' + result.stdout + result.stderr)
        if result.returncode:
            raise RuntimeError(logs[-1])

    with tempfile.TemporaryDirectory(prefix='rc33-structural-global-') as name:
        tmp = Path(name)
        run([sys.executable, '-B', ROOT / 'density/verify_export.py',
             '--output', tmp / 'density_result.json'], tmp)
        density = read(tmp / 'density_result.json')
        assert density['status'] == 'PASS'
        assert density['local_residue_cases'] == 22
        assert density['local_residues_examined'] == 13907158
        assert density['small_four_gate_tuples_verified'] == 287

        geometry_dir = tmp / 'geometry'
        shutil.copytree(ROOT / 'geometry', geometry_dir)
        run([sys.executable, '-B', geometry_dir / 'run_geometry_checks.py'], geometry_dir)
        geometry_outputs = [
            'control_337_63_summary.json', 'box_21_summary.json', 'box_151_summary.json',
            'independent_verification.json', 'final_verification.json', 'structural_checks.json']
        for item in geometry_outputs:
            assert stripped_times(read(geometry_dir / item)) == stripped_times(read(ROOT / 'geometry' / item)), item
        for item in ('control_337_63.jsonl', 'box_21.jsonl', 'box_151.jsonl'):
            assert (geometry_dir / item).read_bytes() == (ROOT / 'geometry' / item).read_bytes(), item
        geometry = read(geometry_dir / 'box_151_summary.json')
        oracle = read(geometry_dir / 'independent_verification.json')
        assert oracle['independent_comparison'] == 'PASS'
        assert geometry['completed'] and geometry['pairs'] == 4550
        assert geometry['cofactor_cells'] == 21737580
        assert geometry['primitive_four_gates'] == 0

        run([sys.executable, '-B', ROOT / 'dynamics/verify_prime_power.py',
             '--output', tmp / 'dynamics_result.json'], tmp)
        dynamics = read(tmp / 'dynamics_result.json')
        assert dynamics == read(ROOT / 'dynamics/VERIFICATION.json')
        assert dynamics['status'] == 'PASS'

        run([sys.executable, '-B', ROOT / 'verify_mutation.py',
             '--output', tmp / 'mutation_result.json'], tmp)
        mutation = read(tmp / 'mutation_result.json')
        assert mutation == read(ROOT / 'MUTATION_VERIFICATION.json')
        assert mutation['status'] == 'PASS'
    after = integrity()
    assert before == after
    elapsed = time.monotonic() - tick
    report = {
        'schema': 'RC33_STRUCTURAL_GLOBAL_REPLAY_V1', 'status': 'PASS',
        'started_at': started, 'runtime_seconds': elapsed,
        'input_files_verified_before_and_after': len(before),
        'geometry': {
            'full_factor_box': [151, 151],
            'factor_pairs': geometry['pairs'], 'cofactor_cells': geometry['cofactor_cells'],
            'A_divisors': geometry['A_divisors'], 'C_positions': geometry['C_positions'],
            'candidates': geometry['primitive_four_gates'],
            'independent_box_21_oracle': 'PASS', 'authentic_fixed_fiber': [337, 63],
            'authentic_fiber_cores': 1, 'symbolic_and_factor3_controls': 'PASS'},
        'density': {key: density[key] for key in (
            'local_residue_cases', 'local_residues_examined',
            'small_four_gate_tuples_verified', 'known_core_reciprocity_verified',
            'finite_prime_ray_controls', 'exact_volume_primitive_verified')},
        'dynamics': dynamics,
        'mutation': mutation,
        'source_files_modified': False,
        'historical_base_prefix_reexecuted': False,
        'previous_large_atlases_reexecuted': False,
        'new_lean_proof_claimed': False,
        'non_claims': [
            'No global uniqueness or full census up to a common height.',
            'No exact MIN1 or MIN5, and no new minimum-base bound from these executions.',
            'MIN1>=283 is an imported certificate, not a local replay.',
            'Finite arithmetic controls support separately written universal proofs.']}
    text = json.dumps(report, indent=2, ensure_ascii=False) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    if args.log:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        args.log.write_text('\n'.join(logs))
    if args.manifest:
        import mpmath
        import sympy
        compiler = subprocess.run(['g++', '--version'], capture_output=True, text=True,
                                  check=True).stdout.splitlines()[0]
        def relative(path):
            return path.resolve().relative_to(ROOT).as_posix()
        result_path = relative(args.output)
        outputs = [{'path': result_path, 'sha256': sha(args.output), 'kind': 'result'}]
        if args.log:
            outputs.append({'path': relative(args.log), 'sha256': sha(args.log), 'kind': 'log'})
        manifest = {
            'schema_version': 2, 'claim_id': 'RC33-STRUCTURAL-GLOBAL-20261202',
            'repository': {'commit': BASE_COMMIT, 'dirty': True},
            'command': [sys.executable, '-B', str(Path(__file__).resolve()), *sys.argv[1:]],
            'environment': {'software': [
                {'name': 'Python', 'version': sys.version},
                {'name': 'C++ compiler', 'version': compiler},
                {'name': 'SymPy', 'version': sympy.__version__},
                {'name': 'mpmath', 'version': mpmath.__version__}],
                'hardware': platform.platform()},
            'mathematics': {
                'assertion_tested': 'Frozen source integrity and complete replay of the declared new D,Q factor domains, local residue domains, inverse-branch domains, and finite mutation elimination.',
                'coefficient_domain': 'Z and Q exact; high-precision real quadrature only for separately labeled volume/model controls.',
                'conventions': 'Open interval (1/2,1); original primitive chamber contracts; fixed-factor domains have no extra height cutoff.',
                'inputs': list(before),
                'bounds': {'new_DQ_factor_box': 151, 'independent_oracle_factor_box': 21,
                           'authentic_DQ_fiber': [337, 63], 'local_residue_cases': 22,
                           'local_residues': 13907158, 'prime_power_bases': [4, 8, 9, 25],
                           'inverse_branch_target_numerator_max': 40,
                           'mutation_D_divides': 255, 'global_height_census': False},
                'non_claims': report['non_claims']},
            'randomness': {'used': False, 'generator': '', 'seed': None},
            'run': {'started_at': started, 'runtime_seconds': elapsed, 'exit_status': 0,
                    'status': 'completed', 'resource_limits': {'memory_bytes': None,
                    'cpu_seconds': None, 'max_cores': 1, 'max_threads': 1}},
            'outputs': outputs,
            'checks': ['All frozen hashes equal before and after the replay.',
                       'All new atlas counts equal their recorded exact counts.',
                       'The small atlas equals an independent all-divisor-pairs oracle.',
                       'All direct local residue and inverse-branch domains replay.',
                       'The mutation exceptional domain is completely empty.'],
            'result': 'PASS for the stated computations and source integrity; no global closure inferred.',
            'residual_risks': ['Written universal proofs are not a new Lean formalization.',
                               'The full factor box151 uses one enumerator plus a separate small-box oracle.',
                               'Imported minimum-base certificates were not rerun.'],
            'input_artifacts': [{'path': name, 'sha256': digest, 'sha256_after': after[name]}
                                for name, digest in before.items()],
            'declared_results': [result_path], 'subcommands': commands}
        args.manifest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    if args.output:
        print(json.dumps({'status': 'PASS', 'seconds': elapsed,
                          'input_files': len(before), 'output': str(args.output.resolve())}))
    else:
        print(text, end='')


if __name__ == '__main__':
    main()
