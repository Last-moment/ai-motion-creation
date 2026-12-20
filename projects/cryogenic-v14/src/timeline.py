"""One coordinate system for the V14 export. Rig samples stay on the V08 clock."""

FPS = 30
SONG_ZERO = 67
START, STOP = 26, 900
COUNT = STOP - START
DURATION = COUNT / FPS
SONG_IN = SONG_ZERO + START / FPS
SONG_OUT = SONG_ZERO + STOP / FPS
START_SAMPLE = SONG_ZERO * 44100 + START * 1470
END_SAMPLE = SONG_ZERO * 44100 + STOP * 1470
DELIVERY_SAMPLES = COUNT * 1600


def local(frame):
    return min(COUNT, max(0, frame - START))


def seconds(frame):
    return (frame - START) / FPS
