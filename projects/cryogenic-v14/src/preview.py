"""Stream inspection for the V14 two-pass encoder in scripts/encodes.py."""
import json, subprocess

def probe(movie):
    info = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "stream=codec_type,codec_name,width,height,bit_rate,duration,nb_frames,pix_fmt:format=size,duration,bit_rate",
                "-of",
                "json",
                str(movie),
            ]
        )
    )
    v = next(x for x in info["streams"] if x["codec_type"] == "video")
    a = next(x for x in info["streams"] if x["codec_type"] == "audio")
    return v, a, info["format"]


def rate_check(movie):
    # Check all complete one-second windows, evaluated at each video frame.
    v, a, fmt = probe(movie)
    total = int(v["nb_frames"])
    window = round(total / float(v["duration"]))
    packets = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "packet=pts_time,size",
                "-of",
                "json",
                str(movie),
            ]
        )
    )["packets"]
    bits = [
        int(p["size"]) * 8 for p in sorted(packets, key=lambda p: float(p["pts_time"]))
    ]
    maximum = max(sum(bits[i : i + window]) for i in range(len(bits) - window + 1))
    return int(v["bit_rate"]), maximum
