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

ITEMS=[['A17', 'Clamp', 7, '12.35', '5'], ['A23', 'Sleeve', 13, '4.85', '12.5'], ['B06', 'Gasket', 9, '2.49', '0'], ['B19', 'Bracket', 4, '18.75', '15'], ['C02', 'Seal', 16, '1.38', '2.5'], ['C17', 'Bushing', 3, '36.15', '7.5'], ['D08', 'Washer', 25, '0.47', '0'], ['D22', 'Spacer', 0, '8.90', '10'], ['E04', 'Sample', 2, '0.00', '0']]
im,d=canvas(1500,1000,'#f3f5f7');t(d,45,38,'Avenlock supply • order register',36,NAVY,True);t(d,45,94,'Sheet: NOV 2026     Currency: EUR',25,MUTED)
xs=[65,210,455,690,955,1210,1450];headers=['Code','Item','Qty','Unit EUR','Discount %','Net EUR'];y=165;rh=73
box(d,(65,y,1450,y+rh),NAVY)
for j,h in enumerate(headers):t(d,xs[j]+13,y+rh/2,h,25,'white',True,anchor='lm')
for i,row in enumerate(ITEMS):
    yy=y+(i+1)*rh;box(d,(65,yy,1450,yy+rh),'white' if i%2 else '#eaf1f3');
    for j,v in enumerate(row):t(d,xs[j]+13,yy+rh/2,v,29,NAVY,anchor='lm')
    for x in xs:line(d,[(x,yy),(x,yy+rh)],'#d7e0e4')
    line(d,[(65,yy+rh),(1450,yy+rh)],'#d7e0e4')
t(d,65,930,'Net column to be completed.',25,MUTED);save(im,'sheet-01.png')
