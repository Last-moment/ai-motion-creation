"""Measured envelopes are indexed by the film clock, not by elapsed bars."""

from score import P
import json

signal = json.loads((P / "edit/response.json").read_text())
LO, MID, HI, LV = (signal[k] for k in ("low", "mid", "high", "rms"))


def pulse(n):
    return LO[n]
