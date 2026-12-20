"""Render frame numbers on the playback clock. Use a fresh output directory for experiments."""
from pathlib import Path
import argparse,os
import film as g
import cv2 as cv
ap=argparse.ArgumentParser()
ap.add_argument('frames',nargs='*',type=int,default=[3,26,82,135,207,259,333,390,453,532,578,688,785])
ap.add_argument('--width',type=int,default=960)
ap.add_argument('--dest',type=Path,default=g.P/'output/Samples')
a=ap.parse_args()
if not (320<=a.width<=3840 and a.width%16==0 and all(0<=i<874 for i in a.frames)):ap.error('Use a width divisible by 16 in [320,3840] and frame indices in [0,873].')
a.dest.mkdir(exist_ok=True,parents=True)
for f in a.frames:
 p=a.dest/('F%03d.png'%f)
 pix=g.filmframe(f+26,a.width,2 if a.width>=1920 else 1)
 if not cv.imwrite(str(p),pix):raise OSError(p)
 print(p.name,flush=True)
