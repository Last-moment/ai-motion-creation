"""IRIS VII / R4 proofing desk. All dates are original edit frames, including handles."""
from math import atan2, cos, degrees, hypot, pi, radians, sin

from nulls import Link, motion, mount
from score import step
from traceface import ORDER


def numbers(e, t):
    """Lift the platen out of the opening page. Hand the printed corner to folds."""
    f = float(t)
    stock, dark, rose, pink = 'ffebdf', '230f26', 'a91562', 'ff9abb'
    red, cherry, plum, cream = 'ea2859', '790e44', '421331', 'ffeed8'

    # A camera move round the paper slit. The front edge is in perspective:
    # the shell, blades, spools and keys do not lie on the carrier's plane.
    import arc7
    X, Y, roll, size, pitch = arc7.press(f)
    carrier = Link(X, Y, roll, size)
    cp, sp = cos(radians(pitch)), sin(radians(pitch))

    def project(x, down, forward):
        z = forward * cp - down * sp
        k = 3000. / (3000. - z)
        return x * k, (down * cp + forward * sp) * k, k

    def point(x, down, forward):
        return project(x, down, forward)[:2]

    def triangle(a, b, c, ink, alpha=1.):
        # kind=4, radius 3 has vertices (-1,0), (.5,+/-.866) in shader space.
        dx, dy = (b[0]+c[0])*.5-a[0], (b[1]+c[1])*.5-a[1]
        length = hypot(dx, dy)
        if length < .25:
            return
        vx, vy = c[0]-b[0], c[1]-b[1]
        h = abs((vy*dx-vx*dy)/length)
        if h < .25:
            return
        e.box(a[0]+2*dx/3, a[1]+2*dy/3, 4*length/3, 1.154700538*h,
              ink, rot=degrees(atan2(dy, dx)), k=(vx*dx+vy*dy)/(length*h),
              kind=4, r=3, alpha=alpha)

    # The woodcut runs off the bottom edge. Leave unprinted paper above it
    # for the corner that will come off the platen, even at the widest lift.
    drift, tilt = arc7.stock(f)
    e.flood(stock)
    with mount(e, Link(338+drift, 524+.48*drift, tilt)):
        e.box(-187, 0, 1135, 1932, cherry)
        e.box(-169, 0, 1103, 1932, rose)
        e.im('vii/newspaper', -67, -6, 1500, 966, pink, rot=-90,
             alpha=.43, crop=(0., 0., 1., 1.))
        e.box(206, 0, 400, 1873, rose)
        e.box(-4, 0, 3, 1873, pink)
        e.box(395, 0, 6, 1873, dark)
        e.box(432, 0, 2.2, 1873, cherry)
        e.im('vii/edge', 472, 62, 1670, 71, rose, rot=90, alpha=.6)
    e.im('spire', 1469-.33*drift, 909-.18*drift, 1250, 496, rose, alpha=.56)
    e.path(-55, 1064+.53*drift, 2063, 935+.53*drift, 3, cherry)

    # The cancellation arrives behind the metalwork. Five impressions on
    # the gummed edge turn into a column before the fifth cut has landed.
    sx, sy, sr = motion(f, ((253, 1737, 1470, 21.), (265, 1712, 1269, 16.),
                            (269, 1651, 902, 9.8), (273, 1623, 683, 6.3),
                            (277, 1627, 667, 6.9), (283, 1595, 631, 4.7),
                            (288, 1567, 609, 3.4), (301, 1413, 210, -4.)))
    with mount(e, Link(sx, sy, sr)):
        e.disk(106, -14, 502, cherry, h=467, stroke=2.1, alpha=.66)
        e.disk(106, -14, 486, cherry, h=451, stroke=1.8, alpha=.59)
        e.box(4, 11, 345, 405, rose)
        e.box(0, 0, 345, 405, dark)
        e.box(0, -4, 331, 391, stock)
        e.rect(0, -3, 317, 376, dark, stroke=2.4)
        e.box(0, -22, 283, 225, rose)
        e.cut(0, -22, 283, 225)
        e.disk(31, -51, 173, pink)
        e.im('swiftpaper', -6, -18, 332, 221, cream, rot=-9)
        e.im('courier', -6, -18, 332, 221, dark, rot=-9, contrast=1.28)
        e.uncut()
        e.im('vi/dove', -30, 131, 202, 32, dark)
        e.im('no2', 101, 131, 55, 43, rose)
        e.box(0, 164, 280, 3, dark)
        for j in range(9):
            # A short strike rather than a synchronised fade of the whole strip.
            hit = (268.6, 270.2, 271.9, 273.1, 275.4,
                   272.8, 274.6, 276.1, 278.7)[j]
            amount = step(f, hit-.58, hit+.48)
            if j < 5:
                a, b = -113+56*j, -160
            else:
                a, b = 163, -111+60*(j-5)
            e.disk(a, b, 12.5, rose, stroke=1.7)
            if amount:
                e.disk(a, b, 17.4*amount, dark)
                e.disk(a, b, 7.4*amount, pink)
        e.im('vii/perforator', 0, 235, 242, 70, cherry)

    # Positive h is the unreeled stock in the local coordinate system. The
    # return stop travels only 104 units across the type basket.
    h, = motion(f, ((253, 36), (262, 79), (265, 111), (269, 165),
                    (273.7, 184), (275, 193), (280, 197), (282, 201),
                    (285, 237), (288, 311), (291, 431), (295, 589), (301, 869)))
    # Contact, key row, key column, and end of the glyph on the 300-unit
    # proof. The existing letterpress has a tight pair at the end (0k).
    hits = ((266.25, 0, 5, 41.5), (267.95, 0, 9, 77.5),
            (269.15, 3, 7, 112.5), (270.9, 0, 2, 148.0),
            (272.65, 3, 7, 186.0), (274.0, 0, 0, 216.0),
            (275.2, 0, 9, 253.6), (276.92, 2, 7, 300.0))
    index = sum(step(f, a+.14, a+1.37) for a, _, _, _ in hits)
    carriage = 50-12.975*index+96*step(f, 281.2, 284.8)
    # Coordinates on the rightmost fold, controlled in the same edit clock
    # as the incoming page. The mask compositor can use this registration.
    tip_x, tip_y = motion(f, ((281, 826, 181), (283, 902, 149), (285, 1070, 138),
                              (288, 1390, 140), (291, 1660, 168), (295, 2117, 225),
                              (301, 2988, 442)))
    c, s = cos(radians(roll)), sin(radians(roll))
    lx = ((tip_x-X)*c+(tip_y-Y)*s)/size
    ly = ((tip_y-Y)*c-(tip_x-X)*s)/size
    with mount(e, carrier):
        # Small print shadow. The two colours are a registered plate, with no
        # spring on the camera. The close, low view hides the lower key rows.
        rim = point(0, 265, 626)[1]
        e.rect(28, rim*.5+51, 920, rim+28, cherry, r=86, alpha=.37)
        e.rect(0, rim*.5+16, 867, rim+14, dark, r=70)
        e.rect(0, rim*.5+2, 867, rim+4, cherry, r=65, hi=dark, src=6)

        # Stock comes out from *behind* the platen and turns over the crease.
        # The marker stays on the leading edge while the length changes.
        if f > 281:
            rootx, rooty = carriage+19, -h+99
            dx, dy = lx-rootx, ly-rooty
            length = hypot(dx, dy)
            breadth = 174*step(f, 281, 284.1)
            if length > 2 and breadth > .2:
                with mount(e, Link(rootx, rooty, degrees(atan2(dy, dx)))):
                    e.box(length*.5+4, 9, length, breadth, cherry)
                    e.box(length*.5, 0, length, breadth, dark)
                    e.box(length*.5, 0, length-4, max(.2, breadth-5), cream)
                    e.box(length*.5, -.405*breadth, length-3, 5, rose)
                    e.box(length*.5, .406*breadth, length-3, 2, rose)
                    if length > 178:
                        e.cut((length-132)*.5, 0, length-136, breadth*.79)
                        # The pattern unwinds at its original pitch.
                        e.im('vii/edge', length-895, 0, 1530, 101, cherry)
                        e.uncut()
                        e.im('mark2', length-75, 0, 105, 105, dark)
                        e.disk(length-75, 5, 16, red)
                        e.box(length-129, 0, 2.5, 121, dark)
                        triangle((length-44, -breadth*.5), (length, -breadth*.5),
                                 (length, -breadth*.5+44), rose)

        with mount(e, Link(carriage, 0)):
            e.box(5, -h*.5+6, 476, h+13, cherry)
            e.box(0, -h*.5, 476, h, dark)
            e.box(0, -h*.5+3, 470, h, cream)
            e.box(-215, -h*.5, 3.2, h, rose)
            e.box(213, -h*.5, 2.1, h, cherry)
            e.cut(0, -h*.5, 469, h)
            e.im('track2', 0, -h+24, 315, 16, rose)
            e.box(0, -h+42, 367, 2.5, cherry)
            e.im('vi/pay', 0, -h+123, 300, 24, dark)
            for j in range(min(14, int(h/30)+1)):
                e.disk(-225, -h+13+j*30, 8, rose)
                e.disk(225, -h+13+j*30, 8, rose)
            e.uncut()
            letters = 0.
            for contact, _, _, stop in hits:
                letters += (stop-letters)*step(f, contact-.12, contact+.09)
            if letters > 0:
                e.cut(-150+letters*.5, -h+78, letters, 59)
                e.im('proof', 0, -h+78, 294, 51, dark)
                e.uncut()
            crease = step(f, 281.7, 285.7)
            if crease:
                triangle((237, -h+184*crease), (237, -h),
                         (237-160*crease, -h), pink)
                e.path(237-160*crease, -h, 237, -h+184*crease, 3., cherry)

        # Roller and return arm, behind the ribbon but in front of the sheet.
        with mount(e, Link(carriage, 0)):
            e.rect(0, 0, 1078, 26, dark, r=11)
            e.rect(0, -3, 1072, 7, pink, r=4)
            e.rect(0, 4, 895, 92, dark, r=31)
            e.rect(0, -10, 868, 53, cherry, r=24, src=6, hi=dark)
            e.rect(0, -25, 848, 4.7, pink, r=2)
            e.rect(0, 16, 865, 3, stock, r=1.5, alpha=.56)
            for side in (-1, 1):
                e.rect(side*501, 0, 73, 109, dark, r=17)
                e.rect(side*501, -1, 57, 103, plum, r=13, src=6, hi=rose)
                for j in range(-2, 3):
                    e.box(side*501+j*9, -7, 2.5, 75, pink, alpha=.65)
                e.rect(side*413, 10, 51, 121, dark, r=15)
                e.rect(side*413, 5, 39, 112, rose, r=11, src=6, hi=plum)
                e.disk(side*413, 10, 27, dark)
                e.disk(side*413, 10, 18, cream, stroke=3)
            e.rect(0, 1, 473, 55, cream, r=3, src=6, hi=pink)
            e.box(0, 6, 831, 9, dark)
            e.box(0, 2, 833, 4, stock)
            for a in (-151, 151):
                e.rect(a, 3, 34, 31, dark, r=6)
                e.box(a, 2, 26, 13, pink, src=6, hi=cherry)
            lever, = motion(f, ((254, -94), (265, -66), (270, -29),
                                (275, -23), (280, -21), (282.6, -70),
                                (286, -27), (298, -13)))
            with mount(e, Link(-415, -9, -lever)):
                e.rect(-89, 0, 185, 26, dark, r=10)
                e.box(-91, -4, 153, 5, pink)
                e.rect(-180, -2, 67, 47, dark, r=16)
                e.rect(-183, -7, 52, 29, rose, r=11)
                e.box(-188, -13, 30, 3.8, stock)

        # A ribbed metal basin, a fan of typebars, and a two-colour ribbon.
        trough = point(0, 120, 301)[1]
        e.rect(0, (trough+37)/2, 829, trough-37+47, dark, r=44)
        e.rect(0, (trough+37)/2, 795, trough-37+16, plum, r=35, src=6, hi=rose)
        e.disk(0, trough*.55+19, 468, dark, h=trough*.76)
        e.disk(0, trough*.55+19, 454, red, h=trough*.72, stroke=2.4)
        for j in range(-12, 13):
            a = j*.114
            u = sin(a)
            bx, by = 205*u, trough*(.54+.32*cos(a))+20
            e.path(27*u, 56, bx, by, 5.1 if j%2 else 3.7,
                   pink if j%4 else cream, alpha=.94)
            e.path(bx, by, bx+8*u, by+13*cos(a), 7.4, dark)
        e.rect(0, 77, 642, 28, dark, r=7)
        e.box(0, 82.5, 628, 11, red)
        e.rect(0, 64, 95, 60, dark, r=10)
        e.rect(0, 62, 72, 44, cream, r=6, stroke=6)
        e.box(0, 63, 62, 11, red)

        # Two take-up spools. Hole centres and their cranks orbit on the
        # perspective ellipse and stay in register while the deck unfolds.
        reel_xy = []
        for side in (-1, 1):
            rx, ry, q = project(side*287, 26, 177)
            reel_xy.append(e.link.at(rx, ry))
            aspect = .22+.72*sp
            winding = (.615*index+.0041*h+.34*side)*(-1 if side < 0 else .84)
            with mount(e, Link(rx, ry, 0, q)):
                e.disk(0, 20, 225, dark, h=225*aspect+22)
                e.disk(0, 12, 218, pink, h=218*aspect+9, stroke=4.2)
                e.disk(0, 0, 222, dark, h=222*aspect)
                e.disk(0, 0, 211, pink, h=211*aspect, stroke=5.7)
                e.disk(0, 0, 196, rose, h=196*aspect, src=5, hi=plum)
                e.disk(0, 0, 178, stock, h=178*aspect, stroke=1.7)
                for j in range(6):
                    v = winding+pi*j/3
                    x, y = 62*cos(v), 62*aspect*sin(v)
                    e.disk(x, y+2, 42, pink, h=43*aspect)
                    e.disk(x, y, 42, dark, h=42*aspect)
                e.disk(0, 0, 57, dark, h=57*aspect)
                e.disk(0, -4, 34, stock, h=34*aspect)
                e.path(-13*cos(winding), -4-13*aspect*sin(winding),
                       13*cos(winding), -4+13*aspect*sin(winding), 5.6, dark)

        # Lift only the struck typebar. The rest remain seated around it.
        for hit, row, col, _ in hits:
            if not hit-1.4 < f < hit+1.3:
                continue
            a = step(f, hit-1.4, hit)*(1-step(f, hit+.17, hit+1.3))
            bx = 30*(col-4.5)
            tx, ty = bx*(1.-a)*.72, (trough*.6)*(1.-a)+44*a
            e.path(bx, trough*.81, tx, ty, 18, dark)
            e.path(bx, trough*.81, tx, ty, 7, cream)
            e.rect(tx, ty, 42, 28, red, r=3)
            e.box(tx, ty-6, 32, 5, stock)

        # Front lip. The keyboard plane turns into view below this shoulder.
        e.rect(0, trough-12, 879, 91, dark, r=35)
        e.rect(0, trough-16, 862, 76, rose, r=29, src=6, hi=cherry)
        e.rect(0, trough-19, 828, 52, pink, r=24, stroke=2.6)
        e.im('opening', 0, trough-19, 256, 40, cream)
        for side in (-1, 1):
            for j in range(3):
                e.rect(side*(269+11*j), trough-27+j*8, 192-j*36, 3.8,
                       stock if j == 0 else pink, r=1.7)
            e.disk(side*390, trough-19, 14, dark)
            e.box(side*390, trough-19, 10, 2.8, pink, rot=-42)

        # Individual rows gain width and separation with depth. The return
        # and shift keys have their own shoulders. No bitmap of a keyboard.
        top = point(0, 125, 336)[1]-15
        floor = point(0, 187, 615)[1]
        e.rect(0, (top+floor)*.5+12, 855, floor-top+41, dark, r=39)
        e.rect(0, (top+floor)*.5+12, 836, floor-top+24, pink, r=35, stroke=2)
        for side in (-1, 1):
            e.rect(side*419, (top+floor)*.5+14, 32, floor-top+22, rose,
                   r=15, src=6, hi=cherry)
            e.box(side*412, (top+floor)*.5+14, 2.3, floor-top-11, pink)

        for i, row in enumerate(('1234567890', 'QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM+')):
            reach = 341+64*i
            cap = .42+.33*sp
            for j, label in enumerate(row):
                action = sum(step(f, z-1.1, z-.14)*(1-step(f, z+.12, z+1.31))
                             for z, ri, cj, _ in hits if (ri, cj) == (i, j))
                x = (j-(len(row)-1)*.5)*63 + (0, 8, -1, 0)[i]
                kx, ky, q = project(x, 135+16*i+16*action, reach)
                w = 51*q
                keycolour = red if action > .52 else plum
                e.disk(kx, ky+8*q, w+3.4, cherry, h=w*cap+6)
                e.disk(kx, ky+3.5*q, w+2.7, pink, h=w*cap+4)
                e.disk(kx, ky, w, cream, h=w*cap+2)
                e.disk(kx, ky, w-8, keycolour, h=w*cap-5)
                e.im('chase/wire', kx, ky, 20*q, 22*q, cream,
                     crop=(ORDER.index(label)/len(ORDER), 0, 1./len(ORDER), 1.))
        for side in (-1, 1):
            for row, legend in ((0, 2), (3, 1)):
                px, py, q = project(side*(346 if row == 0 else 308), 135+16*row, 341+64*row)
                width = (49 if row == 0 else 97)*q
                e.rect(px, py+5, width, 43, cherry, r=17)
                e.rect(px, py, width, 38, pink, r=16)
                e.rect(px, py-1, width-7, 31, rose, r=14)
                e.im('mark'+str(legend), px, py, 27, 26, cream)
        by = point(0, 182, 605)[1]
        e.rect(0, by+7, 532, 48, cherry, r=19)
        e.rect(0, by, 528, 41, cream, r=17, src=6, hi=pink)
        e.rect(0, by-1, 507, 25, dark, r=12, stroke=2.4)
        e.disk(0, by-1, 11, rose)
        e.rect(0, rim-9, 815, 24, dark, r=10)
        e.rect(0, rim-16, 789, 4, pink, r=2)
        for side in (-1, 1):
            e.rect(side*333, rim+10, 101, 31, dark, r=12)

        e.extra7={"stamp":(sx,sy)}
        e.pins[265] = e.link.at(0, 0)
        # Before it clears the opening, the folded end is hidden. Track the
        # visible edge of the standing sheet instead of a point in empty air.
        edge = (lx, ly) if f > 281 and lx > carriage+237 else (carriage+237, -h*.5)
        e.taps['press'] = [reel_xy[0], reel_xy[1], e.link.at(*edge), e.link.at(0, by)]
    # A separate focus pull avoids refracting the ink of the earlier
    # newspaper while the incoming object is fully behind its matte.
    focus = (X, Y)
    if f<262.:
        point = arc7.xy(arc7.FOCUS_ORIGINAL, f)
        u = min(1.,max(0.,(f-258.3)/3.7))
        z = u*u*(3.-2.*u)
        focus = tuple(a+(b-a)*z for a,b in zip(point,focus))
    e.optical(.167, .024, .019, .011, focus, .024)
