#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""

Simplified Quadray Coordinates with all the essentials:
    26 predefined vectors A-Z
    Volume from Lengths
    Volume from Coordinates
    
    A goal here is to keep it minimal, stripped, but with
    all the essentials and fleshed out enough to promote 
    interactive play at the console as well as to enable 
    the included demo or demos
    
    For visuals:  https://flic.kr/s/aHBqjDeyg1 (Flickr album)


Created on Thu Dec 17 07:24:29 2026
@author: kirbyurner
MIT License

Dec   20, 2026: add demo0, demo3
Dec   19, 2026: add demo2 
Dec   17, 2026: initialized, based on much older source code
"""

from sympy import sqrt as rt2, Matrix, Rational, Integer
import sympy as sp
from operator import add, neg, mul
from collections import namedtuple
from random import choice

XYZ = namedtuple("xyz_vector", "x y z")
IVM = namedtuple("ivm_vector", "a b c d")

zero  = Integer(0)
half  = Rational(1, 2)
one   = Integer(1)
two   = Integer(2)
three = Integer(3)

root2 = rt2(2)
root5 = rt2(5)
PHI   = (one + root5)/two
sfactor = 20/(5 * root2 * PHI**2) # VE/icosa vol ratio

Syn3 = rt2(Rational(9,8))

DIAM = one # comment out if DIAM = two
# DIAM = two
RAD  = DIAM / 2

class Qvector:
    """Quadray vector"""

    def __init__(self, arg):
        """Initialize a vector at an (a,b,c,d)"""
        self.coords = self.norm(arg)
        self.a, self.b, self.c, self.d = self.coords

    def __repr__(self):
        return repr(self.coords)

    def norm(self, arg):
        """Normalize such that 4-tuple all non-negative members."""
        minarg = min(arg)
        return IVM(arg[0] - minarg, 
                   arg[1] - minarg, 
                   arg[2] - minarg, 
                   arg[3] - minarg)
 
    def __eq__(self, other):
        return self.coords == other.coords

    def __mul__(self, scalar):
        """Return vector (self) * scalar."""
        newcoords = [scalar * dim for dim in self.coords]
        return type(self)(newcoords)

    __rmul__ = __mul__ # allow scalar * vector

    def __truediv__(self,scalar):
        """Return vector (self) * 1/scalar"""        
        return self.__mul__(1/scalar)
    
    def __add__(self,v1):
        """Add a vector to this vector, return a vector""" 
        newcoords = tuple(map(add, v1.coords, self.coords))
        return type(self)(newcoords)
        
    def __sub__(self,v1):
        """Subtract vector from this vector, return a vector"""
        return self.__add__(-v1)
    
    def __neg__(self):      
        """Return a vector, the negative of this one."""
        return type(self)(tuple(map(neg, self.coords)))

    def length(self):
        """
        https://grunch.net/synergetics/quadintro.html
        uses canonical normalization and distance formula for DIAM=2
        so a half factor added for DIAM=1 default
        """
        a,b,c,d = self.coords
        return DIAM * half * rt2(sp.Rational(3,2) 
                                 * (a**2 + b**2 + c**2 + d**2)  
                                 - (a*b + a*c + a*d + b*c + b*d + c*d))

    def xyz(self):
        """
        Return self as an xyz Vector (Qvector -> Vector)
        """
        return (self.a * Vector(( root2/4,  root2/4,  root2/4)) + 
                self.b * Vector((-root2/4, -root2/4,  root2/4)) + 
                self.c * Vector((-root2/4,  root2/4, -root2/4)) + 
                self.d * Vector(( root2/4, -root2/4, -root2/4)))

ORIGIN = Qvector((zero, zero, zero, zero))
A = Qvector((one, zero, zero, zero))
B = Qvector((zero, one, zero, zero))
C = Qvector((zero, zero, one, zero))
D = Qvector((zero, zero, zero ,one))

E,F,G,H     = -A, -B, -C, -D
I,J,K,L,M,N = A+B, A+C, A+D, B+C, B+D, C+D
O,P,Q,R,S,T = I+J, I+K, I+L, I+M, N+J, N+K
U,V,W,X,Y,Z = N+L, N+M, J+L, L+M, M+K, K+J
    
class Vector:
    """
    XYZ vector -- improved since version 1.0
    """

    def __init__(self, arg):
        """Initialize a vector at an (x,y,z)"""
        self.xyz = XYZ(*arg)

    def __repr__(self):
        return repr(self.xyz)

    def __mul__(self, scalar):
        """Return vector (self) * scalar."""
        newcoords = [scalar * dim for dim in self.xyz]
        return type(self)(newcoords)

    __rmul__ = __mul__ # allow scalar * vector

    def __truediv__(self,scalar):
        """Return vector (self) * 1/scalar"""        
        return self.__mul__(1.0/scalar)
    
    def __add__(self,v1):
        """Add a vector to this vector, return a vector""" 
        newcoords = map(add, v1.xyz, self.xyz)
        return type(self)(newcoords)

    def unit(self):
        return self.__mul__(one/self.length())

    def dot(self,v1):
        """
        Return scalar dot product of this with another vector.
        """
        return sum(map(mul , v1.xyz, self.xyz))

    def length(self):
        """Return this vector's length in R units or D units"""
        return DIAM * rt2(self.dot(self))
        
    def quadray(self):
        """
        Return self as a quadray Vector (Vector -> Qvector)
        """ 
        return (self.x * Qvector((root2, 0, 0, root2)) + 
                self.y * Qvector((root2, 0, root2, 0)) + 
                self.z * Qvector((root2, root2, 0, 0)))
                   
