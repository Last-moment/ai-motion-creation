import ctypes as ct, numpy as np, skia as sk, pathlib, subprocess, os

root = pathlib.Path(__file__).parent
file = root / "ice.cpp"
dll = root / "libice.so"
if (
    not dll.exists()
    or max(
        file.stat().st_mtime,
        (root / "sphere.h").stat().st_mtime,
        (root / "vault.h").stat().st_mtime,
        (root / "butterfly.h").stat().st_mtime,
    )
    > dll.stat().st_mtime
):
    subprocess.run(
        [
            "g++",
            "-std=gnu++17",
            "-shared",
            "-fPIC",
            "-ffast-math",
            "-O3",
            "-march=native",
            str(file),
            "-o",
            str(dll),
        ],
        check=True,
    )
lib = ct.CDLL(str(dll.resolve()))
draw = lib.render
draw.argtypes = [ct.c_void_p] + [ct.c_int] * 3 + [ct.c_float] * 12
draw.restype = None


def render(
    w,
    h,
    aa,
    x,
    y,
    r,
    rx,
    ry,
    rz,
    t,
    op=1.0,
    split=0.0,
    scatter=0.3,
    rings=1.0,
    pulse=0.3,
):
    buffer = np.empty((h, w, 4), dtype=np.uint8)
    draw(
        buffer.ctypes.data,
        w,
        h,
        aa,
        x,
        y,
        r,
        rx,
        ry,
        rz,
        t,
        op,
        split,
        scatter,
        rings,
        pulse,
    )
    return sk.Image.fromarray(
        buffer, colorType=sk.kRGBA_8888_ColorType, alphaType=sk.kPremul_AlphaType
    )
