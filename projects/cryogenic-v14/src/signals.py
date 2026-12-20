"""Index 60 3D vertices and 32 log-spaced spectral bands on the original 30 Hz edit clock."""

import numpy as np
import pathlib, sys, subprocess, ctypes as ct, hashlib, csv, json
from score import P, rows
from camera import path


def capture():
    dest = P / "src/libpins.so"
    subprocess.run(
        [
            "g++",
            "-std=gnu++17",
            "-shared",
            "-fPIC",
            "-ffast-math",
            "-O3",
            "-march=native",
            str(P / "src/anchors.cpp"),
            "-o",
            str(dest),
        ],
        check=True,
    )
    dll = ct.CDLL(str(dest))
    pins = dll.pins
    pins.argtypes = [ct.c_void_p] + [ct.c_float] * 9
    pins.restype = None

    def grab(state):
        a = np.zeros((60, 3), np.float32)
        pins(a.ctypes.data, *state[:9])
        assert np.isfinite(a).all() and np.min(a[:, 2]) > 0.01
        return np.round(a.astype(float), 3).tolist()

    d = {
        i: grab(path(i))
        for i in range(900)
        if (41 <= i < 44 or (path(i)[2] > 0 and path(i)[10] == -1))
    }
    (P / "edit/vertices.json").write_text(json.dumps(d, separators=(",", ":")))
    print("vertices", len(d), np.array(list(d.values())).shape)



if __name__=="__main__":capture()
