import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(151); tl=Timeline(4)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((90,60,110),(160,100,80),y/H))
    for x in (90,990):
        d.rectangle([x-50,300,x+50,1500],fill=(200,180,150),outline=OUT,width=6)
        d.rectangle([x-70,280,x+70,320],fill=(220,200,170),outline=OUT,width=5)
    d.polygon([(300,260),(540,120),(780,260)],fill=(200,180,150),outline=OUT); d.ellipse([480,170,600,250],fill=(150,200,240),outline=OUT,width=5)
    d.rectangle([0,1500,W,H],fill=(150,40,50)); d.rectangle([380,1500,700,H],fill=(200,60,60))
    return im.convert("RGBA")
BG=make_bg()
SKIN=(245,210,180)
def crown(d,x,y,s,shine=0):
    d.polygon([(x-80*s,y+30*s),(x-90*s,y-50*s),(x-45*s,y-10*s),(x,y-70*s),(x+45*s,y-10*s),(x+90*s,y-50*s),(x+80*s,y+30*s)],fill=(255,205,60),outline=OUT)
    d.rectangle([x-80*s,y+10*s,x+80*s,y+35*s],fill=(240,180,40),outline=OUT,width=4)
    for k in (-50,0,50): d.ellipse([x+k*s-10*s,y+12*s,x+k*s+10*s,y+32*s],fill=(220,50,60))
    if shine>0:
        for k in range(6): a=k*1.05; sparkle(d,x+110*s*math.cos(a),y+90*s*math.sin(a)-20*s,14*s)
def napoleon(im,cx,cy,s,t,blink=False,arms_up=0,crowned=False,hat=True):
    d=ImageDraw.Draw(im)
    d.rounded_rectangle([cx-140*s,cy+120*s,cx+140*s,cy+440*s],int(50*s),fill=(40,60,130),outline=OUT,width=8)
    d.rectangle([cx-30*s,cy+120*s,cx+30*s,cy+440*s],fill="white"); 
    for k in range(4): d.ellipse([cx-50*s,cy+170*s+k*60*s,cx-36*s,cy+184*s+k*60*s],fill=(255,205,60))
    for k in (-1,1): d.rounded_rectangle([cx+k*140*s-30*s,cy+125*s,cx+k*140*s+30*s,cy+160*s],8,fill=(255,205,60))
    d.ellipse([cx-115*s,cy-130*s,cx+115*s,cy+125*s],fill=SKIN,outline=OUT,width=8)
    d.chord([cx-118*s,cy-140*s,cx+118*s,cy+20*s],180,360,fill=(60,40,30))
    d.polygon([(cx-30*s,cy-130*s),(cx+10*s,cy-60*s),(cx+40*s,cy-125*s)],fill=(60,40,30))
    for k in (-1,1):
        ex,ey=cx+k*42*s,cy-5*s
        if blink: d.arc([ex-20*s,ey-8*s,ex+20*s,ey+14*s],200,340,fill=OUT,width=6)
        else: d.ellipse([ex-18*s,ey-20*s,ex+18*s,ey+20*s],fill="white",outline=OUT,width=5); d.ellipse([ex-8*s,ey-8*s,ex+10*s,ey+14*s],fill=(30,20,40))
    d.arc([cx-30*s,cy+50*s,cx+30*s,cy+85*s],20,160,fill=OUT,width=6)
    if hat and not crowned:
        d.chord([cx-190*s,cy-230*s,cx+190*s,cy-40*s],180,360,fill=(25,25,35),outline=OUT,width=7)
        d.ellipse([cx-25*s,cy-120*s,cx+25*s,cy-80*s],fill=(220,50,60))
    for k in (-1,1):
        sx,sy=cx+k*140*s,cy+170*s
        if arms_up>0:
            hx,hy=cx+k*70*s,lerp(cy+300*s,cy-180*s,arms_up)
        else: hx,hy=sx+k*20*s,cy+340*s
        d.line([(sx,sy),(hx,hy)],fill=(40,60,130),width=int(50*s)); d.ellipse([hx-26*s,hy-26*s,hx+26*s,hy+26*s],fill=SKIN,outline=OUT,width=5)
