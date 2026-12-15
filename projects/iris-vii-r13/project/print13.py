"""Reprint the entire picture at the R13 delivery bitrate."""
from pathlib import Path
import sys
from finish import transcode
if __name__=='__main__':
    transcode(Path(sys.argv[1]),Path(sys.argv[2]),rate=9000,gain=-4.75)
