"""Pack the three production ranges from a full lossless paper trial.
Usage  python paper_cut.py original-D.mp4 print-E.mp4 --master PRINT.mkv
"""
from pathlib import Path
import argparse
import lightcut
ORIGINAL='fd3bef97b750f995847da0e4bf2308ee64e2044e66f36efce5aa040d272a4fa6'
GATES=[(228,448),(527,615),(1070,1128)]
def make(baseline,target,master,rate=8000):
    if not baseline.is_file()or lightcut.sha(baseline)!=ORIGINAL:
        raise ValueError('Select the unmodified IRIS VII-R3D 1080p, 8 Mb/s MP4.')
    if baseline.resolve()==target.resolve()or master.resolve()==target.resolve():raise ValueError('Choose a new destination.')
    if target.exists():raise FileExistsError(target)
    old=lightcut.R3,lightcut.RANGES
    try:
        lightcut.R3,lightcut.RANGES=ORIGINAL,GATES
        lightcut.make(baseline.resolve(),target.resolve(),master.resolve(),rate)
    finally:lightcut.R3,lightcut.RANGES=old
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('baseline',type=Path);p.add_argument('target',type=Path)
    p.add_argument('--master',type=Path,required=True)
    p.add_argument('--rate',type=int,default=8000)
    a=p.parse_args();make(a.baseline,a.target,a.master,a.rate)
