#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec 19 16:27:02 2026

Mind the Gap exhibit:
https://colab.research.google.com/drive/16CUIH4NEqJWIGpOF4C0TxI3_WF0W-7Mw?usp=sharing
    
@author: kirbyurner
"""
from sympy import sqrt as rt2, Rational
from flextegrity import RT

root2 = rt2(2)
root5 = rt2(5)
ϕ     = (1 + root5)/2

gap  = Rational(2,3)**Rational(1,3) * (ϕ/root2)

rt   = RT()          # an RT is born, now lets rescale its edges...
rt_e = rt * (1/ϕ)    # unit radius, hugs IVM ball, volume 5+
rt_t = rt_e * gap    # volume 5

print()
print("RT_E")
print(f"IVM volume (alg): {rt_e.volume.simplify()}")
print(f"IVM volume (dec): {rt_e.volume.evalf(30)}")
print()
print(f"Gap (alg)       : {gap.simplify()}")
print(f"Gap (dec)       : {gap.evalf(30)}")
print()
print("RT_T")
print(f"IVM volume (alg): {rt_t.volume}")
print(f"IVM volume (dec): {rt_t.volume.evalf(30)}")
