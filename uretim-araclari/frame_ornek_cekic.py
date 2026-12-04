from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
ID='/usr/share/fonts/opentype/inter/'
def f(name,s): return ImageFont.truetype(ID+name,s)
W,H=1080,1920
GOLD=(197,154,49)
TAGC={'TEHLİKE':(214,40,40),'DİKKAT':(25,25,25),'HAKKIN':(22,140,70),'DOĞRUSU':(22,140,70)}
ref=Image.open('sp26.png').convert('RGB')
sym=ref.crop((384,142,516,270))
def icon(size):
    sq=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(sq)
    d.rounded_rectangle((0,0,size-1,size-1),radius=int(size*0.2),fill=(250,248,243,255))
    s=sym.resize((int(size*0.74),int(size*0.72)),Image.LANCZOS); sq.paste(s,((size-s.width)//2,(size-s.height)//2+1))
    return sq
def wrap(d,text,font,maxw):
    out=[];cur=''
    for w in text.split():
        t=(cur+' '+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: out.append(cur); cur=w
    out.append(cur); return out
def shadow_text(im,xy,text,font,fill=(255,255,255)):
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+2,xy[1]+3),text,font=font,fill=(0,0,0,150))
    sh=sh.filter(ImageFilter.GaussianBlur(4)); im.alpha_composite(sh); ImageDraw.Draw(im).text(xy,text,font=font,fill=fill)
def grad():
    a=np.zeros((H,W),np.float32)
    y=np.arange(H)[:,None]
    a=np.maximum(a,np.clip((1150-y)/1150,0,1)**0.8*0.86)
    a=np.maximum(a,np.clip((y-1480)/440,0,1)**1.3*0.55)
    g=np.zeros((H,W,4),np.uint8); g[...,3]=(a*255).astype(np.uint8)
    return Image.fromarray(g)
G=grad()
def make(name,tag,head,sub=None):
    im=G.copy(); d=ImageDraw.Draw(im)
    im.alpha_composite(icon(92),(60,250))
    shadow_text(im,(172,262),'İşin Gündemi',f('Inter-Bold.otf',33))
    shadow_text(im,(172,304),'@isingundemi',f('Inter-Regular.otf',26),(235,235,235))
    ft=f('Inter-Bold.otf',26); tw=d.textlength(tag,font=ft)
    d.rounded_rectangle((60,380,60+tw+30,424),radius=8,fill=TAGC[tag]+(255,),outline=(255,255,255,90),width=2)
    d.text((75,385),tag,font=ft,fill=(255,255,255))
    fh=f('InterDisplay-ExtraBold.otf',68); y=446
    for l in wrap(d,head,fh,940): shadow_text(im,(58,y),l,fh); y+=80
    if sub:
        fs=f('InterDisplay-SemiBold.otf',42); y+=8
        for l in wrap(d,sub,fs,900): shadow_text(im,(60,y),l,fs,(240,240,240)); y+=54
    fa=f('Inter-Regular.otf',21); t='Yapay zeka ile oluşturulmuş canlandırma'
    d.text(((W-d.textlength(t,font=fa))/2,1868),t,font=fa,fill=(235,235,235,220))
    im.save(f'ov/{name}.png')
def card():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    x0,y0,x1,y1=60,1180,900,1512
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+8,x1,y1+8),radius=24,fill=(0,0,0,120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle((x0,y0,x1,y1),radius=24,fill=(246,244,239,255))
    s=sym.resize((92,89),Image.LANCZOS); im.paste(s,(x0+34,y0+36))
    d.text((x0+148,y0+28),'Birine gönder.',font=f('InterDisplay-ExtraBold.otf',58),fill=(30,30,30))
    d.text((x0+150,y0+100),'Şantiye önünden her gün geçen birine.',font=f('Inter-Medium.otf',30),fill=(70,70,70))
    d.line((x0+36,y0+190,x1-36,y0+190),fill=GOLD,width=4)
    d.text((x0+36,y0+212),'Alpay Oktay',font=f('Inter-Bold.otf',36),fill=(30,30,30))
    d.text((x0+36,y0+260),'A Sınıfı İş Güvenliği Uzmanı',font=f('Inter-Regular.otf',29),fill=(70,70,70))
    im.save('ov/card.png')

S=[('s1','DİKKAT','10. kattan düşerse?',None),
   ('s2','TEHLİKE','1 kg çekiç, 30 metre.',None),
   ('s3','TEHLİKE','Baret testinin 6 katı darbe.','Çekiç ~294 J. Baret testi 49 J. (EN 397)'),
   ('tr','DİKKAT','Doğrusu ne?',None),
   ('s5','DOĞRUSU','Malzemeyi bağla, geçidi koru.','Alet ipi, topuk levhası, file, korumalı yaya geçidi.')]
for a in S: make(*a)
card(); print('ok')
