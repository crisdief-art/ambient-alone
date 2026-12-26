from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import glob
F=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat*') if 'Italic' not in f][0]
def fo(s,w):
    x=ImageFont.truetype(F,s);x.set_variation_by_axes([w]);return x
c=Image.open('full.png').resize((1280,720),3);c=ImageEnhance.Brightness(ImageEnhance.Contrast(c).enhance(1.18)).enhance(1.22).convert('RGBA')
sh=Image.new('RGBA',c.size);tx=Image.new('RGBA',c.size)
for lay,cor in((sh,(2,6,6,235)),(tx,(243,244,240,255))):
    d=ImageDraw.Draw(lay)
    for t,x,y,s in(("SOMEONE",790,44,68),("ANSWERED",790,112,68)):
        d.text((x,y),t,font=fo(s,900),fill=cor)
        if lay is tx:print(t,x+d.textlength(t,font=fo(s,900)))
Image.alpha_composite(Image.alpha_composite(c,sh.filter(ImageFilter.GaussianBlur(10))),tx).convert('RGB').save('../Station-02-capa.jpg',quality=95)
