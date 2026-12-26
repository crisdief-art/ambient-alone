from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
F=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat*') if 'Italic' not in f][0]
def fo(s,w):
    x=ImageFont.truetype(F,s);x.set_variation_by_axes([w]);return x
full=Image.open('full.png')
def txt(im,L,bl):
    sh=Image.new('RGBA',im.size);tx=Image.new('RGBA',im.size)
    for lay,c in((sh,(2,8,16,225)),(tx,(240,244,247,255))):
        d=ImageDraw.Draw(lay)
        for t,x,y,s,w,sp in L:
            g=fo(s,w)
            for ch in t:d.text((x,y),ch,font=g,fill=c);x+=d.textlength(ch,font=g)+sp
            if lay is tx:print(t,round(x))
    sh=sh.filter(ImageFilter.GaussianBlur(bl));return Image.alpha_composite(Image.alpha_composite(im.convert('RGBA'),sh),tx).convert('RGB')
# banner: aproxima a casa para caber na faixa do celular
s=1.44*2576/2720;b=full.resize((round(2720*s),round(1530*s)),3);y0=round(700*1.44-508-6);print(b.size,y0)
b=b.crop((0,y0,2560,y0+1440)).filter(ImageFilter.UnsharpMask(2,60,2))
b=txt(b,[("AMBIENT",1375,536,92,800,8),("ALONE",1375,626,128,900,9),("Dark ambient from the last stations",1379,764,25,500,1.2)],18)
b.save('../Ambient-Alone-banner.jpg',quality=93);b.crop((507,508,2053,931)).save('strip.png');b.resize((960,540)).save('bmini.png')
c=full.resize((1280,720),3)
c=txt(c,[("THE LAST",262,70,74,900,1),("SIGNAL",262,146,100,900,1)],10);c.save('../Station-01-capa.jpg',quality=95)
