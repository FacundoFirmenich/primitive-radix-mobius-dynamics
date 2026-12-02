#!/usr/bin/env python3
"""Run and seal the exact conic-ideal algebra controls; no core enumeration."""
import datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time
import sympy

ROOT=Path(__file__).resolve().parent
INPUTS=['CONIC_IDEAL_RIGIDITY_ES.md','conic_ideal_matrix.py','symbolic_minors.py',
        'SYMBOLIC_MINORS.json','verify_conic_ideals.py','run_conic_audit.py']
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    before={n:sha(ROOT/n) for n in INPUTS};started=datetime.datetime.now(datetime.timezone.utc).isoformat();tick=time.monotonic()
    command=[sys.executable,'-B',str(ROOT/'verify_conic_ideals.py'),'--output',str(ROOT/'CONIC_IDEAL_VERIFICATION.json')]
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    elapsed=time.monotonic()-tick
    (ROOT/'VERIFY_LOG.txt').write_text(result.stdout+result.stderr)
    if result.returncode:raise RuntimeError(result.stderr)
    proof_checks=json.loads((ROOT/'CONIC_IDEAL_VERIFICATION.json').read_text());assert proof_checks['status']=='PASS'
    after={n:sha(ROOT/n) for n in INPUTS};assert before==after
    manifest={
      'schema_version':2,'claim_id':'RC33-ALL-MULTIPLICITY-CONIC-IDEAL-RIGIDITY',
      'repository':{'commit':'cd42c032967ca5558283b4a281111bbc4d128d07','dirty':True},
      'command':command,
      'environment':{'software':[{'name':'Python','version':sys.version},{'name':'SymPy','version':sympy.__version__}],
                     'hardware':platform.platform()},
      'mathematics':{'assertion_tested':'Exact conic-ideal power constraints give symbolic full-rank minors in degrees4 and8 for every r>=2, and the declared weighted boundary domains match the all-multiplicity induction.',
        'coefficient_domain':'Q[A,C,D,Q] and Q[r] exact symbolic matrices',
        'conventions':'I_A=(A,D²−r²Q²), I_C=(C,D²−Q²), I_D=(D,C²−r²A²), I_Q=(Q,C²−A²); ordinary powers and exact coefficient divisibility.',
        'inputs':INPUTS,
        'bounds':{'symbolic_uniform_multiplicities':[1,2],'degrees':[4,8],
                  'symbolic_weight_domain':'all real r>=2 by exact polynomial real-root counts',
                  'finite_weighted_controls':len(proof_checks['weighted_finite_controls']),
                  'r1_hypothesis_boundary_controls':2,'core_census_executed':False},
        'non_claims':['The all-multiplicity theorem follows from the written induction, not the finite degree controls.',
                      'No global uniqueness, all-height core census or nonconstant auxiliary invariant is claimed.',
                      'The result rules out the stated critical polynomial-quotient method, not all global height methods.']},
      'randomness':{'used':False,'generator':'','seed':None},
      'run':{'started_at':started,'runtime_seconds':elapsed,'exit_status':result.returncode,'status':'completed',
             'resource_limits':{'memory_bytes':None,'cpu_seconds':None,'max_cores':1,'max_threads':1}},
      'outputs':[{'path':n,'sha256':sha(ROOT/n),'kind':kind} for n,kind in [('CONIC_IDEAL_VERIFICATION.json','result'),('VERIFY_LOG.txt','log')]],
      'checks':['All symbolic minors recomputed and factorized exactly',
                'Every listed factor has no root for r>=2, and its value at2 is nonzero',
                'Minor columns cover every monomial except the predicted kernel monomial',
                'Thirteen explicit weighted domains at critical degree; twelve also at the preceding degree',
                'The r1 boundary has dimensions4 and9',
                'The four-corner elimination is checked symbolically'],
      'result':'PASS for all stated exact controls; universal induction and arithmetic scope in the accompanying proof.',
      'residual_risks':['No independent Lean formalization.',
                        'The identification of a separately proposed global geometric divisor with these ordinary conic-ideal powers must preserve the scheme and multiplicity definitions.'],
      'input_artifacts':[{'path':n,'sha256':h,'sha256_after':after[n]} for n,h in before.items()],
      'declared_results':['CONIC_IDEAL_VERIFICATION.json'],
      'engineering_correction':'An initial verification assertion compared expanded and factored symbolic expressions structurally. It was changed to check that their expanded difference is zero; no mathematical formula changed.'}
    (ROOT/'RUN_MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':'PASS','seconds':elapsed,'weighted_controls':len(proof_checks['weighted_finite_controls']),
                      'symbolic_multiplicities':[1,2],'input_hashes_unchanged':True}))

if __name__=='__main__':main()
