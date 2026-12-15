"""Optional local music for IRIS. No network, no project-relative music search."""
from __future__ import annotations

from contextlib import contextmanager
from fractions import Fraction
import math
import os
from pathlib import Path
import subprocess
import tempfile

KEY = "IRIS_R13_LOCAL_CUT"
RATE = 44100
SECONDS = 39
START = 162


def clip_path() -> Path | None:
    value = os.environ.get(KEY)
    if not value:
        return None
    path = Path(value).resolve(strict=True)
    if not path.is_file():
        raise FileNotFoundError(path)
    return path


def audio_input():
    path = clip_path()
    return ["-i", str(path)] if path else []


def prepare(source: Path, offset: float, destination: Path):
    """Read only the 39-second region. Preserve the native PCM16 stereo cut."""
    import soundfile as sf
    if not math.isfinite(offset) or offset < 0:
        raise ValueError("Offset must be a finite non-negative number in seconds.")
    with sf.SoundFile(source) as track:
        rate = track.samplerate
        first = round(offset * rate)
        count = rate * SECONDS
        if first + count > len(track):
            raise ValueError("Need 39 s from --offset. For a prepared 39 s clip use --offset 0.")
        if track.channels not in (1, 2):
            raise ValueError("Supply mono or stereo PCM audio.")
        exact = track.subtype == "PCM_16" and track.channels == 2 and rate == RATE
        track.seek(first)
        pcm = track.read(count, dtype="int16" if exact else "float64", always_2d=True)
    if len(pcm) != count:
        raise ValueError("Incomplete audio region.")
    if not exact:
        import numpy as np
        if rate != RATE:
            from scipy.signal import resample_poly
            g = math.gcd(rate, RATE)
            pcm = resample_poly(pcm, RATE // g, rate // g, axis=0)
        if pcm.shape[1] == 1:
            pcm = np.repeat(pcm, 2, axis=1)
        if not np.isfinite(pcm).all():
            raise ValueError("Invalid audio samples.")
        pcm = np.clip(np.rint(pcm * 32768), -32768, 32767).astype(np.int16)
    if pcm.shape != (SECONDS * RATE, 2):
        raise ValueError("Unexpected audio duration.")
    sf.write(destination, pcm, RATE, subtype="PCM_16")


@contextmanager
def local_music(source, offset=START):
    # A previous run or an existing audio/ directory never opts a public build into sound.
    old = os.environ.pop(KEY, None)
    try:
        if source is None:
            yield
        else:
            with tempfile.TemporaryDirectory(prefix="iris-sound-") as job:
                cut = Path(job) / "local.flac"
                prepare(source.resolve(strict=True), offset, cut)
                os.environ[KEY] = str(cut)
                yield
    finally:
        os.environ.pop(KEY, None)
        if old is not None:
            os.environ[KEY] = old


def inspect_video(path):
    """Check presentation times and the payload of each compressed sample."""
    import av
    import hashlib
    h = hashlib.sha256()
    with av.open(str(path)) as f:
        if len(f.streams.video) != 1:
            raise ValueError("Expected one picture stream.")
        v = f.streams.video[0]
        if ((v.width, v.height, v.codec_context.name, v.average_rate) != (1920, 1080, "h264", 30)
            or v.frames != 1161 or v.duration * v.time_base != Fraction(387, 10)):
            raise ValueError("Use the R13 1080p30 distribution video, already trimmed to 38.700 s.")
        frames = []
        for packet in f.demux(v):
            if packet.size:
                frames.append(packet.pts * packet.time_base)
                h.update(packet.size.to_bytes(8, "big"))
                h.update(bytes(packet))
        if sorted(frames) != [Fraction(i, 30) for i in range(1161)]:
            raise ValueError("Missing or retimed video samples.")
        return h.hexdigest()


def dub(video: Path, target: Path):
    """Attach an optional soundtrack to a local, already trimmed R13 copy."""
    from finish import FF, META, TRIM_A
    video = video.resolve(strict=True)
    if video == target.resolve():
        raise ValueError("Choose a different destination from the source.")
    if not clip_path():
        raise ValueError("Select --music to dub the screening copy.")
    signature = inspect_video(video)
    target.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=target.parent, prefix="iris-dub-") as folder:
        temp = Path(folder) / "mux.mp4"
        subprocess.run([
            FF, "-nostdin", "-hide_banner", "-v", "error",
            "-i", str(video), *audio_input(), "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy", "-map_metadata", "-1", "-map_chapters", "-1",
            "-af", TRIM_A + "volume=-4.75dB", "-c:a", "aac", "-ar", "44100",
            "-b:a", "256k", *META, "-movflags", "+faststart",
            "-video_track_timescale", "60000", str(temp),
        ], check=True)
        if inspect_video(temp) != signature:
            raise RuntimeError("Video samples changed during mux.")
        import av
        with av.open(str(temp)) as mux:
            a = mux.streams.audio[0]
            if a.duration * a.time_base != Fraction(387, 10) or a.start_time != 0:
                raise RuntimeError("Unexpected AAC edit list.")
        os.replace(temp, target)
    print("1161 original picture packets, 38.700 s, local audio:", target, flush=True)
