import math
import numpy as np
import cv2

_W, _H = 384, 216
_Y, _X = (np.indices((_H, _W), dtype=np.float32) + .5) * 5
_SPAN = (17, 31, 44, 66, 87, 48, 61, 124, 124, 72, 98, 94, 77)

def _s(x):
    x = np.clip(x, 0., 1.)
    return x*x*(3.-2.*x)

def _g(x):
    return np.exp(-x*x)

def _blur(x, sigma):
    return cv2.GaussianBlur(x, (0, 0), sigma, borderType=cv2.BORDER_REPLICATE)

def light(a, n, r, f, hot, aim):
    if r == 12 and n >= 857:
        return a.copy()
    h, w = a.shape[:2]
    lake, paper = r in (7, 8), r in (1, 2, 9, 10, 12)
    t, T = (n-387 if lake else f), _SPAN[r]
    p = min(1., max(0., t/T))
    phase, beat = 2*p-1, float(hot)
    ax, ay = map(float, aim)
    if r == 3: ax = 500.
    if r == 4: ax, ay = 935., 65.
    if lake: ax, ay = 1300., 660.
    if r == 9: ax, ay = 1120., 320.
    x, y = _X, _Y
    dx, dy = x-ax, y-ay
    d = cv2.magnitude(dx, dy)
    b, g, c, _ = cv2.split(cv2.resize(a, (_W, _H), interpolation=cv2.INTER_AREA).astype(np.float32))
    lum = .114*b + .587*g + .299*c
    key = .67*lum + .33*b
    soft = _blur(key, 3.2)
    skin = _s((c-b+3)/38)*_s((c-g+2)/24)*_s((lum-55)/85)
    ink = _s((cv2.dilate(lum, None)-cv2.erode(lum, None)-42)/135)
    mask = _s((255-np.minimum(np.minimum(b, g), c))/14)*_s((lum-3)/23)
    mask *= (1-.72*skin)*(1-.62*ink)
    gate = .12+.88*_g(d/480)
    if r == 3: mask *= .28+.72*_g(d/650)
    if r == 4: mask *= _s((x-388)/94)*_s((1532-x)/94)
    if r == 5: mask *= 1.38*_s((y-350)/28)*_s((718-y)/28)
    if lake: mask *= (.32+.68*_s((x-430)/600))*(1-.48*_g(dx/103)*_g((dy+184)/215))
    if r == 9:
        mask *= .09+.91*_s((650-y)/218)
        gate = np.maximum(gate, .95*_g((x-365)/255)*_g((y-230)/200))
    if r == 11: mask *= .12+.88*_s((x-490)/620)
    if r == 12: mask *= (.10+.90*_s((1350-x)/490))*float(_s((857-n)/15))

    # Moving optical planes, with a slow dwell at the opened iris.
    angle = (.38, -.48, .56, -.67, .08, -.14, .25, 0, 0, .34, -.4, -.52, .41)[r]
    angle += .085*math.sin(t*.061+r)
    if r in (3, 6, 10): angle += t*(.036 if r == 3 else .017)
    co, si = math.cos(angle), math.sin(angle)
    u, v = co*dx+si*dy, co*dy-si*dx
    travel = (530, 1050, -1060, 570, 590, 950, 620, 560, 560, 870, 650, -720, 850)[r]*phase
    if r == 5: travel = 960*(.19*phase+.81*phase**3)
    if r in (6, 10): u, travel = .86*d+.23*u, 475+565*phase
    if r == 4: u, v = dx*720/(y+315), y-460
    if lake:
        depth = np.abs(dy)
        ripple = _s(dy/35)*(12*np.sin(y*.145+t*.16)+7*np.sin(y*.31-t*.095))
        ripple *= .35+.65*_s(depth/180)
        u, v = x-1090-.72*depth+ripple, depth-230
        travel += 68*math.sin(t*.047)
    i = v+.29*u-118*math.sin(t*.041+.73*r)
    j = .61*v-.83*u+145*math.cos(t*.033+.54*r)
    z = u-travel+.235*np.abs(i)-.16*np.abs(j)
    wash = _g(z/418)
    pane = _s((z+96)/28)*_s((166-z-.32*j)/60)
    lip = _g((z+94)/19)*(.28+.72*_s((210-j)/128))
    lip += .65*_g((z-166+.32*j)/25)*_s((z+96)/72)
    cold = 2.7+9.5*wash+8.5*pane+(14+9*beat)*lip
    pearl = 10*_g((z-226)/217)+5*_g((z+260+.17*i)/106)
    shade = 7.8*_g((z+310)/205)+3.2*_g((z-485)/320)
    if lake or r == 4:
        q = z*.021+.81*np.sin(.009*u+.036*t)+.043*t
        shafts = (.5+.5*np.cos(q))**5+.48*(.5+.5*np.cos(1.73*q+.7))**7
        cold += (12+10*beat)*shafts*_g((z+35)/535)
        if lake: cold += (6+8*beat)*_g(dy/29)*_g((x-1230-travel*.32)/490)
    if paper:
        db, dg, dr = .32*cold-1.14*pearl-.43*shade, -.39*cold-.68*pearl-.87*shade, -1.23*cold+.38*pearl-.94*shade
    else:
        db, dg, dr = 1.54*cold+1.12*pearl-.32*shade, 1.03*cold+.43*pearl-shade, .27*cold+.92*pearl-.57*shade

    # Transport actual local highlights outward, then draw a fine anamorphic blade.
    src = _s((key-(54 if lake else 99))/118)*_s((key-soft-4)/54)
    src *= gate*(.22+.78*wash)*(1-.67*skin)
    cx, cy = ax/5-.5, ay/5-.5
    def zoom(m, k):
        M = np.float32([[1+k, 0, -cx*k], [0, 1+k, -cy*k]])
        return cv2.warpAffine(m, M, (_W, _H), borderMode=cv2.BORDER_REPLICATE)
    beam = src
    reach = (1.46 if lake or r == 4 else .78)*(.81+.32*beat+.12*math.sin(.09*t))
    for k in (.027, .054, .108, .216):
        beam = cv2.addWeighted(beam, .53, zoom(beam, k*reach), .47, 0)
    sl = .038*math.sin(.037*t+r)+(.008 if lake else .055)
    def shear(m, k):
        return cv2.warpAffine(m, np.float32([[1, 0, 0], [k, 1, -k*cx]]), (_W, _H))
    row = shear(src, sl)
    blade = shear(1.12*cv2.blur(row, (31, 1))+.65*cv2.blur(row, (89, 3)), -sl)
    flare = (63+36*beat)*beam+(112+65*beat)*blade+33*_blur(src, .82)
    coral = 83*math.exp(-((t-.43*T)/5.3)**2)*_blur(src, 2.5)

    if lake or r == 4:
        k = np.arange(48, dtype=np.float32)
        mx = 99+(k*73.37)%218+4*np.sin(.037*t+1.83*k)
        my = (k*57.19-t*(.09+.12*np.sin(k)**2)+3*np.cos(k+.028*t))%214
        ix, iy = mx.astype(np.int32), my.astype(np.int32)
        fx, fy = mx-ix, my-iy
        dust = np.zeros_like(lum)
        glint = (.5+.5*np.sin(2.37*k+.052*t))**3
        for ox, wx in ((0, 1-fx), (1, fx)):
            for oy, wy in ((0, 1-fy), (1, fy)):
                np.add.at(dust, (iy+oy, ix+ox), glint*wx*wy)
        flare += 98*_blur(dust, .78)*(.26+.74*wash)

    # Chromatic residuals only: the underlying image and glyphs never move.
    slip = float(_s((abs(phase)-.12)/.82)) if r == 5 else .55+.35*beat
    split = (.006+.009*slip)*(.8+.2*math.cos(.07*t))
    prism = (.19+.27*wash+.13*beat)*gate*(1-.73*ink)
    db += prism*(zoom(key, split)-key)+1.13*flare+.22*coral
    dg += .91*flare+.39*coral
    dr += prism*(zoom(key, -split)-key)+.64*flare+coral
    if r in (0, 5):
        flash = math.exp(-((p-.31)/.112)**2)
        if r==5:flash = .32*math.exp(-((p-.365)/.178)**2)
        iris = _g(d/255)*((.22-.61*slip)*(lum-_blur(lum, 1.9)))
        iris += flash*_g(d/155)*(1.13*(132-lum)+.31*(key-soft))
        db += iris
        dg += .94*iris
        dr += .82*iris
    gain = mask*(.84+.34*beat+.065*math.sin(.113*t+.7*r))
    delta = cv2.merge((db*gain, dg*gain, dr*gain, np.zeros_like(lum)))
    delta = np.clip(delta+128.5, 0, 255).astype(np.uint8)
    out = cv2.addWeighted(a, 1., cv2.resize(delta, (w, h)), 1., -128.)
    keep = cv2.inRange(a, (251, 251, 251, 0), (255, 255, 255, 255))
    if lake: keep |= cv2.inRange(a, (0, 0, 0, 0), (9, 9, 9, 255))
    cv2.copyTo(a, keep, out)
    return out
