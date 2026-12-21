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

ROWS=[['M-104', 'Dovek', '12', '2.40', '28.80', 'A'], ['M-108', 'Sarn', '8', '3.15', '25.20', 'B'], ['M-111', 'Orel', '0', '4.75', '0.00', 'A'], ['M-119', 'Velka', '17', '1.25', '21.25', 'C'], ['M-123', 'Neris', '4', '12.80', '51.20', 'B'], ['M-127', 'Leth', '3', '0.95', '2.85', 'A'], ['M-130', 'Hedra', '-2', '5.40', '-10.80', 'R'], ['M-134', 'Rusk', '11', '2.05', '22.55', 'C'], ['M-139', 'Taven', '6', '—', '—', 'P'], ['M-143', 'Brel', '14', '1.60', '22.40', 'A'], ['M-147', 'Iven', '5', '7.25', '36.25', 'B'], ['M-152', 'Kova', '1', '19.90', '19.90', 'C'], ['M-156', 'Veyra', '9', '3.30', '29.70', 'A'], ['M-160', 'Sovel', '2', '8.05', '16.10', 'B']]
HEAD=['Code', 'Depot', 'Units', 'Rate', 'Amount', 'Class']
for page in range(2):
    im,d=canvas(1520,1120,'#fcfcfa');t(d,80,55,'Velorin Materials Cooperative',33,NAVY,True);t(d,80,110,'Receiving ledger  •  November 2026',27,MUTED)
    t(d,1440,63,f'{page+1} / 2',25,MUTED,anchor='ra')
    x=[80,290,555,755,1000,1270,1440]; y=208;rh=92
    box(d,(80,y,1440,y+rh),NAVY)
    for j,h in enumerate(HEAD):t(d,x[j]+18,y+rh/2,h,27,'white',True,anchor='lm')
    for i,row in enumerate(ROWS[page*7:(page+1)*7]):
        yy=y+(i+1)*rh;box(d,(80,yy,1440,yy+rh),'#eef3f6' if i%2==0 else '#ffffff')
        for j,v in enumerate(row):t(d,x[j]+18,yy+rh/2,v,30,INK,anchor='lm')
        line(d,[(80,yy+rh),(1440,yy+rh)],'#d3dce2')
    t(d,80,995,'Continued on next page.' if page==0 else 'A–C: receiving class. R: return. P: pending rate.',24,MUTED)
    save(im,f'page-{page+1:02}.png')
