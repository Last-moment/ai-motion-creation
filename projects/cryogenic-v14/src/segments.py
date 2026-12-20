"""Resumable, frame-exact, crash-safe picture master. Supports restarting a fixed 45-frame section."""

import hashlib, subprocess, os, time, multiprocessing as mp, json
from film import P, filmframe
from timeline import START, STOP, COUNT


def batch(n):
    return filmframe(n).tobytes()


def decode(p, n):
    v = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=nb_frames,width,height,avg_frame_rate",
            "-of",
            "json",
            str(p),
        ]
    )
    s = json.loads(v)["streams"][0]
    assert (s["width"], s["height"], s["avg_frame_rate"], int(s["nb_frames"])) == (
        1920,
        1080,
        "30/1",
        n,
    )
    subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-xerror",
            "-v",
            "error",
            "-threads",
            "1",
            "-i",
            str(p),
            "-an",
            "-f",
            "null",
            "-",
        ],
        check=True,
    )


def digest():
    h = hashlib.sha256()
    for d in ("src", "art", "edit"):
        for f in sorted((P / d).rglob("*")):
            if f.suffix in (
                ".py",
                ".cpp",
                ".h",
                ".png",
                ".json",
                ".ttf",
                ".otf",
            ) and not f.stem.startswith(
                (
                    "validation",
                    "parallel",
                    "Cryogenic",
                    "qa",
                    "review",
                    "laboratory",
                    "summary",
                    "pack",
                    "proof",
                    "checks",
                    "timings",
                    "contact",
                    "aurora",
                    "frames",
                    "render",
                    "study",
                    "kit",
                    "analysis",
                    "site",
                    "plates",
                )
            ):
                h.update(f.read_bytes())
    for var in (
        "CRYO_FOIL",
        "CRYO_RIME",
        "CRYO_ORBITS",
        "CRYO_FUI",
        "CRYO_FX",
        "CRYO_LENS",
        "CRYO_REFRACT",
        "CRYO_PLANES",
        "CRYO_GLASS",
        "CRYO_STOCK",
        "CRYO_FINISH",
        "CRYO_LIGHT",
        "CRYO_FINAL",
    ):
        h.update(
            os.getenv(var, "cathedral" if var == "CRYO_FINAL" else "1").encode("ascii")
        )
    return h.hexdigest()[:16]


def run(target=None):
    target = target or P / "output" / "picture.mp4"
    target.parent.mkdir(exist_ok=True)
    tmp = P / ".cache" / "encoded" / digest()
    tmp.mkdir(exist_ok=True, parents=True)
    t0 = time.monotonic()
    print(f"Key {tmp.name}", flush=True)
    locations = []
    with mp.Pool(int(os.getenv("WORKERS", 3))) as pool:
        for first in range(START, STOP, 45):
            count = min(STOP - first, 45)
            dest = tmp / f"s{first:04d}.mp4"
            locations.append(dest.name)
            if dest.exists():
                decode(dest, count)
                print("verified", dest.name, flush=True)
                continue
            tmpfile = tmp / "work.mp4"
            cmd = [
                "ffmpeg",
                "-nostdin",
                "-v",
                "error",
                "-y",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "bgra",
                "-s",
                "1920x1080",
                "-r",
                "30",
                "-i",
                "pipe:0",
                "-an",
                "-vf",
                "scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p",
                "-c:v",
                "libx264",
                "-colorspace",
                "bt709",
                "-color_trc",
                "bt709",
                "-color_primaries",
                "bt709",
                "-preset",
                "fast",
                "-threads",
                "3",
                "-crf",
                "14",
                "-g",
                "45",
                "-movflags",
                "+faststart",
                str(tmpfile),
            ]
            with subprocess.Popen(cmd, stdin=subprocess.PIPE) as enc:
                for k in range(first, first + count, 15):
                    for raw in pool.imap(batch, range(k, min(k + 15, first + count))):
                        enc.stdin.write(raw)
                enc.stdin.close()
                assert enc.wait() == 0
            decode(tmpfile, count)
            tmpfile.replace(dest)
            print(
                "ready",
                first + count,
                "elapsed",
                round(time.monotonic() - t0, 1),
                flush=True,
            )
    cmdfile = tmp / "concat.txt"
    cmdfile.write_text("".join(f"file '{p}'\n" for p in locations))
    p = tmp / "picture.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-nostdin",
            "-f",
            "concat",
            "-safe",
            "1",
            "-i",
            str(cmdfile),
            "-an",
            "-c",
            "copy",
            "-movflags",
            "+faststart",
            str(p),
        ],
        check=True,
    )
    decode(p, COUNT)
    p.replace(target)
    print("Ready", target, "elapsed", round(time.monotonic() - t0, 1), flush=True)


if __name__ == "__main__":
    run()
