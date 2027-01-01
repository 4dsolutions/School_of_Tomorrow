#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 30 17:15:25 2026

@author: kirbyurner

# Dec 30 2026:  scripts relating to music theory research
"""

from flextegrity import Cuboctahedron, Cube, Octahedron, RT, Amod
from flextegrity import Tetrahedron, InvTetrahedron, RD, PD, Icosahedron
from flextegrity import draw_edge, draw_poly, draw_vert
from flextegrity import third, half, ORIGIN, PHI
# from qrays import Qvector, Vector, A, B, C, D
# from tetravolume import E

# might become necessary
# import numpy as np
# import sympy as sy

from sympy import sqrt as rt2, sin, cos, Rational
# from mpmath import radians

from itertools import permutations
g = permutations((2,1,1,0))
UNIQUE = {p for p in g}  # set comprehension

# IVM_DIRS = {Qvector(x) for x in UNIQUE}

Svol = (PHI **-5)/2  
Evol = (rt2(2)/8) * (PHI ** -3)

sfactor = Svol/Evol

co_D    = Cuboctahedron()
co_R    = co_D * half
icosa_D = Icosahedron()
icosa_R = icosa_D * half

rt_E3   = RT()             # a SuperRT is born...
rt_E    = rt_E3 * (1/PHI)  
rt_R    = RT()  * half

rt_IW   = rt_R  * sfactor
rt_T    = rt_E  * (2 * third) ** third * (PHI/rt2(2)) # volume 5
rt_K    = rt_T  * (3 * half)  ** third # volume 7.5
rt_FF   = rt_IW * PHI  
rt_60   = rt_FF * PHI 

cube_3  = Cube() 
cube_24 = Cube() * 2
    
neon_green  = "rgb <0.1, 2.5, 0.2>"
neon_orange = "rgb <2.8, 0.75, 0.05>"
neon_yellow = "rgb <2.4, 2.6, 0.05>"

for shape in (rt_E3, rt_E, rt_R, rt_IW, rt_T, 
              rt_K, rt_FF, rt_60):
    shape.edge_color = neon_orange
    shape.edge_radius = 0.01
    
for shape in (cube_3, cube_24):
    shape.edge_color = neon_green
    shape.edge_radius = 0.01
    
for shape in co_D, co_R:
    shape.edge_color = neon_yellow
    shape.edge_radius = 0.01

pov_header = \
"""
// Persistence of Vision Ray Tracer Scene Description File
// File: xyz.pov
// Vers: 3.6
// Desc: test file
// Date: Sat Sep  7 09:49:33 2019
// Auth: me
// ==== Standard POV-Ray Includes ====
#include "colors.inc"     // Standard Color definitions
// include "textures.inc"   // Standard Texture definitions
// include "functions.inc"  // internal functions usable in user defined functions

// ==== Additional Includes ====
// Don't have all of the following included at once, it'll cost memory and time
// to parse!
// --- general include files ---
// include "chars.inc"      // A complete library of character objects, by Ken Maeno
// include "skies.inc"      // Ready defined sky spheres
// include "stars.inc"      // Some star fields
// include "strings.inc"    // macros for generating and manipulating text strings

// --- textures ---
// include "finish.inc"     // Some basic finishes
// include "glass.inc"      // Glass textures/interiors
// include "golds.inc"      // Gold textures
// include "metals.inc"     // Metallic pigments, finishes, and textures
// include "stones.inc"     // Binding include-file for STONES1 and STONES2
// include "stones1.inc"    // Great stone-textures created by Mike Miller
// include "stones2.inc"    // More, done by Dan Farmer and Paul Novak
// include "woodmaps.inc"   // Basic wooden colormaps
// include "woods.inc"      // Great wooden textures created by Dan Farmer and Paul Novak

global_settings {assumed_gamma 1.0}
global_settings {ambient_light rgb<1, 1, 1> }

// perspective (default) camera
camera {
  location  <5.5, 0.1, 0.2>
  rotate    <35, 35, 10.0>
  look_at   <0.0, 0.0,  0.0>
  right     x*image_width/image_height
}

// create a regular point light source
light_source {
  0*x                  // light's position (translated below)
  color rgb <1,1,1>    // light's color
  translate <-20, 15, 10>
}

// create a regular point light source
light_source {
  0*x                  // light's position (translated below)
  color rgb <1,1,1>    // light's color
  translate <20, -15, -10>
}

// sky_sphere { S_Cloud2 scale 2 translate -1}

