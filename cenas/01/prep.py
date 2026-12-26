from PIL import Image,ImageDraw,ImageFilter
import glob
i=Image.open(glob.glob('/mnt/user-data/uploads/52677eda*')[0]).convert('RGB');print(i.size)
W,H=i.size;k=W/2576
h=round(W*9/16)
i=i.crop((0,0,W,h)) if h<=H else i.crop(((W-round(H*16/9))//2,0,(W+round(H*16/9))//2,H));print(i.size)
i.save('full.png');i.resize((2560,1440),3).save('cena.jpg',quality=96)
s=2560/2576
P=lambda l:[(x*s,y*s) for x,y in l]
def M(polys,blur,bg=0,c=255):
    m=Image.new('L',(2560,1440),bg);d=ImageDraw.Draw(m)
    for p in polys:d.polygon(P(p),fill=c)
    return m.filter(ImageFilter.GaussianBlur(blur))
ilha=[(-20,1050),(60,1052),(100,1036),(165,990),(222,980),(222,905),(328,902),(326,828),(385,810),(393,236),(440,236),(445,738),(780,710),(930,828),(912,903),(1020,905),(1024,980),(1095,995),(1135,1030),(1168,1076),(1215,1082),(1252,1112),(1246,1136),(1160,1152),(1100,1162),(1000,1162),(900,1152),(800,1152),(650,1167),(500,1162),(340,1148),(120,1147),(-20,1142)]
cabos=[(380,225),(450,225),(480,440),(610,690),(700,700),(1040,900),(1040,1000),(210,1000),(215,900),(290,680),(370,450)]
torres=[[(1670,120),(2100,120),(2125,970),(1665,970)],[(1320,470),(1572,470),(1580,960),(1315,960)],[(2200,570),(2378,570),(2385,955),(2200,955)]]
R=M([ilha],3);G=M([cabos,ilha],14);B=M(torres,22)
Image.merge('RGB',(R,G,B)).save('mask.png')
