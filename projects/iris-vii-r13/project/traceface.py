"""A tiny single-line face made to survive a moving colour plate.
One narrow 6 x 9 cell for the numerals, fold codes and orientation signs.
The engine reads an included alpha atlas. No system font required.
"""
from pathlib import Path
CELLS={
    '0': '214152574828171221 1742',
    '1': '133138 1858',
    '2': '12214152531858',
    '3': '114152533455574818 2434',
    '4': '48411656',
    '5': '5111144455574818',
    '6': '411217284857554414',
    '7': '11515328',
    '8': '214152534424131221 244455574828171524',
    '9': '18485752412112132454',
    'A': '181421415458 1555',
    'B': '181141525344141414 4455574818',
    'C': '5241211217284857',
    'D': '18113152563818',
    'E': '51111858 1444',
    'F': '181151 1444',
    'G': '5121121728585535',
    'H': '1118 5158 1454',
    'I': '1151 3138 1858',
    'J': '21515748281715',
    'K': '1118 5115 3458',
    'L': '111858',
    'M': '1811345158',
    'N': '18115851',
    'O': '214152574828171221',
    'P': '18114152534414',
    'Q': '1141525758181111 4558',
    'R': '18114152534414 3458',
    'S': '512112132455574818',
    'T': '1151 3138',
    'U': '111728485751',
    'V': '113851',
    'W': '1128344851',
    'X': '1158 5118',
    'Y': '113451 3438',
    'Z': '11511858',
    '+': '1555 3238',
    '-': '1555',
    '/': '5118',
    '.': '3738',
    '#': '2128 4148 0353 0656',
    ':': '3334 3738',
    '=': '1454 1656',
    '[': '41212848',
    ']': '21414828',
    '<': '511558',
    '>': '115518',
    '*': '1157 5117 3138 1454',
    '|': '3138',
    ' ': '',
}
ORDER='0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ+-/.#:=[]<>*| '
W=50;H=64
def make():
    import skia,numpy as np
    from PIL import Image
    target=Path(__file__).parent/'ink'/'chase'/'wire.png'
    canvas=skia.Surface(W*len(ORDER),H)
    c=canvas.getCanvas();c.clear(0)
    brush=skia.Paint(Color=skia.ColorWHITE,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=6.54,StrokeJoin=skia.Paint.kBevel_Join,StrokeCap=skia.Paint.kSquare_Cap)
    for j,char in enumerate(ORDER):
        for line in CELLS.get(char,'').split():
            path=skia.Path()
            for n in range(0,len(line)-1,2):
                x,y=map(int,line[n:n+2]);p=(j*W+6.64*x+4.1,6.2*y+4.1)
                if n==0:path.moveTo(*p)
                else:path.lineTo(*p)
            c.drawPath(path,brush)
    data=np.asarray(canvas.makeImageSnapshot())[:,:,3]
    Image.fromarray(data).save(target)
if __name__=='__main__':make()
