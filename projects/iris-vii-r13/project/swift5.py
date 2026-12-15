"""Articulated engraving. Steering follows the rail, with two independent
wing joints. The contour, the hatch and their projected shadow share a mesh.
"""
from math import atan2,degrees,radians
from easel import shader,rgb,gl
from nulls import Link
from score import carry
from motion5 import FLIGHT,xy
SCALE=((90,840,27),(96,1039,41),(101,1226,28),(106,1308,6),
       (110,1313,-3),(116,1240,-20),(123,1112,-10),(131,1104,4))
PORT=((89,21,5),(95,54,2),(98,50,-5),(103,9,-7),(107,-9,-2),
      (112,-6,3),(118,31,8),(122,51,1),(128,14,-9),(133,-7,0))
STARBOARD=((89,26,5),(96,57,0),(102,26,-9),(108,-12,-2),
           (112,-10,3),(119,36,8),(123,46,-1),(130,2,-6),(134,-8,0))
def steering(t):
    x0,y0=xy(FLIGHT,t-1.75)
    x1,y1=xy(FLIGHT,t+1.05)
    return degrees(atan2(y1-y0,x1-x0))+25.6
def pose(x,y,t):
    return Link(x,y,steering(t),carry(t,SCALE))
def course(x,y,t):
    return pose(x,y,t).at(.437,-.205)
def joints(t):
    return tuple(map(radians,(carry(t,PORT),carry(t-1.83,PORT)*1.12-3,
                             carry(t,STARBOARD),carry(t-1.56,STARBOARD)*1.06-5)))
def draw(e,x,y,t,soot,ivory,green):
    if not hasattr(e,'swift_v'):
        z=e.gl.program(vertex_shader=shader('swift5.vert'),fragment_shader=shader('swift5.frag'))
        e.swift_v=z,e.gl.vertex_array(z,[])
        z['engraving']=0
        z['paper']=1
    e.reset()
    z,vao=e.swift_v
    e.texture('courier').use(0)
    e.texture('swiftpaper').use(1)
    z['joint']=joints(t)
    z['rim']=carry(t,((91,0.,0.),(96,.68,.095),(100,1.,0.),(104,.58,-.145),(110,0.,0.)))
    u=e.link.over(pose(x,y,t))
    z['body']=u.x,u.y,radians(u.r),u.s
    z['black']=rgb(soot)[:3]
    z['ivory']=rgb(ivory)[:3]
    z['ocean']=rgb(green)[:3]
    for j in (1.,0.):
        z['shadePass']=j
        vao.render(gl.TRIANGLES,vertices=6*60*52)
    e.reset()
