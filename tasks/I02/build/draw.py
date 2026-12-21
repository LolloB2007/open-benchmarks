from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys, math, random, textwrap
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'environment/files'
OUT.mkdir(parents=True,exist_ok=True)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
INK='#233246'; MUTED='#586a7d'; NAVY='#172f45'; TEAL='#117b79'; GOLD='#c18435'; PAPER='#ffffff'
def font(n,b=False,mono=False):return ImageFont.truetype(MONO if mono else BOLD if b else FONT,n)
def canvas(w,h,bg=PAPER):
    im=Image.new('RGB',(w,h),bg);return im,ImageDraw.Draw(im)
def t(d,x,y,s,n=26,c=INK,b=False,anchor=None,mono=False):d.text((x,y),str(s),font=font(n,b,mono),fill=c,anchor=anchor)
def line(d,xy,c='#ced7df',w=2):d.line(xy,fill=c,width=w)
def box(d,xy,fill='#f2f5f8',outline=None,w=1,r=0):
    if r:d.rounded_rectangle(xy,radius=r,fill=fill,outline=outline,width=w)
    else:d.rectangle(xy,fill=fill,outline=outline,width=w)
def save(im,name):im.save(OUT/name,optimize=True)

im,d=canvas(1400,1160)
# The plot was photographed with the top edge outside the frame.
x0,x1=160,1270; y0=880; scale=9.0
xs=[275,565,855,1145]
for v in range(0,121,20):
    y=y0-v*scale
    line(d,[(x0,y),(x1,y)],'#e0e6ea',2);t(d,x0-24,y,str(v),30,MUTED,anchor='rm')
line(d,[(x0,-250),(x0,y0),(x1,y0)],NAVY,3)
for i,label in enumerate(['Kelm','Rova','Tern','Vask']):
    t(d,xs[i],y0+32,label,32,NAVY,True,anchor='mt')
for vals,c,dx in [([32,48,66,74],TEAL,-48),([26,39,55,108],GOLD,48)]:
    for x,v in zip(xs,vals):
        y=y0-v*scale;box(d,(x+dx-37,y,x+dx+37,y0-2),c)
box(d,(335,1010,385,1050),TEAL);t(d,420,1030,'North route',32,anchor='lm')
box(d,(775,1010,825,1050),GOLD);t(d,860,1030,'South route',32,anchor='lm')
# crop removes upper ticks and the final amber marker, preserving the photographed portion.
save(im.crop((0,160,1400,1130)),'page-01.png')
