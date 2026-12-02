"""Exact symbolic checks of the projective width proof; no numerical fitting."""
import json
import sympy as S
a,b,z,h=S.symbols('alpha beta z h')
c=(a-6)/(a+3)
w1=(1+b-S.Rational(9)/(a+3))*(a/b-b/a)
dw1=(-c*(a*a+b*b)-2*b**3)/(a*b*b)
assert S.cancel(S.diff(w1,b)-dw1)==0
lo1=S.Rational(9)/(a+3)
lo2=(a+3*b)/(a+b)
assert S.cancel(lo1-lo2-a*(6-a-3*b)/((a+3)*(a+b)))==0
wlow=(z-1)*(3*z*z+4*z-4)/(2*z*z)
whigh=(3-2*z)*(3*z*z+4*z-4)/(2*(2*z+3)*(2-z))
dlow=(6-5*z)*(27*z*z+35*z-30)/(90*z*z)
dhigh=(5*z-6)*(54*z*z+43*z-122)/(90*(2-z)*(2*z+3))
assert S.cancel(S.Rational(16,45)-wlow-dlow)==0
assert S.cancel(S.Rational(16,45)-whigh-dhigh)==0
poly=8*z**4-15*z**3+22*z*z-20*z+8
shifted=8*h**4+17*h**3+25*h*h+11*h+3
assert S.expand(poly.subs(z,h+1)-shifted)==0
assert wlow.subs(z,S.Rational(6,5))==whigh.subs(z,S.Rational(6,5))==S.Rational(16,45)
print(json.dumps({'identities_exact':True,'continuous_extremum':{'alpha':'12/5','beta':'4/5','L':'5/3','U':'9/5','weighted_width':'16/45'},'D_positions_per_Q_max':2,'D_positions_max_if_epsilon_le_2':1,'proof_of_signs':'TERNARY_ATLAS_PROOF_ES.md, section 6'},indent=2))
