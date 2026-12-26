import sys
from PIL import Image,ImageDraw,ImageFilter
i=Image.open(sys.argv[1]).convert('RGB');W,H=i.size;h=round(W*9/16)
if h<=H:i=i.crop((0,(H-h)//2,W,(H-h)//2+h))

def tampa(i,x0,x1,y0,y1,dx):   # troca brilhos sem dono no gelo pelo gelo do lado
    k=i.size[0]/1280;b=[round(v*k) for v in(x0,y0,x1,y1)];p=i.crop((b[0]+round(dx*k),b[1],b[2]+round(dx*k),b[3]));m=Image.new('L',p.size);ImageDraw.Draw(m).rectangle((8*k,10*k,p.size[0]-8*k,p.size[1]+50),fill=255);i.paste(p,b[:2],m.filter(ImageFilter.GaussianBlur(5*k)))
for a in((122,176,640,720,58),(308,372,632,720,-68),(488,556,636,720,72)):tampa(i,*a)
i.save('full.png');i=i.resize((2560,1440),3)
if W<2000:i=i.filter(ImageFilter.UnsharpMask(2.2,70,2))
i.save('cena.jpg',quality=96)
def M(ps,b):
    m=Image.new('L',(2560,1440));d=ImageDraw.Draw(m)
    for p in ps:d.polygon([(x*2,y*2) for x,y in p],fill=255)
    return m.filter(ImageFilter.GaussianBlur(b))
casa=[(735,560),(752,455),(950,432),(960,262),(975,262),(985,432),(1044,428),(1044,400),(1060,400),(1062,430),(1222,458),(1230,505),(1290,560),(1290,610),(600,610),(620,545)]
arv=[(-10,440),(150,430),(300,445),(440,430),(540,385),(690,350),(760,335),(900,318),(1040,285),(1120,240),(1200,235),(1262,145),(1290,150),(1290,520),(1200,470),(1000,440),(760,460),(740,545),(620,560),(-10,560)]
import math
dome=[(490+345*math.cos(a),300-262*max(math.sin(a),-.45)) for a in [k*math.pi/40 for k in range(80)]]
Image.merge('RGB',(M([casa],5),M([arv],10),M([dome],30))).save('mask.png')
