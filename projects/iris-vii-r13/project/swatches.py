"""Local press stocks. Colours are assigned to each live sheet BEFORE the gate,
not applied as an overall LUT. On the two sides of a splice different colour
plates remain in force simultaneously. All art is original to this film.
"""
from bisect import bisect_right
import os
POINTS=(0,168,240,316,464,613,687,761,819,908,982,1056,1170)
def phase(n):return max(0,min(11,bisect_right(POINTS,n)-1))
DYES=float(os.environ.get('IRIS_DYES','1'))
# key, stock, flat body, live light, second ink, distant haze.
SET=(
    ('071718','e1e7d8','007868','ffde74','4fe8b8','33534e'),
    ('060e1e','ecf7ff','114ab9','45efff','b0ddff','385678'),
    ('230f26','ffebdf','a91562','ff9abb','ea2859','744654'),
    ('100e19','fff1e2','1252d7','ffea00','fe2756','563565'),
    ('0e1a3c','ecf6ff','598dea','ffe18a','ffd180','536992'),
    ('1a0a28','f6e5f2','cc2067','35e5e6','ff4276','813070'),
    ('081927','f9f0d4','365775','c4e4ee','efd494','415468'),
    ('070d23','dffff4','153583','51ffbc','13b898','245864'),
    ('231509','fcf1c3','c12214','ffc740','40dfec','726627'),
    ('050d20','edf7ff','134aa8','7df5ff','5ab0ff','31446e'),
    ('071718','e1e7d8','007868','ffde74','4fe8b8','33534e'),
    ('150d22','fbf6eb','5132ba','77f6ff','ff497d','404569'),
)
def plate(c):
    k,p,b,h,f,w=c
    return {'0a0911':k,'100d1b':k,'0b0b17':k,'070510':k,'080715':k,
     'eeeadd':p,'f2efdf':p,'2519ef':b,'d9fb03':h,'100d65':'061f55',
     'eb422b':f,'f24b1b':f,'f0321d':f,'37333d':w,'303356':w}
BOOK=[plate(s) for s in SET]
ACTIVE={}
def jacket(n,fn):
    keys=BOOK[phase(n)]
    def printpass(e,t):
        global ACTIVE
        save=ACTIVE
        if DYES:ACTIVE=keys
        try:
            import r4move
            r4move.jacket(e,n,t,fn)
        finally:ACTIVE=save
    printpass.__name__=fn.__name__
    return printpass
def finish(n):
    a=phase(n)
    i=a+1 if a<11 and POINTS[a+1]-n<=6 else a
    if i<=0:return 0,0,1.
    k=min(1.,max(.0,(n-POINTS[i]+6.)/15.))
    return i-1,i,k*k*(3.-2.*k)
