"""Both external clocks are preserved in integer milliseconds. Frames are relative to the edit."""

import json, csv, pathlib
from timeline import local, SONG_IN, SONG_OUT, COUNT

P = pathlib.Path(__file__).resolve().parents[1]
T0, END, FPS = 67000, 97000, 30


def fr(ms):
    return max(0, min(900, ((ms - T0) * FPS + 500) // 1000))


def stamp(ms, ss=False):
    m, s = divmod(ms, 60000)
    return (
        f"{m:02d}:{s // 1000:02d}.{s % 1000:03d}"
        if not ss
        else f"00:{m:02d}:{s // 1000:02d},{s % 1000:03d}"
    )


def rows():
    return json.loads((P / "edit/cues.json").read_text())


def export():
    data = rows()
    for r in data:
        for field in ["in", "out", "anticipate"]:
            r[field] = local(r[field])
    (P / "edit/cues_v14.json").write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    )
    t0 = SONG_IN * 1000
    with (P / "edit/Cryogenic.csv").open("w", encoding="utf-8-sig", newline="") as out:
        w = csv.writer(out)
        w.writerow(
            [
                "镜号",
                "语言",
                "原文（相交行）",
                "中文意译",
                "LRCLIB 原曲",
                "Shazam 原曲",
                "差值 ms (S−L)",
                "图形入点 / 帧",
                "主字入点 / 帧",
                "主字出点 / 帧（不含）",
                "主字片内起点",
                "主字片内终点",
                "画面与动作",
                "备注",
            ]
        )
        for r in data:
            w.writerow(
                [
                    r["id"],
                    r["lang"],
                    r["line"],
                    r["zh"],
                    stamp(r["lrclib"]),
                    stamp(r["shazam"]),
                    r["shazam"] - r["lrclib"],
                    r["anticipate"],
                    r["in"],
                    r["out"],
                    stamp(round(r["in"] * 1000 / FPS)),
                    stamp(round(r["out"] * 1000 / FPS)),
                    r["motion"],
                    r["note"],
                ]
            )
    for name, key, field in [
        ("VO", "voice_ms", "line"),
        ("ZH", "voice_ms", "zh"),
        ("LRCLIB", "lrclib", "line"),
    ]:
        with (P / f"edit/{name}.srt").open("w", encoding="utf-8") as f:
            for j, r in enumerate(data):
                a = max(0, round(r[key] - t0))
                b = round(
                    (data[j + 1][key] if j + 1 < len(data) else SONG_OUT * 1000) - t0
                )
                f.write(
                    f"{j + 1}\n{stamp(a, True)} --> {stamp(b, True)}\n{r[field]}\n\n"
                )
    assert sum(r["out"] - r["in"] for r in data) == COUNT


if __name__ == "__main__":
    export()
