#!/usr/bin/env python3
"""Independent integration-order checks, exact primitive and 60-digit quadrature."""
import json
from pathlib import Path
import mpmath as mp
import sympy as sp

u=sp.symbols('u',positive=True)
primitive=-sp.log(2/u)**3/12
assert sp.simplify(sp.diff(primitive,u)-sp.log(2/u)**2/(4*u))==0
mp.mp.dps=60
half=mp.mpf(1)/2
breakpoint=mp.mpf(3)/2
first_plus=half*mp.quad(lambda x:mp.log(2/x)*mp.log(x)/x,[1,breakpoint])+half*mp.log(breakpoint)*mp.quad(lambda x:mp.log(2/x)/x,[breakpoint,2])
first_minus=half*mp.quad(lambda x:mp.log(2/x)*mp.log(2*x/3)/x,[breakpoint,2])
second_plus=mp.quad(lambda z:mp.log(2/(z-half))**2/(2*(2*z-1)),[breakpoint,2])
second_minus=mp.quad(lambda z:mp.log(2/(z+half))**2/(2*(2*z+1)),[1,breakpoint])
closed_plus=(mp.log(2)**3-mp.log(mp.mpf(4)/3)**3)/12
closed_minus=mp.log(mp.mpf(4)/3)**3/12
assert max(abs(first_plus-closed_plus),abs(second_plus-closed_plus),abs(first_minus-closed_minus),abs(second_minus-closed_minus))<mp.mpf('1e-58')
report={'status':'PASS','symbolic_primitive_verified':True,'mpmath_decimal_precision':60,'sympy_version':sp.__version__,'mpmath_version':mp.__version__,
        'j_plus':{'first_order':str(first_plus),'second_order':str(second_plus),'closed':str(closed_plus)},
        'j_minus':{'first_order':str(first_minus),'second_order':str(second_minus),'closed':str(closed_minus)},
        'scope':'Exact primitive identity plus two numerical integration orders; the universal exact volume derivations are in the written proof.'}
Path(__file__).with_name('VOLUME_CHECKS.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({'status':'PASS','exact_primitive':True,'quadrature_orders':2,'decimal_precision':60}))