background { color rgb <0.0, 0.0, 0.0> }
"""



def neon1():
    """
    reference grid: neon yellow COs green Cubes
    RTs: orange neon on black
    """
    
    with open("neon0.pov", "w") as frame0:
        frame0.write(pov_header)
        print("Frame0")
        
        draw_poly(co_R, frame0, e=True, v=False, f=False)
        draw_poly(co_D, frame0, e=True, v=False, f=False)    
        draw_poly(co_R, frame0, e=True, v=False, f=False)
        draw_poly(cube_3, frame0, e=True, v=False, f=False)
        draw_poly(cube_24, frame0, e=True, v=False, f=False)
        
        draw_poly(rt_R, frame0, e=True, v=False, f=False)
        
    with open("neon1.pov", "w") as frame1:
        frame1.write(pov_header)
        print("Frame1")
        
        draw_poly(co_R, frame1, e=True, v=False, f=False)
        draw_poly(co_D, frame1, e=True, v=False, f=False)    
        draw_poly(co_R, frame1, e=True, v=False, f=False)
        draw_poly(cube_3, frame1, e=True, v=False, f=False)
        draw_poly(cube_24, frame1, e=True, v=False, f=False)
        
        draw_poly(rt_IW, frame1, e=True, v=False, f=False)
        
    with open("neon2.pov", "w") as frame2:
        frame2.write(pov_header)
        print("Frame2")
        
        draw_poly(co_R, frame2, e=True, v=False, f=False)
        draw_poly(co_D, frame2, e=True, v=False, f=False)    
        draw_poly(co_R, frame2, e=True, v=False, f=False)
        draw_poly(cube_3, frame2, e=True, v=False, f=False)
        draw_poly(cube_24, frame2, e=True, v=False, f=False)
        
        draw_poly(rt_T, frame2, e=True, v=False, f=False)
        
    with open("neon3.pov", "w") as frame3:
        frame3.write(pov_header)
        print("Frame3")
        
        draw_poly(co_R, frame3, e=True, v=False, f=False)
        draw_poly(co_D, frame3, e=True, v=False, f=False)    
        draw_poly(co_R, frame3, e=True, v=False, f=False)
        draw_poly(cube_3, frame3, e=True, v=False, f=False)
        draw_poly(cube_24, frame3, e=True, v=False, f=False)
        
        draw_poly(rt_E, frame3, e=True, v=False, f=False)

    with open("neon4.pov", "w") as frame4:
        frame4.write(pov_header)
        print("Frame4")
        
        draw_poly(co_R, frame4, e=True, v=False, f=False)
        draw_poly(co_D, frame4, e=True, v=False, f=False)    
        draw_poly(co_R, frame4, e=True, v=False, f=False)
        draw_poly(cube_3, frame4, e=True, v=False, f=False)
        draw_poly(cube_24, frame4, e=True, v=False, f=False)
        
        draw_poly(rt_K, frame4, e=True, v=False, f=False)

    with open("neon5.pov", "w") as frame5:
        frame5.write(pov_header)
        print("Frame5")
        
        draw_poly(co_R, frame5, e=True, v=False, f=False)
        draw_poly(co_D, frame5, e=True, v=False, f=False)    
        draw_poly(co_R, frame5, e=True, v=False, f=False)
        draw_poly(cube_3, frame5, e=True, v=False, f=False)
        draw_poly(cube_24, frame5, e=True, v=False, f=False)
        
        draw_poly(rt_FF, frame5, e=True, v=False, f=False)
        
    with open("neon6.pov", "w") as frame6:
        frame6.write(pov_header)
        print("Frame6")
        
        draw_poly(co_R, frame6, e=True, v=False, f=False)
        draw_poly(co_D, frame6, e=True, v=False, f=False)    
        draw_poly(co_R, frame6, e=True, v=False, f=False)
        draw_poly(cube_3, frame6, e=True, v=False, f=False)
        draw_poly(cube_24, frame6, e=True, v=False, f=False)
        
        draw_poly(rt_E3, frame6, e=True, v=False, f=False)
        
    with open("neon7.pov", "w") as frame7:
        frame7.write(pov_header)
        print("Frame7")
        
        draw_poly(co_R, frame7, e=True, v=False, f=False)
        draw_poly(co_D, frame7, e=True, v=False, f=False)    
        draw_poly(co_R, frame7, e=True, v=False, f=False)
        draw_poly(cube_3, frame7, e=True, v=False, f=False)
        draw_poly(cube_24, frame7, e=True, v=False, f=False)
        
        draw_poly(rt_60, frame7, e=True, v=False, f=False)
  
if __name__ == "__main__":
    neon1()