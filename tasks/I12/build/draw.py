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

im,d=canvas(1200,1550,'#f1e9d8');box(d,(0,0,1200,420),NAVY);t(d,70,65,'FORUM DELLE OFFICINE',37,'#e5c27d',True);t(d,70,146,'Riparare insieme',76,'white',True);t(d,72,259,'Laboratorio aperto • edizione d’autunno',32,'#d9e8ef')
for y,title,val in [(500,'QUANDO','Sabato 21 novembre 2026'),(665,'ORARIO','14:30 – 17:15'),(830,'DOVE','Sala Rovere, Centro Lireno'),(995,'POSTI','36 • ingresso gratuito')]:
    t(d,75,y,title,26,TEAL,True);t(d,75,y+47,val,39,NAVY,True)
box(d,(70,1190,1130,1430),'#ffffff',r=16);t(d,100,1225,'Iscrizioni entro il 18 novembre',33,NAVY,True);t(d,100,1300,'scrivi a laboratorio@lireno.example',30,TEAL);t(d,100,1360,'Porta un piccolo oggetto da riparare.',27,MUTED);save(im,'page-01.png')
im,d=canvas(1400,1100,'#f9f6ec');rnd=random.Random(127)
# subtle paper texture without degrading text.
for _ in range(4500):
    x=rnd.randrange(1400);y=rnd.randrange(1100);d.point((x,y),fill='#e8e4d7')
t(d,95,72,'Centro Lireno',38,NAVY,True);t(d,95,130,'Verbale di consegna  •  modulo CL-82',29,MUTED);line(d,[(95,188),(1305,188)],NAVY,3)
for i,(label,v) in enumerate([('Data della consegna','19 novembre 2026'),('Responsabile','Mara Vellin'),('Materiale','12 kit di minuteria'),('Deposito','Armadio 4, piano terra'),('Ritiro previsto','23 novembre 2026, ore 09:15'),('Importo del deposito','€ 48,00')]):
    y=236+i*125;t(d,95,y,label,27,MUTED,True);t(d,590,y,v,32,NAVY);line(d,[(95,y+75),(1305,y+75)],'#d1cec1',2)
t(d,95,1015,'Copia per il laboratorio',24,MUTED);save(im,'page-02.png')
