#!/usr/bin/env python3
"""Run exactly the declared controls and record their immutable inputs."""
from __future__ import annotations
import datetime
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parent
INPUTS=['CURVE_FINITENESS_ES.md','REFERENCES.json','verify_curve_controls.py','run_curve_controls.py']

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    before={n:sha(ROOT/n) for n in INPUTS}
    started=datetime.datetime.now(datetime.timezone.utc).isoformat();tick=time.monotonic()
    command=[sys.executable,'-B',str(ROOT/'verify_curve_controls.py'),'--output',str(ROOT/'VERIFICATION.json')]
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    (ROOT/'VERIFY_LOG.txt').write_text(result.stdout+result.stderr)
    if result.returncode:raise RuntimeError(result.stdout+result.stderr)
    output=json.loads((ROOT/'VERIFICATION.json').read_text())
    assert output['status']=='PASS_EXACT_CONTROLS'
    after={n:sha(ROOT/n) for n in INPUTS};assert before==after
    elapsed=time.monotonic()-tick
    manifest={
      'schema_version':2,'claim_id':'RC33-ALL-FIXED-CURVE-FINITENESS-CONTROLS',
      'repository':{'commit':'cd42c032967ca5558283b4a281111bbc4d128d07','dirty':True},
      'command':[sys.executable,'-B','run_curve_controls.py'],
      'environment':{'software':[{'name':'Python','version':sys.version},{'name':'SymPy','version':output['sympy_version']}], 'hardware':platform.platform()},
      'mathematics':{'assertion_tested':'The two authentic cores satisfy the new exact gcd and height-ratio controls; two exact symbolic families establish the necessity of the non-root-unity weight and bilateral cage hypotheses.',
        'coefficient_domain':'Z, Q, and Q[t]; exact Python integers, Fraction and SymPy polynomial arithmetic.',
        'conventions':'Coordinates [A:C:D:Q], primitive positive representatives; r is fixed; standard logarithmic projective height and eta=1/4.',
        'inputs':INPUTS,
        'bounds':{'authentic_cores':2,'symbolic_hypothesis_control_families':2,'new_core_scan':False,'height_cap':None},
        'non_claims':output['non_claims']},
      'randomness':{'used':False,'generator':'','seed':None},
      'run':{'started_at':started,'runtime_seconds':elapsed,'exit_status':0,'status':'completed','resource_limits':{'memory_bytes':None,'cpu_seconds':None,'max_cores':1,'max_threads':1}},
      'outputs':[{'path':'VERIFICATION.json','sha256':sha(ROOT/'VERIFICATION.json'),'kind':'result'},{'path':'VERIFY_LOG.txt','sha256':sha(ROOT/'VERIFY_LOG.txt'),'kind':'log'}],
      'checks':['Four original homogeneous divisibilities and crossed gcd1 on both authentic cores.',
        'Within-side gcds divide r²−1; all six pair-height ratios obey the derived interval.',
        'Both augmented eight-coordinate integer vectors are primitive and meet the height-ratio bound.',
        'Both symbolic hypothesis-control families satisfy all four polynomial divisibilities exactly.',
        'Pairwise polynomial resultants and parity certify primitiveness for every positive integer parameter in the controls.'],
      'result':'PASS for the exact stated arithmetic and symbolic controls. The theorem for every algebraic curve is established in the written proof using classical height theory and Weil reciprocity, not by these checks.',
      'residual_risks':['No independent Lean formalization of the curve theorem.',
        'The height-machine constants depend on the fixed curve; no global or uniform numerical height bound is produced.',
        'No global uniqueness or finiteness across all curves follows.'],
      'input_artifacts':[{'path':n,'sha256':h,'sha256_after':after[n]} for n,h in before.items()],
      'declared_results':['VERIFICATION.json'],'subcommand':command
    }
    (ROOT/'RUN_MANIFEST.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':'PASS_EXACT_CONTROLS','seconds':elapsed,'authentic_cores':2,'symbolic_families':2,'proof_sha256':sha(ROOT/'CURVE_FINITENESS_ES.md')}))

if __name__=='__main__':main()
