#!/usr/bin/env python3
"""Reproduce the finite density and reciprocity checks and record a v2 manifest."""
from __future__ import annotations
import datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time

ROOT=Path(__file__).resolve().parent
INPUTS=['local_counts.cpp','verify_density.py','verify_volumes.py','run_audit.py',
        'DENSITY_AND_RECIPROCITY_ES.md','REFERENCES.json']
RESULTS=['LOCAL_COUNTS.jsonl','VERIFICATION.json','VOLUME_CHECKS.json']


def sha(name):return hashlib.sha256((ROOT/name).read_bytes()).hexdigest()


def main():
    before={n:sha(n) for n in INPUTS};started=datetime.datetime.now(datetime.timezone.utc).isoformat();tick=time.monotonic()
    logs=[];commands=[]
    def execute(argv):
        t=time.monotonic();r=subprocess.run([str(x) for x in argv],cwd=ROOT,capture_output=True,text=True)
        commands.append({'argv':[str(x) for x in argv],'exit_status':r.returncode,'seconds':time.monotonic()-t})
        logs.append(r.stdout+r.stderr)
        if r.returncode:raise RuntimeError(r.stdout+r.stderr)
        return r.stdout
    with tempfile.TemporaryDirectory(prefix='rc33-density-') as tmp:
        binary=Path(tmp)/'local_counts'
        execute(['g++','-O3','-std=c++17','local_counts.cpp','-o',binary])
        binary_hash=hashlib.sha256(binary.read_bytes()).hexdigest()
        (ROOT/'LOCAL_COUNTS.jsonl').write_text(execute([binary]))
        execute([sys.executable,'-B','verify_density.py','--counts','LOCAL_COUNTS.jsonl','--output','VERIFICATION.json'])
        execute([sys.executable,'-B','verify_volumes.py'])
    elapsed=time.monotonic()-tick;after={n:sha(n) for n in INPUTS};assert before==after
    (ROOT/'AUDIT_STDOUT.txt').write_text('\n'.join(logs))
    compiler=subprocess.run(['g++','--version'],capture_output=True,text=True,check=True).stdout.splitlines()[0]
    verification=json.loads((ROOT/'VERIFICATION.json').read_text());volume=json.loads((ROOT/'VOLUME_CHECKS.json').read_text())
    assert verification['status']==volume['status']=='PASS'
    manifest={
      'schema_version':2,'claim_id':'RC33-DENSITY-RECIPROCITY-20261202',
      'repository':{'commit':'4a69467b59f0ced21097d84400a8b12b9feeaca2','dirty':True,'note':'Pinned public source plus new analytical and finite-check files'},
      'command':[sys.executable,'-B','run_audit.py'],
      'environment':{'software':[{'name':'Python','version':sys.version},{'name':'C++ compiler','version':compiler},{'name':'SymPy','version':volume['sympy_version']},{'name':'mpmath','version':volume['mpmath_version']}],'hardware':platform.platform()},
      'mathematics':{'assertion_tested':'The exact local residue formulas agree with direct original-contract enumeration; crossed Jacobi law holds on the known core and the complete specified small domain; six finite-prime ray controls pass; the two volume integration orders agree.',
                    'coefficient_domain':'Z and Q for finite assertions; symbolic real logarithms and 60-digit quadrature for the volume control',
                    'conventions':'Odd primes; both j signs; residues A,C,Q,E modulo p^n; all-power local ray proof is separate from finite controls; heuristic products are model quantities only.',
                    'inputs':INPUTS,
                    'bounds':{'local_cases':22,'residues_examined':verification['local_residues_examined'],'jacobi_positive_odd_coordinate_bound':61,'finite_prime_ray_control_bound':101,'formal_product_prime_bound':10000,'quadrature_decimal_precision':60},
                    'non_claims':verification['non_claims']},
      'randomness':{'used':False,'generator':'','seed':None},
      'run':{'started_at':started,'runtime_seconds':elapsed,'exit_status':0,'status':'completed','resource_limits':{'memory_bytes':None,'cpu_seconds':None,'max_cores':1,'max_threads':1}},
      'outputs':[{'path':n,'sha256':sha(n),'kind':'result'} for n in RESULTS]+[{'path':'AUDIT_STDOUT.txt','sha256':sha('AUDIT_STDOUT.txt'),'kind':'log'}],
      'checks':['Direct exhaustive residue enumeration tests existence of B without the derived density formula','Jacobi law checked on the authentic binary core and every tuple in its stated small arithmetic domain','Primitive rays tested for six large exact parameters and all primes through101; universal proof is written separately','Exact symbolic primitive checked; independent integration orders evaluated at60 decimal digits','All input hashes stable before and after'],
      'result':'PASS in the stated finite domains. Universal claims rely on the supplied proofs; the core-counting heuristic remains unproved.',
      'residual_risks':['No global equidistribution theorem links the independent-root model to actual cores','No classification of all factor-level reciprocity constraints','No formal kernel verification of the universal proofs','Quadrature is a finite numerical control; exact volume proof is symbolic and written'],
      'input_artifacts':[{'path':n,'sha256':before[n],'sha256_after':after[n]} for n in INPUTS],
      'declared_results':RESULTS,'subcommands':commands,'compiled_binary_sha256':binary_hash,'compiled_binary_distributed':False}
    (ROOT/'RUN_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'status':'PASS','seconds':elapsed,'local_cases':22,'residues_examined':verification['local_residues_examined'],'jacobi_tuples':verification['small_four_gate_tuples_checked'],'manifest':'RUN_MANIFEST.json'}))


if __name__=='__main__':main()
