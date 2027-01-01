#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thurs Feb 13 2025

@author: K. Urner

Nov 29 2026: SuperDuper_RT (test15)
Mar 27 2026: add Platonics (test11)
Feb  7 2026: add A module
Feb  5 2026: new tests
Apr  8 2025: make this 2nd of 2 files, flex_scripts1.py being the first
Feb 19 2025: import PHI as sympy object vs using math.sqrt  
"""

from flextegrity import pov_header, Cuboctahedron, Cube, Octahedron, RT, Amod
from flextegrity import Tetrahedron, InvTetrahedron, RD, PD, Icosahedron
from flextegrity import Edge, draw_edge, draw_poly, draw_vert
from flextegrity import third, half, ORIGIN, PHI
from qrays import Qvector, Vector, A, B, C, D
from tetravolume import E

# might become necessary
# import numpy as np
# import sympy as sy

from sympy import sqrt as rt2, sin, cos, Rational, Symbol, simplify
from mpmath import radians

from itertools import permutations
g = permutations((2,1,1,0))
UNIQUE = {p for p in g}  # set comprehension

IVM_DIRS = {Qvector(x) for x in UNIQUE}

Svol = (PHI **-5)/2  
Evol = (rt2(2)/8) * (PHI ** -3)

sfactor = Svol/Evol


# adding a new camera creates a parsing warning as the default
# header has a camera already. This is not a show-stopper.
CLOSEUP = \
"""
// perspective (default) camera
camera {
  location  <0.1, 3.6, 0.1>
  rotate    <20, 0, 20>
  look_at   <0.0, 0.0,  0.2>
  right     x*image_width/image_height
}

"""

CLOSEUP1 = \
"""

// perspective (default) camera
camera {
  location  <2.0, 2.6, 2.1>
  rotate    <-90, 180, -80>
  look_at   <0.0, 0.0,  0.2>
  right     x*image_width/image_height
}

"""

CLOSEUP2 = \
"""

// perspective (default) camera
camera {
  location  <2.0, 2.6, 2.1>
  rotate    <10, 20, 0>
  look_at   <0.0, 0.0,  0.2>
  right     x*image_width/image_height
}

"""

CLOSEUP3 = \
"""

// perspective (default) camera
camera {
  location  <2.0/1.5, 2.6/1.5, 2.1/1.5>
  look_at   <0.0, 0.0,  0.2>
  right     x*image_width/image_height
}