def GdJ(a, b, c, d, e, f):
    """
    Gerald de Jong volume from lengths
    https://youtu.be/aucACotE4sQ
    
    see tetravolume.py for Piero della Francesca and Cayley-Menger
    algorithms for volume from lengths, as modified by Syn3
    """
    a2,b2,c2,d2,e2,f2 = [x**2 for x in (a, b, c, d, e, f)] # 2nd power us

    _open   = sum((a2 * b2 * e2, 
                   a2 * b2 * f2, 
                   a2 * c2 * d2,  
                   a2 * c2 * e2, 
                   a2 * d2 * e2, 
                   a2 * e2 * f2,
                   b2 * c2 * d2, 
                   b2 * c2 * f2, 
                   b2 * d2 * f2, 
                   b2 * e2 * f2, 
                   c2 * d2 * e2, 
                   c2 * d2 * f2))
    
    _closed = sum((a2 * b2 * d2, 
                   a2 * c2 * f2, 
                   b2 * c2 * e2, 
                   d2 * e2 * f2))

    _oppo   = sum((a2 * e2 * (a2 + e2),
                   b2 * f2 * (b2 + f2),
                   c2 * d2 * (c2 + d2)))
    
    return rt2((_open - _closed - _oppo)/2) * (1/DIAM**3) # D = 1D or 2R

def qvolume(q0, q1, q2, q3):
    """
    Construct a 5x5 matrix per Tom Ace
    """
    M = Matrix([
        q0.coords + (1,),
        q1.coords + (1,),
        q2.coords + (1,),
        q3.coords + (1,),
        [1,1,1,1,0]])
    return (abs(M.det())/4) # that's it!

def demo0():
    """
    unit volume home base tetrahedron
    """
    print()
    print("Home Base Tet Volume:")
    ivm_volume = qvolume(A,B,C,D) # = 1
    print(f"Tom Ace matrix method: {ivm_volume}") 

    lengths = [q.length() for q in (A-B, A-C, A-D, B-C, C-D, B-D)]
    ivm_volume = GdJ(*lengths)    # = 1
    print(f"Gerald de Jong method: {ivm_volume}") 

