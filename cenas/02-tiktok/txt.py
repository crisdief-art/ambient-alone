from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
F=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat*') if 'Italic' not in f][0]
def fo(s,w):
    x=ImageFont.truetype(F,s);x.set_variation_by_axes([w]);return x
def faz(n,L,y):
    sh=Image.new('RGBA',(1080,1920));tx=Image.new('RGBA',(1080,1920))
    for lay,c in((sh,(2,8,16,235)),(tx,(242,245,247,255))):
        d=ImageDraw.Draw(lay);yy=y
        for t,s,w in L:
            f=fo(s,w);l=d.textlength(t,font=f);assert l<880,(t,l);d.text(((1080-l)/2-20,yy),t,font=f,fill=c);yy+=int(s*1.28)
    Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)),tx).save(n)
faz('x1.png',[("The reply did not",68,800),("come from the towers.",68,800)],430)
faz('x2.png',[("It came from here.",74,800)],430)
faz('x3.png',[("One line of footprints",62,800),("led to the door.",62,800),("None led away.",62,800)],430)
faz('x4.png',[("STATION 02",76,900),("Someone Answered",46,600)],1180)
faz('x5.png',[("Full 2 hours on YouTube",50,800),("Ambient Alone",64,900)],430)
