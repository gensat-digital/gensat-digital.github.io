import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(14); tl=Timeline(4,tail=0.3)
GOLD=(255,214,60); BK=(40,45,60); WHT=(245,248,252); YEL=(255,190,60); RED=(230,50,80)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((150,190,240),(225,240,255),y/H))
    d.polygon([(0,1350),(300,1250),(700,1320),(W,1240),(W,H),(0,H)],fill=(240,248,255))
    return im.convert("RGBA")
BG=make_bg()
def snow(d,t):
    random.seed(99)
    for k in range(60): x=(random.randint(0,W)+t*30*random.uniform(0.5,1.5))%W; y=(random.randint(0,H)+t*120*random.uniform(0.6,1.4))%H; d.ellipse([x-5,y-5,x+5,y+5],fill=(255,255,255,200))
def pinguino(d,cx,cy,s,t,egg=False,blink=False,sway=0):
    cx+=sway
    d.ellipse([cx-140*s,cy-260*s,cx+140*s,cy+260*s],fill=BK,outline=OUT,width=7)
    d.ellipse([cx-100*s,cy-170*s,cx+100*s,cy+240*s],fill=WHT)
    d.ellipse([cx-95*s,cy-340*s,cx+95*s,cy-160*s],fill=BK,outline=OUT,width=7)
    for k in (-1,1): d.ellipse([cx+k*70*s-30*s,cy-220*s,cx+k*70*s+30*s,cy-150*s],fill=YEL)
    d.polygon([(cx-15*s,cy-250*s),(cx+15*s,cy-250*s),(cx,cy-200*s)],fill=(240,140,60),outline=OUT)
    for k in (-1,1):
        ex,ey=cx+k*40*s,cy-275*s
        if blink: d.line([(ex-10*s,ey),(ex+10*s,ey)],fill="white",width=5)
        else: d.ellipse([ex-11*s,ey-11*s,ex+11*s,ey+11*s],fill="white"); d.ellipse([ex-5*s,ey-5*s,ex+5*s,ey+5*s],fill=OUT)
    for k in (-1,1): d.polygon([(cx+k*130*s,cy-120*s),(cx+k*190*s,cy+80*s),(cx+k*120*s,cy+40*s)],fill=BK,outline=OUT)
    for k in (-1,1): d.ellipse([cx+k*55*s-50*s,cy+235*s,cx+k*55*s+50*s,cy+275*s],fill=(240,140,60),outline=OUT,width=4)
    if egg:
        d.ellipse([cx-70*s,cy+150*s,cx+70*s,cy+262*s],fill=(255,225,150),outline=OUT,width=6)
        d.chord([cx-105*s,cy+110*s,cx+105*s,cy+190*s],0,180,fill=(215,220,230),outline=OUT,width=5)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_hue=tl.wt("huevo",1); t_pie=tl.wt("piel",1); t_jun=tl.wt("juntan",2); t_tur=tl.wt("turnando",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.6)%3.0)<0.12
    label(d,"Animal del día #8",540,170,44,fill=(255,255,255))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"¡2 MESES",540,330,int(140*a),fill=GOLD); label(d,"SIN COMER!",540,480,int(120*a),fill="white")
        pinguino(d,540,1030,1.1,t,egg=True,blink=blink,sway=8*math.sin(t*2))
        label(d,"cuidando el HUEVO",540,1440,70,fill="white")
    elif i==1:
        label(d,"PINGÜINO EMPERADOR",540,330,84,fill="white")
        pinguino(d,540,1000,1.15,t,egg=t>t_hue-0.3,blink=blink)
        if t>t_pie-0.3: a=min(1.1,back((t-t_pie+0.3)/0.4)); label(d,"huevo sobre las patas",540,1440,int(64*a),fill="white")
    elif i==2:
        label(d,"¡SE JUNTAN",540,330,120,fill="white"); label(d,"CONTRA EL FRÍO!",540,460,96,fill=GOLD)
        pos=[(260,950),(540,920),(820,950),(400,1150),(680,1150)]
        nshow=5 if t>t_jun-0.3 else 1
        for k,(x,y) in enumerate(pos[:nshow]):
            off=0
            if t>t_tur-0.3 and k==0: off=lerp(0,560,ease((t-t_tur+0.3)/1.2))
            pinguino(d,x+off,y,0.55,t,blink=blink)
        if t>t_tur-0.3: a=min(1.1,back((t-t_tur+0.3)/0.4)); label(d,"¡y se turnan!",540,1420,int(76*a),fill="white")
    snow(d,t)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"wind",0.5),(0.4,"squeak",0.5),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_hue,"pop",0.5),(t_jun,"wind",0.5),(t_tur,"ding",0.5),(tl.SC[3][0]-0.2,"squeak",0.6)]
build_audio_video(tl,fx,"sabias_que_pinguino.mp4"); print("ok",round(tl.TOTAL,1))