def pope(im,cx,cy,s,t,blink=False):
    d=ImageDraw.Draw(im)
    d.rounded_rectangle([cx-120*s,cy+110*s,cx+120*s,cy+440*s],int(50*s),fill="white",outline=OUT,width=7)
    d.ellipse([cx-100*s,cy-110*s,cx+100*s,cy+110*s],fill=SKIN,outline=OUT,width=7)
    d.polygon([(cx-80*s,cy-90*s),(cx,cy-260*s),(cx+80*s,cy-90*s)],fill="white",outline=OUT); d.line([(cx,cy-230*s),(cx,cy-110*s)],fill=(255,205,60),width=8)
    for k in (-1,1):
        ex,ey=cx+k*35*s,cy
        if blink: d.arc([ex-16*s,ey-6*s,ex+16*s,ey+12*s],200,340,fill=OUT,width=5)
        else: d.ellipse([ex-14*s,ey-16*s,ex+14*s,ey+16*s],fill="white",outline=OUT,width=4); d.ellipse([ex-6*s,ey-6*s,ex+8*s,ey+10*s],fill=(30,20,40))
    d.ellipse([cx-18*s,cy+45*s,cx+18*s,cy+75*s],fill=(120,40,50))
def ruler(d,x,y0,y1,marks):
    d.rounded_rectangle([x-50,y1,x+50,y0],10,fill=(250,230,170),outline=OUT,width=6)
    for k in range(0,int((y0-y1)/30)+1): yy=y0-k*30; d.line([(x-50,yy),(x-(20 if k%5 else 0),yy)],fill=OUT,width=3)
    for yy,txt in marks: d.line([(x-50,yy),(x+260,yy)],fill=(220,50,60),width=5); label(d,txt,x+260,yy-40,52,fill="white")
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_sab=tl.wt("sabías",0); t_mismo=tl.wt("mismo?",0); t_papa=tl.wt("Papa,",1); t_tomo=tl.wt("tomó",1); t_puso=tl.wt("puso",1)
t_bajo=tl.wt("bajito:",2); t_169=tl.wt("sesenta",2); t_car=tl.wt("caricaturas",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    blink=((t+0.7)%3.3)<0.13
    if i==0:
        title_sabias(d,t,200); label(d,"Un día como hoy · 1804",540,360,58,fill=(255,214,60))
        crowned=t>t_mismo
        napoleon(im,540,900,1.2,t,blink,crowned=crowned); d=ImageDraw.Draw(im,"RGBA")
        if crowned: crown(d,540,900-1.2*190,1.1,1)
    elif i==1:
        label(d,"Notre Dame, París",540,300,80,fill="white")
        pope(im,820,1000,0.85,t,blink)
        up=ease((t-t_tomo)/0.8) if t>t_tomo else 0; down=ease((t-t_puso)/0.6) if t>t_puso else 0
        a=up*(1-down)
        napoleon(im,380,950,1.0,t,blink,arms_up=max(a,0.0001) if t>t_tomo and down<1 else 0,crowned=down>=1,hat=False); d=ImageDraw.Draw(im,"RGBA")
        cy=lerp(lerp(1300,950-280,up),950-190,down) if t>t_tomo else 1300
        if t>t_papa-0.5 or t>t_tomo: crown(d,380,cy,1.0,down)
        if t>t_puso: label(d,"¡Él mismo!",540,460,int(100*min(1.1,back((t-t_puso)/0.4))),fill=(255,214,60))
    elif i==2:
        label(d,"¿Napoleón bajito?",540,300,96,fill=(255,214,60))
        ruler(d,250,1500,700,[(1500-int(min(1,(t-t_169)/0.6 if t>t_169 else 0)*0.0+700),"")] if False else [])
        h=ease((t-t_169)/0.8) if t>t_169 else 0
        top=lerp(1500,820,h)
        ruler(d,220,1500,760,[(top,"1.69 m")] if h>0.5 else [])
        napoleon(im,640,1000,0.95,t,blink,crowned=True); d=ImageDraw.Draw(im,"RGBA"); crown(d,640,1000-0.95*190,0.85)
        if t>t_car:
            a=min(1.1,back((t-t_car)/0.4)); d.rounded_rectangle([560,560,1000,720],24,fill=(250,245,230),outline=OUT,width=6)
            d.text((780,610),"Caricatura",font=F(int(40*a)),fill=OUT,anchor="mm"); d.text((780,670),"enemiga",font=F(int(40*a)),fill=(200,40,50),anchor="mm")
        label(d,"Normal para su época",540,1450,64,fill="white") if h>0.9 else None
    else:
        napoleon(im,540,1150,0.75,t,blink,crowned=True); d=ImageDraw.Draw(im,"RGBA"); crown(d,540,1150-0.75*190,0.7)
        cta(d,t,tl,3)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(t_mismo,"fanfare",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_tomo,"twinkle",0.5),(t_puso,"fanfare",0.6),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_169,"ding",0.5),(t_car,"boing",0.45),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.wt("suscr",3),"ding",0.5),(tl.wt("like",3),"pop",0.6),(tl.wt("comenta",3),"pop",0.6),(tl.wt("comparte",3),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_napoleon.mp4"); print("ok",round(tl.TOTAL,1))
