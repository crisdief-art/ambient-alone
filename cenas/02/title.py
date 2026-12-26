from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
F=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat*') if 'Italic' not in f][0]
f=ImageFont.truetype(F,66);f.set_variation_by_axes([800]);g=ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSansMono.ttf',recursive=True)[0],22)
im=Image.new('RGBA',(1920,1080));sh=Image.new('RGBA',(1920,1080))
def dr(d,c1):
    x=1190
    for ch in 'STATION 02': d.text((x,80),ch,font=f,fill=c1);x+=d.textlength(ch,font=f)+14
    d.text((1194,166),'LOG 0002. The lamp was on. No one was inside.',font=g,fill=c1)
dr(ImageDraw.Draw(sh),(0,0,0,200));sh=sh.filter(ImageFilter.GaussianBlur(8));dr(ImageDraw.Draw(im),(233,239,236,255));Image.alpha_composite(sh,im).save('title.png')
