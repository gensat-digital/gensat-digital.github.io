import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(503); tl=Timeline(4)
BL=(15,71,175); GOLD=(255,214,60)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((120,200,250),(255,200,150),y/H))
    d.rectangle([0,1480,W,H],fill=(90,160,80))
    return im.convert("RGBA")
BG=make_bg()
def flag(d,cx,cy,w,t):
    h=w*0.56
    for k in range(40):
        x0=cx-w/2+k*w/40; off=10*math.sin(t*4+k*0.3)*(k/40)
        for j,col in enumerate([BL,(250,250,250),BL]): d.rectangle([x0,cy-h/2+j*h/3+off,x0+w/40+1,cy-h/2+(j+1)*h/3+off],fill=col)
    off=10*math.sin(t*4+6)*0.5; d.ellipse([cx-w*0.07,cy-w*0.07+off,cx+w*0.07,cy+w*0.07+off],outline=GOLD,width=5); d.polygon([(cx,cy-w*0.045+off),(cx-w*0.04,cy+w*0.03+off),(cx+w*0.04,cy+w*0.03+off)],fill=(60,150,80))
    d.line([(cx-w/2,cy-h/2),(cx-w/2,cy+h/2+260)],fill=OUT,width=10)
def volcano(d,cx,base,s,smoke=0,t=0):
    d.polygon([(cx-170*s,base),(cx-45*s,base-200*s),(cx+45*s,base-200*s),(cx+170*s,base)],fill=(120,95,80),outline=OUT)
    d.polygon([(cx-45*s,base-200*s),(cx-20*s,base-160*s),(cx,base-190*s),(cx+20*s,base-160*s),(cx+45*s,base-200*s)],fill=(240,120,50))
    for k in range(int(smoke*4)):
        r=(30+k*14)*s; y=base-230*s-k*55*s-((t*30)%20)*s; d.ellipse([cx-r+k*10*s,y-r,cx+r+k*10*s,y+r],fill=(170,170,175,200))
def hut(d,x,y,s):
    d.rectangle([x-60*s,y-70*s,x+60*s,y],fill=(200,160,110),outline=OUT,width=4); d.polygon([(x-80*s,y-70*s),(x,y-140*s),(x+80*s,y-70*s)],fill=(190,150,60),outline=OUT)
def pot(d,x,y,s,beans=0):
    d.chord([x-110*s,y-110*s,x+110*s,y+110*s],0,180,fill=(180,90,50),outline=OUT,width=6); d.rectangle([x-115*s,y-14*s,x+115*s,y+6*s],fill=(160,75,40),outline=OUT,width=5)
    for k in range(int(beans*14)): rr=random.Random(k); bx=x-80*s+rr.random()*160*s; by=y-30*s-rr.random()*25*s; d.ellipse([bx-14*s,by-9*s,bx+14*s,by+9*s],fill=(70,30,30),outline=OUT,width=2)
def pupusa(d,x,y,s):
    d.ellipse([x-110*s,y-60*s,x+110*s,y+60*s],fill=(240,210,150),outline=OUT,width=6)
    for k in range(5):
        rr=random.Random(k+9); px=x-70*s+rr.random()*120*s; py=y-30*s+rr.random()*40*s; d.ellipse([px,py,px+22*s,py+15*s],fill=(200,150,90))
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_peq=tl.wt("pequeño",0); t_volc=tl.wt("volcanes",0); t_veinte=tl.wt("veinte",0)
t_joya=tl.wt("Joya",1); t_enterr=tl.wt("enterrado",1); t_ceniza=tl.wt("ceniza",1); t_ollas=tl.wt("ollas",1)
t_pup=tl.wt("pupusas",2); t_dia=tl.wt("Día",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i==0:
        thanks(d,t,"@MariaGarcia-jw5jq",3.2)
        title_sabias(d,t-3.0,200) if t>3.0 else None
        flag(d,560,760,380,t)
        if t>t_peq: a=min(1.1,back((t-t_peq)/0.4)); label(d,"El país más pequeño",540,1080,int(62*a),fill="white"); label(d,"de Centroamérica",540,1160,int(62*a),fill="white")
        if t>t_volc-0.3:
            cnt=int(20*ease((t-t_volc+0.3)/1.4))
            for j in range(min(cnt,6)): volcano(d,130+j*165,1480,0.55,0.5,t)
            label(d,f"+{cnt} volcanes",540,1310,80,fill=GOLD)
    elif i==1:
        label(d,"Joya de Cerén",540,300,90,fill="white"); label(d,"«la Pompeya de América»",540,400,56,fill=GOLD)
        sm=ease((t-t_enterr)/1.0) if t>t_enterr else 0.3
        volcano(d,820,1480,1.4,sm*2,t)
        for x in (180,380): hut(d,x,1480,1.0)
        if t>t_ceniza:
            a=ease((t-t_ceniza)/1.2); d.rectangle([0,1480-200*a,600,1480],fill=(150,145,140,230))
        if t>t_ollas: a=min(1.1,back((t-t_ollas)/0.45)); pot(d,300,1000,1.2*a,1); label(d,"¡Frijoles de hace 1,400 años!",540,1220,int(54*a),fill="white")
    elif i==2:
        label(d,"Tierra de pupusas",540,320,92,fill=GOLD)
        d.ellipse([140,760,940,1100],fill=(60,60,70),outline=OUT,width=8)
        for k in range(3):
            a=back((t-t_pup-k*0.25)/0.4)
            if a>0.02: pupusa(d,330+k*210,930+6*math.sin(t*4+k),min(a,1.1))
        if t>t_dia: a=min(1.1,back((t-t_dia)/0.45)); d.rounded_rectangle([120,1220,960,1420],40,fill="white",outline=OUT,width=8); d.text((540,1280),"Día Nacional",font=F(int(60*a)),fill=OUT,anchor="mm"); d.text((540,1360),"de la Pupusa · noviembre",font=F(int(52*a)),fill=(220,60,90),anchor="mm")
    else:
        flag(d,540,1050,520,t); cta(d,t,tl,3)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"twinkle",0.5),(3.0,"pop",0.5),(t_volc,"rumble",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_enterr,"rumble",0.5),(t_ollas,"ding",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_pup,"pop",0.6),(t_dia,"fanfare",0.4),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.wt("suscr",3),"ding",0.5),(tl.wt("like",3),"pop",0.6),(tl.wt("comenta",3),"pop",0.6),(tl.wt("comparte",3),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_salvador.mp4"); print("ok",round(tl.TOTAL,1))
