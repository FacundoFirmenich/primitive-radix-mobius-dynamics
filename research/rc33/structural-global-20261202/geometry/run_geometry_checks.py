#!/usr/bin/env python3
"""Rebuild and execute exactly the declared finite geometry/dual-atlas controls."""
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
INPUTS=['dual_dq_atlas.cpp','verify_dual_dq.py','structural_checks.py',
        'SYMMETRIC_GEOMETRY_AND_DUAL_ATLAS_ES.md','run_geometry_checks.py']
OUTPUTS=['control_337_63.jsonl','control_337_63_summary.json',
         'box_21.jsonl','box_21_summary.json','box_151.jsonl','box_151_summary.json',
         'independent_verification.json','final_verification.json','structural_checks.json']
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    before={n:sha(ROOT/n) for n in INPUTS};started=datetime.datetime.now(datetime.timezone.utc).isoformat();tick=time.monotonic()
    log=[];commands=[]
    def run(argv):
        t=time.monotonic();r=subprocess.run(list(map(str,argv)),cwd=ROOT,capture_output=True,text=True)
        commands.append({'argv':list(map(str,argv)),'cwd':str(ROOT),'exit_status':r.returncode,'seconds':time.monotonic()-t})
        log.append('$ '+' '.join(map(str,argv))+'\n'+r.stdout+r.stderr)
        if r.returncode:raise RuntimeError(log[-1])
    with tempfile.TemporaryDirectory(prefix='rc33-dual-dq-') as tmp:
        binary=Path(tmp)/'dual_dq_atlas'
        run(['g++','-O3','-std=c++17',ROOT/'dual_dq_atlas.cpp','-o',binary])
        binary_sha=sha(binary)
        run([binary,337,63,'control_337_63',337,63])
        run([binary,21,21,'box_21'])
        run([sys.executable,'-B',ROOT/'verify_dual_dq.py','control_337_63.jsonl',
             '--oracle',21,'--compare','box_21.jsonl','--output','independent_verification.json'])
        run([binary,151,151,'box_151'])
        run([sys.executable,'-B',ROOT/'verify_dual_dq.py','box_151.jsonl','control_337_63.jsonl','--output','final_verification.json'])
        run([sys.executable,'-B',ROOT/'structural_checks.py','--output','structural_checks.json'])
    after={n:sha(ROOT/n) for n in INPUTS};assert before==after
    for n in OUTPUTS:assert (ROOT/n).is_file()
    big=json.loads((ROOT/'box_151_summary.json').read_text());small=json.loads((ROOT/'independent_verification.json').read_text())
    final=json.loads((ROOT/'final_verification.json').read_text());symbolic=json.loads((ROOT/'structural_checks.json').read_text())
    assert big['completed'] and big['pairs']==4550 and big['primitive_four_gates']==0
    assert small['independent_comparison']=='PASS' and final['status']==symbolic['status']=='PASS'
    assert len(final['realizations'])==1
    (ROOT/'VERIFY_LOG.txt').write_text('\n'.join(log))
    elapsed=time.monotonic()-tick
    compiler=subprocess.run(['g++','--version'],capture_output=True,text=True,check=True).stdout.splitlines()[0]
    manifest={
      'schema_version':2,'claim_id':'RC33-DUAL-DQ-ATLAS-AND-PLUCKER-STRUCTURE',
      'repository':{'commit':'4a69467b59f0ced21097d84400a8b12b9feeaca2','dirty':True,
                    'canonical_continuation_observed':'6d94f2150110329d4bd7aed7be34d8bc236fa7fe'},
      'command':[sys.executable,'-B','run_geometry_checks.py'],
      'environment':{'software':[{'name':'Python','version':sys.version},{'name':'C++ compiler','version':compiler},
                                 {'name':'SymPy','version':symbolic['sympy_version']}],'hardware':platform.platform()},
      'mathematics':{'assertion_tested':'The exact binary D,Q-factor enumerator recovers the authentic full fixed-factor control; agrees with an unfiltered divisor-pair oracle in box21; exhausts box151 with no four-gate candidate; symbolic Plucker identities, 96 authentic binary pair/orientation controls and the weighted normal-factor-three control pass.',
        'coefficient_domain':'Z and Q; exact C++ signed128 arithmetic and Python Fraction/SymPy',
        'conventions':'Odd pairwise-coprime binary normal core; j,theta,zeta each±1; open archimedean inequalities; all e,f in each declared factor domain, not only smaller factors.',
        'inputs':INPUTS,
        'bounds':{'fixed_factor_control':[337,63],'independent_divisor_pair_box':21,'complete_new_factor_box':151,
                  'new_factor_pairs':4550,'new_cofactor_cells':21737580,'height_cap':None,'binary_core_height_is_bounded_by_fixed_factors':True},
        'non_claims':['No global uniqueness','No full census up to a common height','No new MIN1 or MIN5 bound',
                      'No exclusion of higher-degree polynomial families','No classification of arbitrary fixed-cofactor algebraic fibres',
                      'The binary bound5120, cofactor rows, parameter ranges and D,Q enumerator are not transferred to factor3']},
      'randomness':{'used':False,'generator':'','seed':None},
      'run':{'started_at':started,'runtime_seconds':elapsed,'exit_status':0,'status':'completed',
             'resource_limits':{'memory_bytes':None,'cpu_seconds':None,'max_cores':1,'max_threads':1}},
      'outputs':[{'path':n,'sha256':sha(ROOT/n),'kind':'result'} for n in OUTPUTS]+[{'path':'VERIFY_LOG.txt','sha256':sha(ROOT/'VERIFY_LOG.txt'),'kind':'log'}],
      'checks':['Original four divisibilities, full six-modulus base CRT, and ten rational map edges for the authentic core',
                'Independent all divisor-pairs oracle for box21, without the C++ CRT or window filters',
                'All16 sign assignments in rank-two nondegeneracy and all96 authentic factor-pair orientations',
                'Generic symbolic Plucker identities and the explicit eight-parameter incidence inverse',
                'Normal-factor-three exact control uses a coprime partner for each coordinate, without requiring gcd(A,C)=1'],
      'result':'PASS: exact stated finite domains and symbolic controls; universal statements have separate written proofs.',
      'residual_risks':['No independently reimplemented complete box151 enumeration; its geometric/CRT reduction has a written proof and a separate small-box oracle.',
                        'Polynomial-family obstruction applies only under equal positive degree and polynomial coprimality hypotheses; it is not global uniqueness.'],
      'input_artifacts':[{'path':n,'sha256':h,'sha256_after':after[n]} for n,h in before.items()],
      'declared_results':OUTPUTS,'subcommands':commands,
      'compiled_binary':{'sha256':binary_sha,'distributed':False},
      'large_box_result':big,
      'prior_sources':[{'path':'research/rc33/executed-offensive-20261202/binary/BILINEAR_CRT_REDUCTION.md','git_blob_sha1':'e5cd82e3e2067f681e827b08c4114ad6db13d97f'},
                       {'path':'research/rc33/executed-offensive-20261202/binary/FOUR_CHARTS.md','git_blob_sha1':'99aa2e1af7d84012eb56f65562ebd199ca4b77d5'}]}
    (ROOT/'RUN_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'status':'PASS','seconds':elapsed,'factor_pairs':big['pairs'],'cofactor_cells':big['cofactor_cells'],
                      'new_candidates':big['primitive_four_gates'],'known_controls':len(final['realizations'])}))

if __name__=='__main__':main()
