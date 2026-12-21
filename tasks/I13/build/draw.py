from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,sys
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
fontpath='/System/Library/Fonts/Supplemental/Arial.ttf'
def font(n):return ImageFont.truetype(fontpath,n)
ink='#26384b';fur='#d9bb8d';outline='#35465a';teal='#367e83';paper='#f7f5ef'
def draw(after):
 im=Image.new('RGB',(1500,1200),paper);d=ImageDraw.Draw(im)
 d.text((65,35),'VELA / COURIER STUDY',font=font(36),fill=ink)
 d.text((65,82),'Revision B' if after else 'Revision A',font=font(24),fill='#667786')
 d.line((65,125,1435,125),fill='#bcc3c8',width=2)
 def ellipse(xy,fill,w=4):d.ellipse(xy,fill=fill,outline=outline,width=w)
 def poly(xy,fill):d.polygon(xy,fill=fill,outline=outline,width=4)
 # Main front view. No textual labels give away the revision details.
 d.text((85,155),'FRONT',font=font(22),fill=ink)
 # Tail curls to viewer right, clear blue tip in both revisions.
 d.line([(750,720),(945,810),(1002,722),(963,640)],fill=outline,width=84)
 d.line([(750,720),(945,810),(1002,722),(963,640)],fill=fur,width=73)
 ellipse((928,597,996,674),'#6b8eb7')
 # Legs, boots and unchanged pale sole stripe.
 poly([(544,760),(640,760),(636,945),(547,945)],fur);poly([(676,760),(774,760),(780,945),(685,945)],fur)
 d.rounded_rectangle((518,914,648,1030),radius=22,fill='#4f5962',outline=outline,width=4)
 d.rounded_rectangle((676,914,808,1030),radius=22,fill='#4f5962',outline=outline,width=4)
 for x in [518,676]:d.rectangle((x+4,1006,x+126,1019),fill='#e9e1d3')
 poly([(534,530),(783,530),(805,816),(513,816)],'#81999b')
 # Arms and hands.
 d.line((537,568,476,744),fill=outline,width=65);d.line((537,568,476,744),fill=fur,width=56)
 d.line((781,568,837,744),fill=outline,width=65);d.line((781,568,837,744),fill=fur,width=56)
 ellipse((448,715,501,775),fur);ellipse((813,715,866,775),fur)
 # Ears and face.
 ellipse((484,252,569,433),fur);ellipse((744,279,826,420),fur)
 ellipse((511,311,800,563),fur)
 for x in [585,721]:
  ellipse((x-18,407,x+18,453),'white',3)
  ellipse((x-10,417,x+10,447),'#5c9470' if after else '#638bb6',2)
  d.ellipse((x-5,424,x+5,442),fill=ink)
 poly([(642,461),(665,461),(654,480)],'#7d5552')
 if after:d.arc((611,475,700,508),0,180,fill=ink,width=5)
 else:
  ellipse((620,481,689,522),'#985757',3);d.arc((620,481,689,522),0,180,fill='#f0c3b4',width=4)
 # Antennae have star tips in A, round tips in B.
 for x,y in [(577,244),(733,247)]:
  d.line((x,330,x,y),fill=ink,width=6)
  if after:ellipse((x-17,y-18,x+17,y+16),'#e1ba58',3)
  else:
   points=[(x+21*math.cos(-math.pi/2+k*math.pi/5)*(1 if k%2==0 else .44),y+21*math.sin(-math.pi/2+k*math.pi/5)*(1 if k%2==0 else .44)) for k in range(10)]
   poly(points,'#e1ba58')
 # Teal scarf keeps the long end.
 scarf=teal if after else '#d3a13e'
 poly([(531,535),(782,535),(775,580),(540,580)],scarf)
 poly([(730,564),(780,574),(796,715),(755,696)],scarf)
 if after:poly([(654,599),(630,639),(679,639)],'#d6b668')
 else:ellipse((632,596,676,640),'#d6b668')
 # Belt pouch stays on viewer left (the character's right).
 d.rectangle((523,725,791,752),fill='#654d42',outline=outline,width=3)
 d.rounded_rectangle((496,717,582,800),radius=12,fill='#956a4e',outline=outline,width=4)
 d.line((503,747,574,747),fill='#503a34',width=3)
 # Satchel at lower left, separate detail large enough for stitches and closure.
 d.text((95,338),'SATCHEL DETAIL',font=font(22),fill=ink)
 d.rounded_rectangle((85,390,350,687),radius=30,fill='#ae8058',outline=outline,width=5)
 poly([(85,402),(350,402),(329,515),(107,515)],'#bf936c')
 for x in [136,184,232,280]:d.line((x,480,x+13,491),fill='#f2e7ce',width=5)
 if after:ellipse((199,528,236,565),'#d8bd7c',3)
 else:
  d.line((130,548,303,548),fill=ink,width=5)
  for x in range(139,300,15):d.line((x,541,x,556),fill='#e7d8b8',width=3)
  d.rectangle((279,543,292,565),fill='#d1b877',outline=ink,width=2)
 # Profile view confirms scarf and boot treatment.
 d.text((1110,180),'PROFILE',font=font(22),fill=ink)
 ellipse((1135,285,1260,465),fur);ellipse((1115,245,1170,340),fur)
 poly([(1142,459),(1262,459),(1280,742),(1140,742)],'#81999b')
 d.rectangle((1143,465,1260,490),fill=scarf,outline=outline,width=3)
 poly([(1230,481),(1260,485),(1280,609),(1244,595)],scarf)
 d.line((1205,740,1205,924),fill=outline,width=64);d.line((1205,740,1205,924),fill=fur,width=55)
 d.rounded_rectangle((1164,899,1310,995),radius=16,fill='#4f5962',outline=outline,width=4)
 d.rectangle((1169,976,1304,987),fill='#e9e1d3')
 d.text((65,1120),'Original fictional character / internal colour and construction sheet',font=font(20),fill='#65717c')
 im.save(out/('after.png' if after else 'before.png'))
draw(False);draw(True)
