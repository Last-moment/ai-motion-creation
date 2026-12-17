"""Measure the last-to-first jump against ordinary frame steps. Requires FFmpeg."""
import argparse
import json
import math
import statistics
import subprocess
from pathlib import Path


def distance(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def measure(video, ffmpeg):
    width, height = 64, 36
    frame_size = width * height * 3
    command = [ffmpeg, "-nostdin", "-v", "error", "-i", str(video),
               "-map", "0:v:0", "-an", "-vf", f"scale={width}:{height}",
               "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    changes = []
    with subprocess.Popen(command, stdout=subprocess.PIPE) as decoder:
        first = previous = decoder.stdout.read(frame_size)
        if len(first) != frame_size:
            raise ValueError("No complete video frame was decoded")
        while current := decoder.stdout.read(frame_size):
            if len(current) != frame_size:
                raise ValueError("Incomplete raw video frame")
            changes.append(distance(previous, current))
            previous = current
        if decoder.wait():
            raise ValueError("FFmpeg reported a decoding error")
    if not changes:
        raise ValueError("At least two frames are required")
    ordered = sorted(changes)
    return {"frames": len(changes) + 1, "scale": [width, height], "range": [0, 255],
            "seam_mae": round(distance(previous, first), 4),
            "adjacent_median": round(statistics.median(changes), 4),
            "adjacent_p95": round(ordered[math.ceil(0.95 * len(ordered)) - 1], 4),
            "adjacent_max": round(ordered[-1], 4)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--ffmpeg", default="ffmpeg", help="FFmpeg executable or full path")
    args = parser.parse_args()
    print(json.dumps(measure(args.video, args.ffmpeg), indent=2))
