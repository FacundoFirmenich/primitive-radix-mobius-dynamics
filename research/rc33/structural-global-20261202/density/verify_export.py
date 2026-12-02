#!/usr/bin/env python3
"""Verify this immutable export from any cwd; optional --output is external.

Replays only the previously declared finite residue/reciprocity/volume checks.
It does not enlarge any mathematical domain or search for global cores.
"""
from __future__ import annotations

import argparse
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parent


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def integrity(manifest):
    expected={item['path']:item for item in manifest['files']}
    assert len(expected)==len(manifest['files'])
    found={str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()}
    assert found==set(expected)|{'EXPORT_MANIFEST.json'}
    for name,item in expected.items():
        path=(ROOT/name).resolve()
        assert ROOT in path.parents
        assert path.stat().st_size==item['bytes']
        assert sha(path)==item['sha256'],name
    return len(expected)


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path);args=ap.parse_args()
    if args.output and (args.output.resolve()==ROOT or ROOT in args.output.resolve().parents):
        ap.error('--output must be outside this immutable export')
    manifest=json.loads((ROOT/'EXPORT_MANIFEST.json').read_text())
    count=integrity(manifest);tick=time.monotonic()
    expected=json.loads((ROOT/'VERIFICATION.json').read_text())
    old_volume=json.loads((ROOT/'VOLUME_CHECKS.json').read_text())
    with tempfile.TemporaryDirectory(prefix='rc33-density-export-') as name:
        tmp=Path(name)
        for item in manifest['files']:
            target=tmp/item['path'];target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/item['path'],target)
        result=subprocess.run([sys.executable,'-B',str(tmp/'run_audit.py')],cwd=tmp,capture_output=True,text=True)
        if result.returncode:raise RuntimeError(result.stdout+result.stderr)
        got=json.loads((tmp/'VERIFICATION.json').read_text())
        volume=json.loads((tmp/'VOLUME_CHECKS.json').read_text())
        run=json.loads((tmp/'RUN_MANIFEST.json').read_text())
        assert got['status']==volume['status']=='PASS'
        assert (tmp/'LOCAL_COUNTS.jsonl').read_bytes()==(ROOT/'LOCAL_COUNTS.jsonl').read_bytes()
        exact_fields=['local_residue_cases','local_residues_examined','known_core_reciprocity',
                      'small_four_gate_tuples_checked','small_four_gate_scope',
                      'small_four_gate_examples','finite_prime_rays']
        for key in exact_fields:assert got[key]==expected[key],key
        assert volume['symbolic_primitive_verified'] is True
        for j in ('j_plus','j_minus'):
            for order in ('first_order','second_order','closed'):
                assert abs(Decimal(volume[j][order])-Decimal(old_volume[j][order]))<Decimal('1e-55')
        assert integrity(manifest)==count
        report={'schema':'RC33_DENSITY_EXPORT_VERIFICATION_V1','status':'PASS',
                'export_manifest_sha256':sha(ROOT/'EXPORT_MANIFEST.json'),
                'files_verified_before_and_after':count,'runtime_seconds':time.monotonic()-tick,
                'local_residue_cases':len(got['local_residue_cases']),
                'local_residues_examined':got['local_residues_examined'],
                'small_four_gate_tuples_verified':got['small_four_gate_tuples_checked'],
                'known_core_reciprocity_verified':True,'finite_prime_ray_controls':len(got['finite_prime_rays']),
                'exact_volume_primitive_verified':True,'volume_quadrature_decimal_precision':volume['mpmath_decimal_precision'],
                'full_original_finite_domains_replayed':True,'domains_extended':False,
                'source_files_modified':False,'private_source_contents_required':False,
                'compiled_binaries_distributed':False,'fresh_run_manifest':run,
                'non_claims':got['non_claims']}
    text=json.dumps(report,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        output=args.output.resolve();output.parent.mkdir(parents=True,exist_ok=True);output.write_text(text)
        print(json.dumps({'status':'PASS','output':str(output),'files_verified':count,'seconds':report['runtime_seconds']}))
    else:print(text,end='')


if __name__=='__main__':main()