def demo1():
    """
    generate a random IVM tetrahedron from the 12 VE rays, report
    """
    turtle0 = ORIGIN
    turtle1 = ORIGIN
    turtle2 = ORIGIN
    turtle3 = ORIGIN

    cubocta_vecs = O,P,Q,R,S,T,U,V,W,X,Y,Z
    
    for jump in range(100):
        turtle0 = turtle0 + choice(cubocta_vecs)
        turtle1 = turtle1 + choice(cubocta_vecs)        
        turtle2 = turtle2 + choice(cubocta_vecs)
        turtle3 = turtle3 + choice(cubocta_vecs)
    
    lengths = ((turtle0 - turtle1).length(),
               (turtle0 - turtle2).length(),
               (turtle0 - turtle3).length(),
               (turtle1 - turtle2).length(),
               (turtle2 - turtle3).length(),
               (turtle3 - turtle1).length())

    print()
    print("The CCP tet has coordinates:")
    print("IVM:")
    print(turtle0, 
          turtle1, 
          turtle2, 
          turtle3, sep="\n")
    print("XYZ:")    
    print(turtle0.xyz(), 
          turtle1.xyz(), 
          turtle2.xyz(), 
          turtle3.xyz(), sep="\n")
    print()
    print("The CCP tet has lengths:") 
    for lbl, length in zip(("ab","ac", "ad", "bc", "cd", "bd"),lengths):
        print(f"{lbl}: {length}")
    
    print("Its IVM volume is:")
    print(GdJ(*lengths))    
    print("Double checking:")
    ivm_volume = qvolume(turtle0, turtle1, turtle2, turtle3)
    print(ivm_volume)
    print("Its XYZ volume is:")
    xyz_volume = ivm_volume * 1/Syn3
    print(xyz_volume.evalf(10))
    print("IVM:XYZ: ", (ivm_volume / xyz_volume).evalf(10))

def demo2():
    """
    Express the A module vertexes in terms of Qvectors
    and compute its volume of 1/24 using the Ace matrix
    """
    # vertexes
    amod_E  = ORIGIN              # origin (E) = center tetrahedron
    amod_C  = B                   # to vertex (C), choose Qvector B
    amod_D  = (B + C)/two         # to mid-edge D of BC on tetra base 
    amod_F  = (B + C + D)/three   # to face-center of base F
    
    coords = (amod_E, amod_C, amod_D, amod_F)
    
    # apex E to base F, C, D
    EF = amod_F
    CE = B
    DE = amod_D
    
    # around the base, F, C, D
    CF = amod_C - amod_F
    CD = amod_C - amod_D
    DF = amod_D - amod_F
    
    lengths = [v.length() for v in (EF, CE, DE, CF, CD, DF)]
    
    print()
    print("The A module has coordinates:")
    print(*coords, sep="\n")
    print()
    print("The A module has lengths:") 
    for lbl, length in zip(("EF","CE", "DE", "CF", "CD", "DF"), 
                           lengths):
        print(f"{lbl}: {length}") 

    print("Its IVM volume is:")
    print(GdJ(*lengths))    
    print("Double checking:")
    ivm_volume = qvolume(amod_E, amod_C, amod_D, amod_F)
    print(ivm_volume)
    print("Its XYZ volume is:")
    xyz_volume = ivm_volume * 1/Syn3
    print(xyz_volume.evalf(10))
    print("IVM:XYZ: ", (ivm_volume / xyz_volume).evalf(10))

def demo3():
    """change DIAM from 1 (default) to 2 and back"""
    
    global DIAM, RAD
    
    DIAM = two
    RAD  = DIAM/two
    
    print()
    # lengths double as unit is only half as long
    for lbl, qv in zip(('A','B','C','D'), (A,B,C,D)):
        print(f"DIAM = 2; {lbl}.length() = {qv.length()}")
    # xyz coords unchanged
    for lbl, qv in zip(('A','B','C','D'), (A,B,C,D)):
        print(f"DIAM = 2; {lbl}.xyz() = {qv.xyz()}") 
    # Vector lengths match Qvector lengths
    for lbl, qv in zip(('A','B','C','D'), (A,B,C,D)):
        print(f"DIAM = 2; {lbl}.xyz().length() = {qv.xyz().length()}") 
        
    demo0() # home base tet
    demo2() # volumes unaffected (A module demo)
    
    # back to defaults
    DIAM = one
    RAD  = DIAM/two
    
    print()
    # lengths half what they were as unit twice as long
    for lbl, qv in zip(('A','B','C','D'), (A,B,C,D)):
        print(f"DIAM = 1; {lbl}.length() = {qv.length()}")
    # xyz coords unchanged
    for lbl, qv in zip(('A','B','C','D'), (A,B,C,D)):
        print(f"DIAM = 1; {lbl}.xyz() = {qv.xyz()}")
    # Vector lengths match Qvector lengths
    for lbl, qv in zip(('A','B','C','D'), (A,B,C,D)):
        print(f"DIAM = 1; {lbl}.xyz().length() = {qv.xyz().length()}") 

    demo0() # home base tet
    demo2() # volumes unaffected (A module demo)
                
if __name__ == "__main__":
    # select demo by uncommenting it
    # demo0()
    # demo1()
    # demo2()
    demo3()