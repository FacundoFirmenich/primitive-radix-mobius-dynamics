#!/usr/bin/env python3
"""Verify frozen proof inputs and replay only the declared exact controls.

No historical base prefix, factor atlas or global height census is run.
The universal statements have written proofs and scoped cross-reviews.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent
BASE_COMMIT = 'cd42c032967ca5558283b4a281111bbc4d128d07'
GENERATED = {'VERIFICATION.json', 'RUN_MANIFEST.json', 'VERIFY_LOG.txt'}
ROUTES = [
    ('curves', 'polynomial', 'verify_curve_controls.py', 'VERIFICATION.json'),
    ('resultants', 'quadratic', 'verify_resultants.py', 'RESULTANT_VERIFICATION.json'),
    ('critical_ideals', 'quadratic/conic_powers', 'verify_conic_ideals.py', 'CONIC_IDEAL_VERIFICATION.json'),
    ('simultaneous_matrix', 'coupled', 'verify_coupled.py', 'VERIFICATION.json'),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def integrity():
    inventory = read(ROOT / 'INPUT_MANIFEST.json')['files']
    names = {item['path'] for item in inventory}
    assert len(names) == len(inventory), 'Duplicate frozen path'
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()} - GENERATED
    assert actual == names | {'INPUT_MANIFEST.json'}, sorted(actual ^ (names | {'INPUT_MANIFEST.json'}))
    for item in inventory:
        path = (ROOT / item['path']).resolve()
        assert path.is_relative_to(ROOT)
        assert path.stat().st_size == item['bytes'], item['path']
        assert sha(path) == item['sha256'], item['path']
    return {name: sha(ROOT / name) for name in sorted(names | {'INPUT_MANIFEST.json'})}


def route_manifest(directory):
    manifest = read(directory / 'RUN_MANIFEST.json')
    assert manifest['schema_version'] == 2
    assert manifest['run']['exit_status'] == 0
    assert manifest['run']['status'] == 'completed'
    assert not manifest['randomness']['used']
    for item in manifest['input_artifacts']:
        assert item['sha256'] == item['sha256_after'] == sha(directory / item['path'])
    for item in manifest['outputs']:
        assert item['sha256'] == sha(directory / item['path'])
    return {'claim_id': manifest['claim_id'], 'frozen_manifest_sha256': sha(directory / 'RUN_MANIFEST.json')}


def check_ledger():
    with (ROOT / 'CLAIMS.csv').open() as f:
        subset = list(csv.DictReader(f))
    assert {row['claim_id'] for row in subset} == {f'OBL{i}' for i in range(1, 8)}
    repo = ROOT.parents[2]
    path = repo / 'data/claims.csv'
    if not path.exists():
        return {'scope': 'standalone package', 'new_records': len(subset)}
    with path.open() as f:
        records = list(csv.DictReader(f))
    by_id = {row['claim_id']: row for row in records}
    assert len(by_id) == len(records)
    for row in subset:
        assert by_id[row['claim_id']] == row
        assert (repo / row['primary_evidence']).is_file()
    with (repo / 'data/dependencies.csv').open() as f:
        dependencies = list(csv.DictReader(f))
    for row in dependencies:
        assert row['source'] in by_id and row['target'] in by_id
    with (ROOT / 'DEPENDENCIES.csv').open() as f:
        new_dependencies = list(csv.DictReader(f))
    for row in new_dependencies:
        assert row in dependencies
    return {'scope': 'repository ledgers', 'total_records': len(records),
            'total_dependencies': len(dependencies), 'new_records': len(subset),
            'new_dependencies': len(new_dependencies)}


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
            assert target.resolve().relative_to(ROOT).as_posix() in GENERATED, 'Frozen output path'
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    tick = time.monotonic()
    commands, logs, route_results = [], [], {}
    with tempfile.TemporaryDirectory(prefix='rc33-global-obligation-') as name:
        temporary = Path(name)
        for key, rel, script, expected_file in ROUTES:
            directory = ROOT / rel
            manifest_check = route_manifest(directory)
            result_path = temporary / (key + '.json')
            command = [sys.executable, '-B', str(directory / script), '--output', str(result_path)]
            sub_tick = time.monotonic()
            completed = subprocess.run(command, cwd=temporary, capture_output=True, text=True)
            commands.append({'argv': command, 'cwd': str(temporary), 'exit_status': completed.returncode,
                             'runtime_seconds': time.monotonic() - sub_tick})
            logs.append('$ ' + ' '.join(command) + '\n' + completed.stdout + completed.stderr)
            if completed.returncode:
                raise RuntimeError(logs[-1])
            observed = read(result_path)
            expected = read(directory / expected_file)
            assert observed == expected, key + ': replay result differs'
            assert observed['status'] in {'PASS', 'PASS_EXACT_CONTROLS'}
            route_results[key] = {**manifest_check, 'status': observed['status'],
                                  'result_matches_frozen_record': True,
                                  'result_sha256': sha(result_path)}
            if key == 'curves':
                assert len(observed['known_witnesses']) == 2
                assert len(observed['symbolic_hypothesis_controls']) == 2
            elif key == 'critical_ideals':
                assert len(observed['weighted_finite_controls']) == 13
                assert not observed['core_search_executed']
            elif key == 'simultaneous_matrix':
                assert observed['small_four_gate_domain']['orientation_matrices'] == 4592
                assert observed['dual_attempt']['candidate_count'] == 64
                assert observed['dual_attempt']['cage_survivors'] == 0
                assert observed['dual_attempt']['four_gate_survivors'] == 0
    ledger = check_ledger()
    after = integrity()
    assert before == after
    elapsed = time.monotonic() - tick
    non_claims = [
        'No global finiteness, global uniqueness, uniform all-curve height bound or exact minimum.',
        'No new core or new census over a global height, factor or base domain.',
        'The universal statements follow from written proofs, not from these finite controls.',
        'Imported MIN1>=284 and the MIN5 interval were not recomputed.',
        'No new Lean formalization or remote CI execution.',
    ]
    report = {
        'schema': 'RC33_GLOBAL_OBLIGATION_REPLAY_V1', 'status': 'PASS',
        'started_at': started, 'runtime_seconds': elapsed,
        'frozen_inputs_verified_before_and_after': len(before),
        'routes': route_results, 'ledger': ledger,
        'source_files_modified': False, 'historical_censuses_rerun': False,
        'non_claims': non_claims,
    }
    output_text = json.dumps(report, indent=2, ensure_ascii=False) + '\n'
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(output_text)
    if args.log:
        args.log.parent.mkdir(parents=True, exist_ok=True)
        args.log.write_text('\n'.join(logs))
    if args.manifest:
        import sympy
        def relative(path):
            return path.resolve().relative_to(ROOT).as_posix()
        result_path = relative(args.output)
        outputs = [{'path': result_path, 'sha256': sha(args.output), 'kind': 'result'}]
        if args.log:
            outputs.append({'path': relative(args.log), 'sha256': sha(args.log), 'kind': 'log'})
        manifest = {
            'schema_version': 2, 'claim_id': 'RC33-GLOBAL-OBLIGATION-20261202',
            'repository': {'commit': BASE_COMMIT, 'dirty': True},
            'command': [sys.executable, '-B', str(Path(__file__).resolve()), *sys.argv[1:]],
            'environment': {'software': [{'name': 'Python', 'version': sys.version},
                                         {'name': 'SymPy', 'version': sympy.__version__}],
                            'hardware': platform.platform()},
            'mathematics': {
                'assertion_tested': 'Frozen proof/source integrity, exact replay of all four declared route controls, and agreement of the seven claim records with the repository ledgers.',
                'coefficient_domain': 'Z and Q exact; symbolic polynomial identities and exact rational matrices over Q and Q[r].',
                'conventions': 'Ordered coordinates(A,C,D,Q); fixed r>=2 and original crossed-coprimality/bilateral-cage contract. Binary Smith controls keep odd complete canonical splittings.',
                'inputs': list(before),
                'bounds': {'authentic_curve_controls': 2, 'symbolic_boundary_families': 2,
                           'symbolic_uniform_ideal_multiplicities': [1, 2],
                           'weighted_ideal_domains': 13, 'lower_degree_ideal_domains': 12,
                           'smith_small_coordinate_max': 61, 'smith_small_tuples': 287,
                           'smith_oriented_matrices': 4592, 'authentic_orientations': 16,
                           'dual_candidates': 64, 'new_global_census': False},
                'non_claims': non_claims},
            'randomness': {'used': False, 'generator': '', 'seed': None},
            'run': {'started_at': started, 'runtime_seconds': elapsed, 'exit_status': 0,
                    'status': 'completed', 'resource_limits': {'memory_bytes': None,
                    'cpu_seconds': None, 'max_cores': 1, 'max_threads': 1}},
            'outputs': outputs,
            'checks': ['All frozen hashes agree before and after the replay.',
                       'All route input/output hashes match their recorded v2 manifests.',
                       'All four exact replay results equal the frozen route results.',
                       'All seven claim records and their dependency endpoints are consistent.'],
            'result': 'PASS for the stated controls and integrity. Global finiteness and uniqueness remain open.',
            'residual_risks': ['Written universal proofs are not a formal Lean verification.',
                               'Height constants depend on each fixed curve.',
                               'The specified auxiliary-ideal obstruction does not rule out all global methods.',
                               'The adjugate dual test covers only the declared pattern repairs on the authentic core.'],
            'input_artifacts': [{'path': name, 'sha256': digest, 'sha256_after': after[name]}
                                for name, digest in before.items()],
            'declared_results': [result_path], 'subcommands': commands,
        }
        args.manifest.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    if args.output:
        print(json.dumps({'status': 'PASS', 'seconds': elapsed, 'frozen_inputs': len(before),
                          'routes_replayed': 4, 'output': str(args.output.resolve())}))
    else:
        print(output_text, end='')


if __name__ == '__main__':
    main()
