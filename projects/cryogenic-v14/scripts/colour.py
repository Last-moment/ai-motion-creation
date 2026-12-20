"""Explicit AVC VUI + MP4 colr for encoders that discard transfer tags. Verify decoded pixels."""

import os, sys, subprocess as sp, json, hashlib, tempfile
from pathlib import Path as D
from timeline import COUNT
from score import P


def run(*args):
    return sp.check_output(list(map(str, args)))


def check(file):
    return json.loads(
        run(
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=duration,nb_frames,color_space,color_range,color_primaries,color_transfer",
            "-of",
            "json",
            file,
        )
    )["streams"][0]


def dig(file):
    return (
        run(
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "3",
            "-i",
            file,
            "-map",
            "0:v:0",
            "-vcodec",
            "rawvideo",
            "-pix_fmt",
            "yuv420p",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        )
        .decode()
        .strip()
    )


def remux(fn, tmp):
    import shutil

    a = check(fn)
    dest = tmp / ("tagged-" + fn.name)
    if (
        a.get("color_transfer") == "bt709"
        and a.get("color_primaries") == "bt709"
        and a.get("color_space") == "bt709"
    ):
        print(fn.name, "VUI present", flush=True)
        return dict(vui=a)
    bsf = "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0"
    run(
        "ffmpeg",
        "-v",
        "error",
        "-nostdin",
        "-xerror",
        "-n",
        "-i",
        fn,
        "-map",
        "0:v:0",
        "-map",
        "0:a:0?",
        "-c",
        "copy",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-bsf:v",
        bsf,
        "-movflags",
        "+faststart+write_colr",
        "-movie_timescale",
        "48000",
        dest,
    )
    b = check(dest)
    assert (
        b["color_range"] == "tv"
        and int(b["nb_frames"]) == COUNT
        and b["color_transfer"] == b["color_primaries"] == b["color_space"] == "bt709"
    )
    newHash = dig(dest)
    oldHash = dig(fn)
    assert newHash == oldHash
    tr = fn.with_suffix(".tag.mp4")
    shutil.copyfile(dest, tr)
    assert dest.stat().st_size == tr.stat().st_size
    tr.replace(fn)
    print(fn.name, b, oldHash, flush=True)
    return dict(stream=b, before_yuv=oldHash, after_yuv=newHash)


if __name__ == "__main__":
    out = P / "Diagnostics/colour.json"
    data = json.loads(out.read_text()) if out.exists() else {}
    with tempfile.TemporaryDirectory(prefix="film9-") as folder:
        for name in ["film.mp4", "Cryogenic_sync.mp4"]:
            file = P / "output" / name
            if not file.exists():
                continue
            res = remux(file, D(folder))
            fingerprint = hashlib.sha256(file.read_bytes()).hexdigest()
            if (
                "vui" not in res
                or not data.get(name)
                or data[name].get("sha256") != fingerprint
            ):
                res["sha256"] = fingerprint
                data[name] = res
    out.write_text(json.dumps(data, indent=2))
