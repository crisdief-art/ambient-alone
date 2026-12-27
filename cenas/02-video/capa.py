# capa da Station 02: quadro da cena nova, mais claro e com contraste
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import glob,sys
F=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat*') if 'Italic' not in f][0]
def fo(s,w):
    x=ImageFont.truetype(F,s);x.set_variation_by_axes([w]);return x
c=Image.open(sys.argv[1]).convert('RGB').resize((1280,720),3)
c=ImageEnhance.Color(ImageEnhance.Brightness(ImageEnhance.Contrast(c).enhance(1.32)).enhance(1.20)).enhance(1.18).filter(ImageFilter.UnsharpMask(1.6,70,2)).convert('RGBA')
sh=Image.new('RGBA',c.size);tx=Image.new('RGBA',c.size)
for lay,cor in((sh,(2,6,6,235)),(tx,(243,244,240,255))):
    d=ImageDraw.Draw(lay)
    for t,y in(("SOMEONE",40),("ANSWERED",112)):d.text((776,y),t,font=fo(72,900),fill=cor)
Image.alpha_composite(Image.alpha_composite(c,sh.filter(ImageFilter.GaussianBlur(10))),tx).convert('RGB').save(sys.argv[2],quality=95)
