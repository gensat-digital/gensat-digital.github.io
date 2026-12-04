import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(1933); tl=Timeline(4)
GOLD=(255,214,60); RED=(220,50,60)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((235,215,170),(200,160,110),y/H))
    for x in range(0,W,90): d.line([(x,0),(x,H)],fill=(215,190,140),width=2)
    return im.convert("RGBA")
BG=make_bg()
def calendar(d,cx,cy,s,day,month,year):
    d.rounded_rectangle([cx-170*s,cy-190*s,cx+170*s,cy+190*s],int(24*s),fill="white",outline=OUT,width=8)
    d.rounded_rectangle([cx-170*s,cy-190*s,cx+170*s,cy-90*s],int(24*s),fill=RED,outline=OUT,width=8)
    d.text((cx,cy-140*s),month,font=F(int(52*s)),fill="white",anchor="mm"); d.text((cx,cy+10*s),day,font=F(int(150*s)),fill=OUT,anchor="mm"); d.text((cx,cy+130*s),year,font=F(int(50*s)),fill=(120,100,90),anchor="mm")
def barrel(d,x,y,s):
    d.rounded_rectangle([x-80*s,y-110*s,x+80*s,y+110*s],int(40*s),fill=(170,110,60),outline=OUT,width=6)
    for k in (-60,0,60): d.line([(x-80*s,y+k*s),(x+80*s,y+k*s)],fill=(90,90,100),width=int(10*s))
def stampbox(d,x,y,txt,a,col=RED):
    s=min(1.15,back(a)); f=F(int(110*s)); w=d.textlength(txt,font=f)
    d.rounded_rectangle([x-w/2-30,y-80*s,x+w/2+30,y+80*s],20,outline=col,width=12); d.text((x,y),txt,font=f,fill=col,anchor="mm")
def utah(d,x,y,s,col):
    d.polygon([(x-120*s,y-160*s),(x-10*s,y-160*s),(x-10*s,y-90*s),(x+120*s,y-90*s),(x+120*s,y+160*s),(x-120*s,y+160*s)],fill=col,outline=OUT)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_acabo=tl.wt("acabó",0); t_seca=tl.wt("seca",0)
t_trece=tl.wt("trece",1); t_proh=tl.wt("prohibido",1); t_Proh=tl.wt("Prohibición",1)
t_quien=tl.wt("quién",2); t_utah=tl.wt("Utah",2); t_36=tl.wt("treinta",2); t_ult=tl.wt("último",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i==0:
        title_sabias(d,t,200); label(d,"Un día como hoy · 1933",540,360,58,fill=GOLD)
        calendar(d,540,860,1.3,"5","DIC","1933")
        if t>t_acabo: a=(t-t_acabo)/0.35; stampbox(d,540,1300,"¡SE ACABÓ!",a,(40,150,80))
    elif i==1:
        label(d,"La Prohibición",540,300,96,fill="white")
        for k in range(3): barrel(d,300+k*240,1000,1.0)
        if t>t_proh: stampbox(d,540,1000,"PROHIBIDO",(t-t_proh)/0.35)
        if t>t_trece:
            k=ease((t-t_trece)/1.2); yr=1920+int(13*k)
            d.rounded_rectangle([190,1250,890,1430],40,fill="white",outline=OUT,width=8); d.text((540,1340),f"1920 → {yr}" if False else f"1920 - {yr}",font=F(84),fill=OUT,anchor="mm")
            if k>=1: label(d,"¡13 años!",540,1180,80,fill=GOLD)
    elif i==2:
        label(d,"¿Quién dio el voto final?",540,300,72,fill="white")
        cnt=int(36*ease((t-t_quien)/(max(0.5,t_36-t_quien)))) if t>t_quien else 0
        for j in range(36):
            x=150+(j%9)*98; y=470+(j//9)*98
            col=(46,170,90) if j<cnt else (230,225,215)
            if j==35 and t>t_utah: col=GOLD
            d.rounded_rectangle([x-40,y-40,x+40,y+40],14,fill=col,outline=OUT,width=4)
        if t>t_utah:
            a=min(1.1,back((t-t_utah)/0.45)); utah(d,540,1180,1.1*a,GOLD); label(d,"UTAH",540,1200,int(80*a),fill="white")
        if t>t_36: a=min(1.1,back((t-t_36)/0.4)); label(d,"Estado #36",540,1440,int(84*a),fill=(220,50,60))
    else:
        calendar(d,540,1100,1.0,"5","DIC","1933"); cta(d,t,tl,3)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(t_acabo,"gavel",0.6),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_proh,"gavel",0.5),(t_trece,"ding",0.4),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_utah,"fanfare",0.5),(t_36,"ding",0.5),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.wt("suscr",3),"ding",0.5),(tl.wt("like",3),"pop",0.6),(tl.wt("comenta",3),"pop",0.6),(tl.wt("comparte",3),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_prohibicion.mp4"); print("ok",round(tl.TOTAL,1))
