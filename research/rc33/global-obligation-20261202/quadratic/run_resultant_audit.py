#!/usr/bin/env python3
"""Record the exact declared algebraic controls; does not search for cores."""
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
INPUTS=['RESULTANT_OBSTRUCTION_ES.md','verify_resultants.py','run_resultant_audit.py']
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    before={n:sha(ROOT/n) for n in INPUTS}
    start=datetime.datetime.now(datetime.timezone.utc).isoformat();tick=time.monotonic()
    command=[sys.executable,'-B',str(ROOT/'verify_resultants.py'),'--output',str(ROOT/'RESULTANT_VERIFICATION.json')]
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    elapsed=time.monotonic()-tick
    (ROOT/'VERIFY_LOG.txt').write_text(result.stdout+result.stderr)
    if result.returncode:raise RuntimeError(result.stderr)
    verified=json.loads((ROOT/'RESULTANT_VERIFICATION.json').read_text());assert verified['status']=='PASS'
    after={n:sha(ROOT/n) for n in INPUTS};assert before==after
    manifest={
      'schema_version':2,'claim_id':'RC33-GLOBAL-RESULTANT-POLYNOMIAL-OBSTRUCTION',
      'repository':{'commit':'cd42c032967ca5558283b4a281111bbc4d128d07','dirty':True},
      'command':command,
      'environment':{'software':[{'name':'Python','version':sys.version},{'name':'SymPy','version':sympy.__version__}],
                     'hardware':platform.platform()},
      'mathematics':{'assertion_tested':'The symbolic four-resultant matrix has determinant k²−1; the stated generic resultant identities and hypothesis-boundary examples hold exactly.',
        'coefficient_domain':'Q[T] and symbolic polynomial coefficient rings over Q',
        'conventions':'r2 and r3 are the target normal factors; counterexamples to omitted hypotheses are explicitly not genuine core families.',
        'inputs':INPUTS,
        'bounds':{'generic_symmetry_degrees':[1,2],'multiplicativity_degrees':[2,1,1],
                  'nonmonic_repeated_root_factors':[2,3],'hypothesis_boundary_examples':2,
                  'core_census_executed':False},
        'non_claims':['The all-degree theorem follows from the written proof, not finite degree tests.',
                      'No global uniqueness, uniform all-curve bound or new core is asserted.']},
      'randomness':{'used':False,'generator':'','seed':None},
      'run':{'started_at':start,'runtime_seconds':elapsed,'exit_status':result.returncode,'status':'completed',
             'resource_limits':{'memory_bytes':None,'cpu_seconds':None,'max_cores':1,'max_threads':1}},
      'outputs':[{'path':n,'sha256':sha(ROOT/n),'kind':kind} for n,kind in [('RESULTANT_VERIFICATION.json','result'),('VERIFY_LOG.txt','log')]],
      'checks':['Exact matrix determinant','Generic resultant symmetry with the degree sign',
                'Generic resultant multiplicativity','Repeated-root and nonmonic leading coefficient retained',
                'Explicit unequal-degree and r1 examples verify the hypotheses are necessary'],
      'result':'PASS for all declared exact controls; universal proof is separate.',
      'residual_risks':['No independent Lean formalization.',
                        'No finite test can establish an all-degree theorem; the proof by products over roots supplies that quantifier.'],
      'input_artifacts':[{'path':n,'sha256':v,'sha256_after':after[n]} for n,v in before.items()],
      'declared_results':['RESULTANT_VERIFICATION.json'],
      'engineering_correction':'The first control execution detected an opposite determinant sign in the chosen row order. The text and assertion now use k²−1. The contradiction k²=1 was unaffected.'}
    (ROOT/'RUN_MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':'PASS','seconds':elapsed,'input_hashes_unchanged':True}))


if __name__=='__main__':main()
