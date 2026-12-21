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

im,d=canvas(1600,900,'#fcfcff');box(d,(0,0,1600,16),TEAL);t(d,75,48,'North Wharf pilot | results',47,NAVY,True);t(d,77,105,'November 2026 review',27,MUTED)
# KPI block: three totals inconsistent with component chart; date range disagreement.
box(d,(75,175,620,740),'#edf3f7',r=14);t(d,105,203,'Completed deliveries',30,NAVY,True);t(d,105,258,'128',78,TEAL,True);t(d,105,369,'Reporting window',26,MUTED);t(d,105,410,'1–30 October 2026',32,NAVY,True);t(d,105,500,'Units: deliveries',25,MUTED)
box(d,(665,175,1525,740),'white','#ced9e2',2,14);t(d,700,204,'Deliveries by station',32,NAVY,True);t(d,700,250,'1–30 November 2026',25,MUTED)
base=665;colors=[TEAL,GOLD,'#6886a6'];vals=[42,35,39];xs=[805,1090,1375]
for tick in (0,10,20,30,40,50):
    y=base-tick*6.4;line(d,[(730,y),(1490,y)],'#e5ebef');t(d,710,y,str(tick),23,MUTED,anchor='rm')
for x,v,c,name in zip(xs,vals,colors,['Meral','Dovek','Sarn']):
    yy=base-v*6.4;box(d,(x-55,yy,x+55,base),c);t(d,x,yy-14,str(v),26,NAVY,True,anchor='mb');t(d,x,690,name,25,NAVY,anchor='mt')
# A label incorrectly says percentages though axes are counts, and the overlapping note covers bars.
t(d,742,314,'Share (%)',24,MUTED)
box(d,(1040,460,1465,530),'#fbe8d6','#bd783d',2,9);t(d,1060,482,'Preliminary station check',25,'#734019',True)
# Source footer deliberately low contrast, but visible when inspected at full size.
t(d,75,823,'Source: Velorin dispatch register, snapshot 2026-12-02',24,'#bfc4ce')
t(d,1525,823,'07',24,MUTED,anchor='ra')
save(im,'slide-07.png')
