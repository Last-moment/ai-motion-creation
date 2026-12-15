"""Night Courier. Source exposures [0,1170), final print [9,1170)."""
from score import *
from bisect import bisect_right
import exposures as cell
import rail,inkflight
import dispatch,splice,parcels,winter,haunt,elemental,afterdark
SHOTS=[
 (0,'dawn'),
 (22,'bell'),
 (43,'red'),
 (63,'palm'),
 (97,'departure'),
 (128,'air'),
 (153,'spark'),
 (168,'lamps'),
 (193,'blaze'),
 (221,'match'),
 (240,'news'),
 (265,'numbers'),
 (290,'folding'),
 (316,'clock'),
 (351,'punch'),
 (379,'shutter'),
 (414,'ribbon'),
 (443,'ice'),
 (464,'snow'),
 (503,'melt'),
 (527,'facet'),
 (557,'receipt'),
 (592,'frost'),
 (613,'teeth'),
 (643,'feeding'),
 (668,'blank'),
 (687,'invisible'),
 (715,'shade'),
 (744,'wick'),
 (761,'flames'),
 (796,'pyre'),
 (819,'crest'),
 (908,'split'),
 (945,'flight'),
 (970,'shards'),
 (982,'home'),
 (1012,'launch'),
 (1039,'speck'),
 (1056,'beyond'),
 (1093,'returning'),
 (1126,'starpost')]
DATES=tuple(a for a,b in SHOTS)
BOOK={**dispatch.DRAW,**parcels.DRAW,**winter.DRAW,**haunt.DRAW,**elemental.DRAW,**afterdark.DRAW}
import swatches,celestials
import relay,specimen,heraldry
BOOK.update(celestials.DRAW);BOOK.update(relay.DRAW);BOOK.update(specimen.DRAW);BOOK.update(heraldry.DRAW)
import orioles
BOOK.update(orioles.DRAW)
import press6
BOOK.update(press6.DRAW)
import mercury
BOOK.update(mercury.DRAW)
import aurora
BOOK.update(aurora.DRAW)
import tide7
BOOK.update(tide7.DRAW)
import post7
BOOK.update(post7.DRAW)
import wings7
BOOK.update(wings7.DRAW)
import house7
BOOK.update(house7.DRAW)
import drift7
BOOK.update(drift7.DRAW)
import zenith7
BOOK.update(zenith7.DRAW)
import relay7,heliotrope4,feather4,sheetpress4,kings4
BOOK.update(heliotrope4.DRAW);BOOK.update(feather4.DRAW)
BOOK.update(numbers=sheetpress4.numbers,crest=kings4.courier)
def dress():
    global BOOK
    BOOK={k:swatches.jacket(n,BOOK[k]) for n,k in SHOTS if k in BOOK}
dress()
def shot(n):return SHOTS[bisect_right(DATES,n)-1][1]
def picture(e,t):
    n=fr(t)
    cell.SAMPLE=n
    e.time=t/30.
    import reink
    if not reink.draw(e,t,BOOK[shot(n)]):splice.draw(e,t,shot,BOOK)
    e.reset()
    # One physical occluder, painted once after the two flames are exposed.
    if 798.<=e.f<=882.:kings4.sentry(e,e.f)
    inkflight.emit(e,t,rail.rail)
    if cell.ENABLED and n in cell.NOTES:
        import passage
        if passage.FX and n in (508,754,890):
            moment=e.f
            e.f=n
            cell.stamp(e,float(n),n)
            e.f=moment
        else:cell.stamp(e,t,n)
    relay7.layer(e,t)
    import continuity3
    continuity3.overprint(e,t)
    import lighting_d
    lighting_d.print_d(e,t)
    cell.SAMPLE=None
def old_shutter(n):
    if n in cell.NOTES:return .119
    if any(lo<=n<=hi for lo,hi in ((93,102),(235,243),(411,418),(711,719),(1052,1060),(1089,1097))):return .397
    if 0<=n<22 or 193<=n<219 or 240<=n<265 or 464<=n<502 or n>=1141:return .267
    if 41<=n<=61 or 282<=n<=353 or 716<=n<819 or 950<=n<=981:return .442
    if 412<=n<447 or 1060<=n<=1125:return .368
    return .351

def shutter_angle(n):
    import emulsion
    f=emulsion.size(n,old_shutter(n),n in cell.NOTES)
    # Exposure is measured at each output sample. The iris and the two
    # scales of the bird need one legible anchor during the fast pass.
    for a,b,c,d,k in ((37.,41.,44.,49.,.41),(49.,50.,51.,54.,.22),
                      (134.,141.,145.,150.,.49),(148.,151.,154.,158.,.28),
                      (263.,268.,272.,276.,.18)):
        if a<n<d:f*=1.-k*kings4.ease(n,a,b)*(1.-kings4.ease(n,c,d))
    if 94.<n<106.:
        f*=1.-.385*kings4.ease(n,94.,99.5)*(1.-kings4.ease(n,100.,106.))
    if 802.<n<816.:
        f*=1.-.56*kings4.ease(n,802.,808.)*(1.-kings4.ease(n,808.,816.))
    import wind11
    if 1051<n<1067:
        # The fold crosses the iris at speed. Shorten the shutter as it banks.
        f*=1.-.32*kings4.ease(n,1052.,1055.35)*(1.-kings4.ease(n,1059.,1066.))
    if 1086<n<1098:
        f*=1.-.34*kings4.ease(n,1086.,1091.6)*(1.-kings4.ease(n,1093.,1098.))
    return wind11.exposure(n,f)