"""

def test1():

    brown  = "rgb <{}, {}, {}>".format(102/255, 51/255, 0)
    green  = "rgb <0, 1, 0>"
    blue   = "rgb <0, 0, 1>"
 
    with open("rotate.pov", "w") as T:
        T.write(pov_header)

        tip = Qvector((0,1,1,2))
        x_spoke = Qvector((1,0,0,0))
        draw_edge(Edge(ORIGIN, x_spoke), blue, 0.03, T)

        for degrees in range(360):
            newtip = tip.qrotA(degrees)
            edge = Edge(ORIGIN, newtip)
            draw_edge(edge, brown, 0.03, T)
            draw_vert(newtip, c=green , r=0.03, t=T)

def test2():

    tet    = Tetrahedron()
    invtet = InvTetrahedron()
    cube   = Cube()
    octa   = Octahedron()
    rd     = RD()         # hug ball
    cubocta= Cuboctahedron()
    icosa  = Icosahedron()
    pd     = PD()
    rt     = RT() * (1/PHI) # hug ball

    thickness: float = 0.03    
    for shape in tet, invtet, cube, octa, rd, cubocta, icosa, pd, rt:
        shape.edge_radius = thickness
    
    with open("nh00.pov", "w") as T:
        "just ivm ball"
        T.write(pov_header)
        T.write(CLOSEUP)
        
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)
        
    with open("nh01.pov", "w") as T:
        "orange tet"
        T.write(pov_header)
        T.write(CLOSEUP)

        draw_poly(tet, T)        

    with open("nh02.pov", "w") as T:
        "orange + black tet"
        T.write(pov_header) 
        T.write(CLOSEUP)

        draw_poly(tet, T)
        draw_poly(invtet, T)
        
    with open("nh03.pov", "w") as T:
        "orange + black tet + green_cube"
        T.write(pov_header) 
        T.write(CLOSEUP)

        draw_poly(tet, T)
        draw_poly(invtet, T)
        draw_poly(cube, T)
        
    with open("nh04.pov", "w") as T:
        "orange + black tet + green_cube + red_oct"
        T.write(pov_header)
        T.write(CLOSEUP)

        draw_poly(tet, T)
        draw_poly(invtet, T)
        draw_poly(cube, T)
        draw_poly(octa, T)
        
    with open("nh05.pov", "w") as T:
        "orange + black tet + green_cube + red_oct + blue_RD"
        T.write(pov_header)        
        T.write(CLOSEUP)

        draw_poly(tet, T)
        draw_poly(invtet, T)
        draw_poly(cube, T)
        draw_poly(octa, T)
        draw_poly(rd, T)
        
    with open("nh06.pov", "w") as T:
        "orange + black tet + green_cube + red_oct + blue_RD + yellow_CO"
        T.write(pov_header)
        T.write(CLOSEUP)

        draw_poly(tet, T)
        draw_poly(invtet, T)
        draw_poly(cube, T)
        draw_poly(octa, T)
        draw_poly(rd, T)
        draw_poly(cubocta, T)
        
    with open("nh07.pov", "w") as T:
        "yellow_CO + cyan_icosa"
        T.write(pov_header)
        T.write(CLOSEUP)

        draw_poly(cubocta, T)
        draw_poly(icosa, T)
        
    with open("nh08.pov", "w") as T:
        "yellow_CO + cyan_icosa + brown_PD"
        T.write(pov_header) 
        T.write(CLOSEUP)

        draw_poly(cubocta, T)
        draw_poly(icosa, T)
        draw_poly(pd, T)
        
    with open("nh09.pov", "w") as T:
        "yellow_CO + cyan_icosa + brown_PD + purple_RT"
        T.write(pov_header)
        T.write(CLOSEUP)

        draw_poly(cubocta, T)
        draw_poly(icosa, T)
        draw_poly(pd, T)
        draw_poly(rt, T)     
        
    with open("nh10.pov", "w") as T:
        "purple_RT + ball"
        T.write(pov_header)
        T.write(CLOSEUP)

        draw_poly(rt, T) 
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)        

    with open("nh11.pov", "w") as T:
        "just ivm ball"
        T.write(pov_header)
        T.write(CLOSEUP)
        
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)


def test3():

    tet    = Tetrahedron()
    invtet = InvTetrahedron()

    thickness: float = 0.03    
    for shape in tet, invtet:
        shape.edge_radius = thickness
        
    with open("test_shot.pov", "w") as T:
        "orange + black tet"
        T.write(pov_header) 
        T.write(CLOSEUP)

        draw_poly(tet, T)
        draw_poly(invtet, T)

def test4():
    """
    ((0, 'sin', 'cos', 0),
     ('sin', 0, 'cos', 0),
     (0, 'sin', 0, 'cos'),
     ('sin', 'cos', 0, 0),
     ('sin', 0, 0, 'cos'),
     (0, 0, 'sin', 'cos')]
    """

    green   = "rgb <0, 1, 0>"
    orange  = "rgb <{}, {}, {}>".format(1, 128/255, 0)

    red     = "rgb <1, 0, 0>"
    blue    = "rgb <0, 0, 1>"
    yellow  = "rgb <1, 1, 0>"
    brown   = "rgb <{}, {}, {}>".format(102/255, 51/255, 0)
    magenta = "rgb <{}, {}, {}>".format(1, 0, 1)
    purple  = "rgb <{}, {}, {}>".format(0, 128/255, 128/255)
    cyan    =  "rgb <{}, {}, {}>".format(0, 1, 1)
    pink    =  "rgb <{}, {}, {}>".format(1, 105/255, 180/255)
    
    cu = Cube()
    cu.edge_radius = 0.03
    
    oc = Octahedron()
    oc.edge_radius = 0.03
    
    with open("trig_test.pov", "w") as T:
        T.write(pov_header)
        # T.write(CLOSEUP)
        
        #draw_edge(Edge(ORIGIN, A), black, 0.03, T)
        #draw_edge(Edge(ORIGIN, B), black, 0.03, T)
        #draw_edge(Edge(ORIGIN, C), black, 0.03, T)
        #draw_edge(Edge(ORIGIN, D), black, 0.03, T)

        #draw_edge(Edge(ORIGIN, -A), black, 0.03, T)
        #draw_edge(Edge(ORIGIN, -B), black, 0.03, T)
        #draw_edge(Edge(ORIGIN, -C), black, 0.03, T)
        #draw_edge(Edge(ORIGIN, -D), black, 0.03, T)
        
        # draw_vert(ORIGIN, orange, 0.05, T)
        
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)
        draw_poly(cu, T)  # canonical cube tv 3
        draw_poly(oc, T)  # canonical octahedron tv 4
        
        for i in range(360): # from 0 to 359 degrees
            r = radians(i)
            sinr, cosr = sin(r), cos(r)
            p0 = Qvector((0, sinr, cosr, 0)) # (0, sin, cos, 0)
            p1 = Qvector((sinr, 0, cosr, 0)) # (sin, 0, cos, 0)
            p2 = Qvector((0, sinr, 0, cosr)) # (0, sin, 0, cos)
            p3 = Qvector((sinr, cosr, 0, 0)) # (sin, cos, 0, 0)
            p4 = Qvector((sinr, 0, 0, cosr)) # (sin, 0, 0, cos)          
            p5 = Qvector((0, 0, sinr, cosr)) # (0, 0, sin, cos)
            
            draw_vert(p0, magenta, 0.03, T)
            draw_vert(p1, blue,    0.03, T)
            draw_vert(p2, orange,  0.03, T)
            draw_vert(p3, yellow,  0.03, T)
            draw_vert(p4, pink,    0.03, T)
            draw_vert(p5, cyan,    0.03, T)

def test5():
    magenta = "rgb <{}, {}, {}>".format(1, 0, 1)
    
    cu3    = Cube()            # face diagonals = D
    cu3.edge_radius = 0.03

    xyzcu  = cu3 * (1/rt2(2))  # cube edges = R
    xyzcu.edge_color = magenta
    xyzcu.edge_radius = 0.03
    xyzcu.vert_color = magenta

    rd     = RD()              # hug ball
        
    with open("learn_s3_0.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(xyzcu, T)
        
    with open("learn_s3_1.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(xyzcu, T)
        draw_poly(rd, T)

    with open("learn_s3_2.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(xyzcu, T)
        draw_poly(rd, T)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

def test6():

    big_size = 0.07
    sml_size = 0.04

    green   = "rgb <0, 1, 0>"
    blue    = "rgb <0, 0, 1>"
    yellow  = "rgb <1, 1, 0>"
    red     = "rgb <1, 0, 0>"
    
    cu3    = Cube()            # face diagonals = D
    cu3.edge_radius = 0.03

    BRYG  = Tetrahedron() 
    BRYG.edge_radius = 0.03

    bryg  = InvTetrahedron() 
    bryg.edge_radius = 0.03
    
    oc4    = Octahedron()          
    oc4.edge_radius = 0.03
    
    rd6    = RD()          
    rd6.edge_radius = 0.03

    with open("ccp_ball_1.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(BRYG, T)
        draw_poly(bryg, T)
        
        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)

        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)
           
    with open("ccp_ball_2.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(BRYG, T)
        draw_poly(bryg, T)
        
        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)

        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)
        
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

    with open("ccp_ball_3.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(BRYG, T)
        draw_poly(bryg, T)
        
        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)

        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)
    
        draw_poly(oc4, T)
        draw_poly(rd6, T)
        
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

    with open("ccp_ball_4.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(BRYG, T)
        draw_poly(bryg, T)
        
        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)

        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)
    
        draw_poly(oc4, T)
        draw_poly(rd6, T)

def test7():
    """
    This function gets detailed expository treatment 
    in a School of Tomorrow Jupyter Notebook:
        
    https://github.com/4dsolutions/School_of_Tomorrow/blob/master/Shapes_Framework.ipynb
    """
    
    ic    = Icosahedron()    # edges D
    ic.edge_radius = 0.03

    pd  = PD()               # Icosa's dual
    pd.edge_radius = 0.03

    rt  = RT()               # their "begot" 
    rt.edge_radius = 0.03
    
    rt_e    = rt * (1/PHI)          
    rt_e.edge_radius = 0.03
 
    with open("genesis_1.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(ic, T)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)
     
    with open("genesis_2.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(ic, T)
        draw_poly(pd, T)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

    with open("genesis_3.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(ic, T)
        draw_poly(pd, T)
        draw_poly(rt, T)
        
    with open("genesis_4.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(ic, T)
        draw_poly(pd, T)
        draw_poly(rt_e, T)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

    with open("genesis_5.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(rt_e, T)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

def test8():
    
    cu3   = Cube()
    cu3.edge_radius = 0.01
    
    hbt   = Tetrahedron()
    hbt.edge_radius = 0.01
    
    amod  = Amod()
    amod.edge_radius = 0.02

    with open("amod_in_hbt.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP)
        draw_poly(cu3, T)
        draw_poly(hbt, T)
        draw_poly(amod, T)

def test9():

    big_size = 0.10
    sml_size = 0.05

    black   = "rgb <0, 0, 0>"
    green   = "rgb <0, 1, 0>"
    blue    = "rgb <0, 0, 1>"
    yellow  = "rgb <1, 1, 0>"
    red     = "rgb <1, 0, 0>"
    magenta = "rgb <{}, {}, {}>".format(1, 0, 1)
    orange  = "rgb <{}, {}, {}>".format(1, 128/255, 0)
    
    OX = Edge(Vector((0, 0, 0)), Vector(( 1, 0, 0)))
    Ox = Edge(Vector((0, 0, 0)), Vector((-1, 0, 0)))

    OY = Edge(Vector((0, 0, 0)), Vector(( 0, 1, 0)))
    Oy = Edge(Vector((0, 0, 0)), Vector(( 0,-1, 0)))
    
    OZ = Edge(Vector((0, 0, 0)), Vector(( 0, 0, 1)))
    Oz = Edge(Vector((0, 0, 0)), Vector(( 0, 0,-1)))

    cu3    = Cube()            # face diagonals = D
    cu3.edge_radius = 0.03

    BRYG  = Tetrahedron()      # not drawn
    BRYG.edge_radius = 0.03
    
    with open("test9_closeup_3.pov", "w") as T:
        
        T.write(pov_header) 
        T.write(CLOSEUP1)
        
        draw_edge(OX, magenta, 0.03, T)
        draw_edge(Ox, magenta, 0.03, T)

        draw_edge(OY, orange, 0.03, T)
        draw_edge(Oy, orange, 0.03, T)

        draw_edge(OZ, black, 0.03, T)
        draw_edge(Oz, black, 0.03, T)
        
        draw_poly(cu3, T)

        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)
          
        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)
        
        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)
        
def test10():

    big_size = 0.10
    sml_size = 0.05
    
    black   = "rgb <0, 0, 0>"
    green   = "rgb <0, 1, 0>"
    blue    = "rgb <0, 0, 1>"
    yellow  = "rgb <1, 1, 0>"
    red     = "rgb <1, 0, 0>"
    # magenta = "rgb <{}, {}, {}>".format(1, 0, 1)
    orange  = "rgb <{}, {}, {}>".format(1, 128/255, 0)
    
    OX = Edge(Vector((0, 0, 0)), Vector(( 1, 0, 0)))
    Ox = Edge(Vector((0, 0, 0)), Vector((-1, 0, 0)))

    OY = Edge(Vector((0, 0, 0)), Vector(( 0, 1, 0)))
    Oy = Edge(Vector((0, 0, 0)), Vector(( 0,-1, 0)))
    
    OZ = Edge(Vector((0, 0, 0)), Vector(( 0, 0, 1)))
    Oz = Edge(Vector((0, 0, 0)), Vector(( 0, 0,-1)))

    OA = Edge(ORIGIN, A)
    OB = Edge(ORIGIN, B)
    OC = Edge(ORIGIN, C)
    OD = Edge(ORIGIN, D)        

    cu3    = Cube()            # face diagonals = D
    cu3.edge_radius = 0.03

    with open("ivm_xyz_spokes_0.pov", "w") as T:
        
        T.write(pov_header) 
        T.write(CLOSEUP)
        
        draw_edge(OX, black, 0.03, T)
        draw_edge(Ox, black, 0.03, T)

        draw_edge(OY, black, 0.03, T)
        draw_edge(Oy, black, 0.03, T)

        draw_edge(OZ, black, 0.03, T)
        draw_edge(Oz, black, 0.03, T)
        
        draw_poly(cu3, T)

        draw_edge(OA, red, 0.03, T)
        draw_edge(OB, green, 0.03, T)
        draw_edge(OC, blue, 0.03, T)
        draw_edge(OD, yellow, 0.03, T)

        draw_vert(ORIGIN, orange, 0.10, T)   
        
        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)
        
        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)

    with open("ivm_xyz_spokes_1.pov", "w") as T:
        
        T.write(pov_header) 
        T.write(CLOSEUP)
        
        draw_edge(OX, black, 0.03, T)
        draw_edge(Ox, black, 0.03, T)

        draw_edge(OY, black, 0.03, T)
        draw_edge(Oy, black, 0.03, T)

        draw_edge(OZ, black, 0.03, T)
        draw_edge(Oz, black, 0.03, T)
        
        draw_poly(cu3, T)

        draw_edge(OA, red, 0.03, T)
        draw_edge(OB, green, 0.03, T)
        draw_edge(OC, blue, 0.03, T)
        draw_edge(OD, yellow, 0.03, T)

        draw_vert(ORIGIN, orange, 0.10, T)   
        
        draw_vert(A, red, half, T)
        draw_vert(B, green, half, T)
        draw_vert(C, blue, half, T)
        draw_vert(D, yellow, half, T)
        
        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)

    with open("ivm_xyz_spokes_2.pov", "w") as T:
        
        T.write(pov_header) 
        T.write(CLOSEUP)
        
        draw_edge(OX, black, 0.03, T)
        draw_edge(Ox, black, 0.03, T)

        draw_edge(OY, black, 0.03, T)
        draw_edge(Oy, black, 0.03, T)

        draw_edge(OZ, black, 0.03, T)
        draw_edge(Oz, black, 0.03, T)
        
        draw_poly(cu3, T)

        draw_edge(OA, red, 0.03, T)
        draw_edge(OB, green, 0.03, T)
        draw_edge(OC, blue, 0.03, T)
        draw_edge(OD, yellow, 0.03, T)

        draw_vert(ORIGIN, orange, half, T)   
        
        draw_vert(A, red, big_size, T)
        draw_vert(B, green, big_size, T)
        draw_vert(C, blue, big_size, T)
        draw_vert(D, yellow, big_size, T)
        
        draw_vert(-A, red, sml_size, T)
        draw_vert(-B, green, sml_size, T)
        draw_vert(-C, blue, sml_size, T)
        draw_vert(-D, yellow, sml_size, T)        

def test11():
    """
    The Platonics as three dual pairs 
    in the context of the Synergetics
    Concentric Hierarchy

    Returns
    -------
    None.
    
    Outputs
    -------
    .pov file suitable for rendering
    in POV-Ray or other compatible engine

    """
    
    # dual pair
    orange_guy = Tetrahedron()
    black_guy = InvTetrahedron()
    
    # dual pair
    green_guy = Cube()
    red_guy = Octahedron()
    
    # dual pair
    cyan_guy = Icosahedron()
    brown_guy = PD()
    
    # write out
    print("Writing...")
    with open("platonics.pov", "w") as T:
        T.write(pov_header) 
        T.write(CLOSEUP1)
        
        for shape in (orange_guy, black_guy, 
                      green_guy, red_guy, 
                      cyan_guy, brown_guy):
        
            shape.edge_radius = 0.03
            shape.vert_radius = 0.03
            
            draw_poly(shape, T)

def test12():
    
    with open("RT_in_Cube.pov", "w") as T:
        T.write(pov_header)
        
        IW = Icosahedron() * half * sfactor
        octa = Octahedron()
        cube = Cube()
        rt = RT() * 0.540181513475453
        print(rt.volume.evalf())
    
        for shape in (IW, octa, cube, rt):
        
            shape.edge_radius = 0.01
            shape.vert_radius = 0.01
            
            draw_poly(shape, T)

            
def test13():
    
    with open("RT_in_Cube.pov", "w") as T:
        T.write(pov_header)
        
        IW = Icosahedron() * half * sfactor
        octa = Octahedron()
        cube = Cube()
        rt = RT() * 0.540181513475453
        rd = RD() * (rt2(2)/PHI)
        print(rt.volume.evalf())
        print(rd.volume.evalf())
    
        for shape in (IW, octa, cube, rt, rd):
        
            shape.edge_radius = 0.01
            shape.vert_radius = 0.01
            
            draw_poly(shape, T)

def test14():
    # coords for PD and Icosa from Johnny Tri Goode 
    
    from tetravolume import root5
    
    𝛟  = PHI
    PD_coords = {'a':(0 , 𝛟 , 1/𝛟 , root5), 
                 'b':(𝛟 , 0 , root5 , 1/𝛟), 
                 'c':(1/𝛟 , root5 , 0 , 𝛟),
                 'd':(root5 , 1/𝛟, 𝛟 , 0), 
                 
                 'e':(𝛟 , 1/𝛟 , 0 , root5),
                 'f':(0 , root5 , 𝛟 , 1/𝛟),
                 'g':(root5 , 0 , 1/𝛟 , 𝛟),
                 'h':(1/𝛟 , 𝛟 , root5 , 0), 
                 
                 'i':(1/𝛟 , 0 , 𝛟 , root5),
                 'j':(root5 , 𝛟 , 0 , 1/𝛟), 
                 'k':(0 , 1/𝛟 , root5 , 𝛟),
                 'l':(𝛟 , root5 , 1/𝛟 , 0),
                 
                 'm':(2, 2, 2, 0),
                 'n':(2, 2, 0, 2),
                 'o':(2, 0, 2, 2),
                 'p':(0, 2, 2, 2),
        
                 'q':(0, 0, 0, 2),
                 'r':(0, 0, 2, 0),
                 's':(0, 2, 0, 0),
                 't':(2, 0, 0, 0)}

    
    vertexes = {}
    for k, v in PD_coords.items():
        vertexes[k] = Qvector(v)
    
    class NewPD(PD):
        pass
    
    pd = NewPD()
    pd.vertexes = vertexes
    pd.faces = (
    ('n', 't', 'j'),
    ('s', 'n', 'c'),
    ('s', 'p', 'f'),
    ('d', 't', 'm'),
    ('o', 'r', 'b'),
    ('h', 'r', 'm'),
    ('k', 'p', 'r'),
    ('q', 'o', 'i'),
    ('q', 'n', 'e'),
    ('l', 's', 'm'),
    ('g', 'o', 't'),
    ('a', 'q', 'p'),
    ('d', 'r', 'm'),
    ('d', 'r', 'b'),
    ('o', 'd', 'b'),
    ('o', 'd', 't'),
    ('h', 's', 'm'),
    ('h', 's', 'f'),
    ('h', 'p', 'f'),
    ('h', 'p', 'r'),
    ('k', 'o', 'r'),
    ('k', 'o', 'i'),
    ('q', 'k', 'i'),
    ('q', 'k', 'p'),
    ('l', 't', 'm'),
    ('l', 't', 'j'),
    ('l', 'n', 'j'),
    ('l', 's', 'n'),
    ('g', 'n', 't'),
    ('g', 'n', 'e'),
    ('g', 'q', 'e'),
    ('g', 'q', 'o'),
    ('a', 's', 'p'),
    ('a', 's', 'c'),
    ('a', 'n', 'c'),
    ('a', 'q', 'n'),)
    
    pd.edges = [e for e in pd._distill() if e.length() < 1]

    
    IC_coords =  {'a':(0 , 1 , 𝛟 , 𝛟**2),
                  'b':(1 , 0 , 𝛟**2 , 𝛟),
                  'c':(𝛟 , 𝛟**2 , 0 , 1),
                  'd':(𝛟**2 , 𝛟, 1 , 0 ),
                  'e':(1 , 𝛟 , 0 , 𝛟**2),
                  'f':(0, 𝛟**2 , 1 , 𝛟 ),
                  'g':(𝛟**2 , 0 , 𝛟 , 1),
                  'h':(𝛟 , 1 , 𝛟**2 , 0),
                  'i':(𝛟 , 0 , 1 , 𝛟**2),
                  'j':(𝛟**2 , 1 , 0 , 𝛟),
                  'k':(0 , 𝛟 , 𝛟**2 , 1),
                  'l':(1 , 𝛟**2 , 𝛟 , 0)}
    
    vertexes = {}
    for k, v in IC_coords.items():
        vertexes[k] = Qvector(v)
        
    class NewIcosa(Icosahedron):
        pass
    
    magenta = "rgb <{}, {}, {}>".format(1, 0, 1)    
    ic = NewIcosa()
    ic.edge_radius = 0.03
    ic.edge_color  = magenta
    ic.vert_color  = magenta
    
    ic.vertexes = vertexes    
    ic.faces = (('a', 'e', 'i'),
                ('b', 'g', 'i'),
                ('b', 'a', 'k'),
                ('b', 'a', 'i'),
                ('j', 'e', 'i'),
                ('j', 'g', 'i'),
                ('f', 'a', 'e'),
                ('f', 'l', 'k'),
                ('f', 'a', 'k'),
                ('h', 'b', 'g'),
                ('h', 'l', 'k'),
                ('h', 'b', 'k'),
                ('c', 'j', 'e'),
                ('c', 'f', 'l'),
                ('c', 'f', 'e'),
                ('d', 'j', 'g'),
                ('d', 'h', 'l'),
                ('d', 'h', 'g'),
                ('d', 'c', 'l'),
                ('d', 'c', 'j'))
        
    ic.edges = ic._distill()
    
    # write out
    with open("pd.pov", "w") as T:
        T.write(pov_header)   

        draw_poly(pd, T)
        draw_poly(ic, T)

def test15():
    # volume 60 RT with volume 24 cube

    super_rt = RT()
    cu = Cube() * 2
    rt_e     = RT() * (1/PHI) # hug ball
    
    E2T   = (Rational(1,24) / E().ivm_volume()).simplify()
    h     = (E2T ** Rational(1,3))
    rt_t  = rt_e * h
    rt_k  = rt_t * Rational(3,2)**(1/3)
    superduper_rt = rt_k * 2
    
    print("rt_t         :", rt_t.volume.evalf())
    print("rt_e         :", rt_e.volume.evalf())
    print("rt_k         :", rt_k.volume.evalf())
    print("super_rt     :", super_rt.volume.evalf()) 
    print("superduper_rt:", superduper_rt.volume.evalf())
    
    # write out
    with open("SuperDuperRT.pov", "w") as T:
        T.write(pov_header)   

        draw_poly(superduper_rt, T)
        draw_poly(rt_k, T)
        draw_poly(cu, T) 
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

def test16():
    # two frame GIF showing RT_E vs RT_T

    pink    =  "rgb <{}, {}, {}>".format(1, 105/255, 180/255)
    
    rt_e     = RT() * (1/PHI) # hug ball
    rt_e.face_color = pink
    
    E2T   = (Rational(1,24) / E().ivm_volume()).simplify()
    h     = (E2T ** Rational(1,3))
    
    rt_t  = rt_e * h
    rt_t.face_color = pink
   
    rt_k  = rt_t * Rational(3,2)**(1/3)
    rt_k.edge_color = pink
    rt_k.edge_radius = 0.01

    rd = RD() 
    rd.edge_radius = 0.01 
    
    cu = Cube()
    cu.edge_radius = 0.01     
    
    # write out
    
    with open("T_vs_E_00.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3)

        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

    with open("T_vs_E_01.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3)
        
        draw_poly(rt_e, T, f=True, e=False, v=False)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

    with open("T_vs_E_02.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3)
        
        draw_poly(rt_t, T, f=True, e=False, v=False)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

    with open("T_vs_E_03.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3)
        
        draw_poly(rt_k, T, f=False, e=True, v=False)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)
                                
    with open("T_vs_E_04.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3)
        
        draw_poly(rt_k, T, f=False, e=True,  v=False)
        draw_poly(rd,   T, f=True,  e=False, v=False)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)
                
    with open("T_vs_E_05.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3)
        
        draw_poly(rt_k, T, f=False, e=True,  v=False)
        draw_poly(cu,   T, f=True,  e=False, v=False)
        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)

def test17():
    # RT_E expanded by rt2 -> faces flush with 2F vol 24 cube
    
    pink     = "rgb <{}, {}, {}>".format(1, 105/255, 180/255)
    
    rt_e     = RT() * (1/PHI) # hug ball
    rt_flush = rt_e * rt2(2)
    rt_flush.radius_color = "rgb <0, 1, 0>"
    rt_flush.edge_radius = 0.01

    E2T   = (Rational(1,24) / E().ivm_volume()).simplify()
    h     = (E2T ** Rational(1,3))
    
    rt_t  = rt_e * h
   
    rt_k  = rt_t * Rational(3,2)**(1/3)
    rt_k.edge_color = "rgb <0, 0, 1>"
    rt_k.edge_radius = 0.01

    cu = Cube()
        
    cu24 = Cube() * 2
    cu24.edge_radius = 0.01
    cu24.edge_color = pink             

    with open("rt_flush.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3)

        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)
        draw_poly(cu,   T, f=True,  e=False, v=False)
        draw_poly(rt_k, T, f=False, e=True,  v=False)        
        draw_poly(rt_flush, T, f=False, e=True,  v=False)
        draw_poly(cu24,   T, f=False,  e=True, v=False)

def test18():
    # 12 volume 3 cubes around 1, with RT 7.5 in each
    
    from flextegrity import O,P,Q,R,S,T,U,V,W,X,Y,Z
    
    # pink     = "rgb <{}, {}, {}>".format(1, 105/255, 180/255)
    
    rt_e     = RT() * (1/PHI) # hug ball
    rt_flush = rt_e * rt2(2)
    rt_flush.radius_color = "rgb <0, 1, 0>"
    rt_flush.edge_radius = 0.01

    E2T   = (Rational(1,24) / E().ivm_volume()).simplify()
    h     = (E2T ** Rational(1,3))
    
    rt_t  = rt_e * h
   
    rt_k  = rt_t * Rational(3,2)**(1/3)
    rt_k.edge_color = "rgb <0, 0, 1>"
    rt_k.edge_radius = 0.01

    cu = Cube()
    cu.edge_radius = 0.01
    
    cuO = cu + O
    cuP = cu + P
    cuQ = cu + Q 
    cuR = cu + R
    cuS = cu + S
    cuT = cu + T 
    cuU = cu + U
    cuV = cu + V
    cuW = cu + W
    cuX = cu + X
    cuY = cu + Y       
    cuZ = cu + Z            

    with open("IVM_cubes_01.pov", "w") as T:
        T.write(pov_header)   

        draw_vert(ORIGIN, "T_Stone18", half, T, texture=True)
        
        for shape in (cu, cuO, cuP, cuQ, cuR, cuS, cuT, cuU, cuV, cuW, cuX, cuY, cuZ):
            shape.edge_radius = 0.01
            draw_poly(shape, T, f=False,  e=True, v=False)       

    with open("IVM_cubes_02.pov", "w") as T:
        T.write(pov_header)   

        draw_poly(rt_k, T, f=False, e=True,  v=False)
        
        for shape in (cu, cuO, cuP, cuQ, cuR, cuS, cuT, cuU, cuV, cuW, cuX, cuY, cuZ):
            draw_poly(shape, T, f=False,  e=True, v=False)       

def test19():
    """Three concentric RTs:  RT_E, RT_T, RT_X"""

    pink    = "rgb <{}, {}, {}>".format(1, 105/255, 180/255)
    orange  = "rgb <{}, {}, {}>".format(1, 128/255, 0)
    magenta = "rgb <{}, {}, {}>".format(1, 0, 1)
    
    rt   = RT() # an RT is born, now lets rescale its edges...
    rt_e = rt * (1/PHI)  # unit radius, hugs IVM ball
    rt_t = rt_e * Rational(2,3)**Rational(1,3) * (PHI/rt2(2)) # volume 5
    rt_x = rt_t * half ** Rational(1,3) # volume 2.5

    cu = Cube() # volume 3 (default green)
    co = Cuboctahedron() * Rational(1,2) # volume 2.5 (default yellow)
    
    for shape in rt_e, rt_t, rt_x, cu, co: # thin wires
        shape.edge_radius = 0.01
        
    rt_e.edge_color = orange
    rt_t.edge_color = magenta
    rt_x.edge_color = pink
        
    with open("RTs_vista.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3) # camera position
        
        # show wireframes only
        draw_poly(rt_e, T, f=False, e=True,  v=False)
        draw_poly(rt_t, T, f=False, e=True,  v=False)
        draw_poly(rt_x, T, f=False, e=True,  v=False)
        draw_poly(cu,   T, f=False, e=True,  v=False)
        draw_poly(co,   T, f=False, e=True,  v=False)

def test20():
    """Three concentric RTs:  RT_E, RT_T, RT_X"""

    pink    = "rgb <{}, {}, {}>".format(1, 105/255, 180/255)
   
    rt   = RT() # an RT is born, now lets rescale its edges...
    rt_e = rt * (1/PHI)  # unit radius, hugs IVM ball
    rt_t = rt_e * Rational(2,3)**Rational(1,3) * (PHI/rt2(2)) # volume 5
    rt_k = rt_t * Rational(3,2) ** Rational(1,3) # volume 7.5
    rt_x = rt_t * half ** Rational(1,3) # volume 2.5
    
    cu = Cube() # volume 3 (default green)
    co = Cuboctahedron() * Rational(1,2) # volume 2.5 (default yellow)
    
    for shape in rt_k, rt_x, cu, co: # thin wires
        shape.edge_radius = 0.01
        
    rt_k.edge_color = pink
        
    with open("RTs_vista.pov", "w") as T:
        T.write(pov_header)   
        T.write(CLOSEUP3) # camera position
        
        # show wireframes only except show faces for rt_x
        draw_poly(rt_k, T, f=False, e=True,  v=False)
        draw_poly(rt_x, T, f=True,  e=True,  v=False)
        draw_poly(cu,   T, f=False, e=True,  v=False)
        draw_poly(co,   T, f=False, e=True,  v=False)

def test21():
    """
    The RTs in our subway map: 
    RT_60   {rt_60}
    RT_FF   {rt_ff}
    RT_E3   {rt_e3}
    RT_E    {rt_e}
    RT_T    {rt_t}
    RT_IW   {rt_iw}
    RT_CO_R {rt_co_r} 

    Markers:

    VE_R    {co_r}        
    Cube_3  {cube_3} (DuoTet)
    VE_D    {co_d}
    Cube_24 {cube_24}
    """
    
    rt_E3   = RT()             # a SuperRT is born...
    rt_E    = rt_E3 * (1/PHI)  
    rt_R    = RT()  * half
    
    rt_IW   = rt_R  * sfactor
    rt_T    = rt_E  * (2 * third) ** third * (PHI/rt2(2)) # volume 5
    rt_K    = rt_T  * (3 * half)  ** third # volume 7.5
    rt_FF   = rt_IW * PHI  
    rt_60   = rt_FF * PHI 
    
    cube_3  = Cube() 
    co_D    = Cuboctahedron() 
    co_R    = co_D * half
    cube_24 = Cube() * 2
    
    print(
    f"""
    The RTs in our subway map: 
        
    RT_60   {rt_60.volume.evalf():20,f}  {rt_60.volume}
    RT_E3   {rt_E3.volume.evalf():20,f}  {rt_E3.volume}
    RT_FF   {rt_FF.volume.evalf():20,f}  {rt_FF.volume}
    RT_K    {rt_K.volume.evalf() :20,f}  {rt_K.volume}
    RT_E    {rt_E.volume.evalf() :20,f}  {rt_E.volume}
    RT_T    {rt_T.volume.evalf() :20,f}  {rt_T.volume}
    RT_IW   {rt_IW.volume.evalf():20,f}  {rt_IW.volume}
    RT_R    {rt_R.volume.evalf() :20,f}  {rt_R.volume} 

    VE and Cube grid markers:

    VE_R    {co_R.volume}        
    cube_3  {cube_3.volume} (DuoTet)
    VE_D    {co_D.volume}
    cube_24 {cube_24.volume}
    """
    )

def test22():
    import pandas as pd
    
    rt_e3 = RT()
    rt_e3_verts = [(k, (v.a, v.b, v.c, v.d)) 
                   for (k, v) in rt_e3.vertexes.items()]
    
    dfalg = pd.DataFrame(columns=['Vert', 'a', 'b', 'c', 'd']) # empty
    dfdec = pd.DataFrame(columns=['Vert', 'a', 'b', 'c', 'd']) # empty

    for label,(a,b,c,d) in rt_e3_verts:
        av   = a if type(a)==int else a.evalf()
        bv   = b if type(b)==int else b.evalf()
        cv   = c if type(c)==int else c.evalf()
        dv   = d if type(d)==int else d.evalf()
        df2 = pd.DataFrame([{"Vert":label, "a":av, "b":bv, "c":cv, "d":dv}])
        dfdec = pd.concat([dfdec, df2])
    
    ϕ = Symbol('ϕ')
    for label,(a,b,c,d) in rt_e3_verts:
        a   = a if type(a)==int else simplify(a.subs(PHI, ϕ))
        b   = b if type(b)==int else simplify(b.subs(PHI, ϕ))
        c   = c if type(c)==int else simplify(c.subs(PHI, ϕ))
        d   = d if type(d)==int else simplify(d.subs(PHI, ϕ))
        df2 = pd.DataFrame([{"Vert":label, "a":a, "b":b, "c":c, "d":d}])
        dfalg = pd.concat([dfalg, df2])
    
    def simplifications():
        nonlocal dfalg
        
        expr = dfalg[dfalg.Vert=='osw'].a.values[0]
        newexpr = rt2(2)*ϕ/2
        print(f"{expr} --> {newexpr}")
        dfalg = dfalg.replace(expr, newexpr)
        
        expr = dfalg[dfalg.Vert=='osz'].d.values[0]
        newexpr = rt2(2)/(2*ϕ)
        print(f"{expr} --> {newexpr}")
        dfalg = dfalg.replace(expr, newexpr)    
    
        expr = dfalg[dfalg.Vert == 'pyz'].d.values[0]
        newexpr = rt2(2)*ϕ/2
        print(f"{expr} --> {newexpr}")
        dfalg = dfalg.replace(expr, newexpr)
    
        expr = dfalg[dfalg.Vert == 'tyz'].d.values[0]
        newexpr = rt2(10)/2
        print(f"{expr} --> {newexpr}")
        dfalg = dfalg.replace(expr, newexpr)
    
        expr = dfalg[dfalg.Vert == 'stz'].d.values[0]
        newexpr = rt2(2)
        print(f"{expr} --> {newexpr}")
        dfalg = dfalg.replace(expr, newexpr)
    
        expr = rt2(2)*(ϕ + 1)/2
        newexpr = rt2(2)*ϕ**2/2
        print(f"{expr} --> {newexpr}")
        dfalg = dfalg.replace(expr, newexpr)        
        
    dfalg = dfalg.reset_index(drop=True)
    dfdec = dfdec.reset_index(drop=True)
        
    return dfalg, dfdec
    
if __name__ == "__main__":
    RT_alg, RT_dec = test22()
          


          