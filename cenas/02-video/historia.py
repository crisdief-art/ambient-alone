"""Historia na tela da abertura: gera t1..t5.png. Montagem em historia.sh."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
F=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat*') if 'Italic' not in f][0]
f=ImageFont.truetype(F,44);f.set_variation_by_axes([600])
T=[["The reply did not come","from the towers."],["It came from here."],["You crossed the frozen lake","for two days to reach it."],["One line of footprints","led to the door.","None led away."],["The last entry in the log","has today's date."]]
for n,L in enumerate(T,1):
    a=Image.new('RGBA',(1920,1080));b=Image.new('RGBA',(1920,1080))
    for lay,c in((a,(0,0,0,215)),(b,(233,239,236,255))):
        d=ImageDraw.Draw(lay)
        for k,t in enumerate(L):
            assert 1190+d.textlength(t,font=f)<1860,(t,d.textlength(t,font=f)); d.text((1190,84+k*60),t,font=f,fill=c)
    Image.alpha_composite(a.filter(ImageFilter.GaussianBlur(9)),b).save(f't{n}.png')
