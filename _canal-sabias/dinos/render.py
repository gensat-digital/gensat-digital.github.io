import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(141); tl=Timeline(5); USER="@MariaGarcia-jw5jq"
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((255,200,140),(250,150,110),min(1,y/1300)))
    d.ellipse([760,170,940,350],fill=(255,240,160))
    d.polygon([(0,1150),(200,900),(380,1150)],fill=(170,110,90),outline=OUT); d.polygon([(250,1150),(470,820),(700,1150)],fill=(190,125,100),outline=OUT)
    d.polygon([(480,900),(520,860),(560,900)],fill=(255,120,60))
    d.ellipse([-300,1100,W+300,2100],fill=(120,170,80),outline=OUT,width=8)
    for x in (120,950):
        d.rectangle([x-14,1050,x+14,1220],fill=(120,80,50),outline=OUT,width=4)
        for a in range(6): ang=math.radians(200+a*28); d.line([(x,1050),(x+120*math.cos(ang),1050+60*math.sin(ang))],fill=(60,140,70),width=18)
    return im.convert("RGBA")
BG=make_bg()
GREEN=(110,180,90); GD=(80,140,70)
def trex(im,cx,cy,s,t,blink=False,roar=0,flip=False):
    d=ImageDraw.Draw(im); f=-1 if flip else 1
    d.polygon([(cx-120*s*f,cy+20*s),(cx-360*s*f,cy+120*s+15*s*math.sin(t*3)),(cx-120*s*f,cy+100*s)],fill=GREEN,outline=OUT)
    for lx in (-60,50):
        x=cx+lx*s*f; d.rounded_rectangle([x-35*s,cy+60*s,x+35*s,cy+250*s],int(30*s),fill=GD,outline=OUT,width=7)
        d.rounded_rectangle([x-50*s,cy+230*s,x+55*s,cy+265*s],int(14*s),fill=GD,outline=OUT,width=6)
    d.ellipse([cx-170*s,cy-120*s,cx+150*s,cy+150*s],fill=GREEN,outline=OUT,width=9)
    d.ellipse([cx-90*s,cy-20*s,cx+110*s,cy+130*s],fill=(200,230,150))
    for k in range(5): d.polygon([(cx-140*s*f+k*45*s*f,cy-110*s+k*-8*s),(cx-120*s*f+k*45*s*f,cy-150*s+k*-8*s),(cx-100*s*f+k*45*s*f,cy-108*s+k*-8*s)],fill=(240,170,60),outline=OUT)
    hx,hy=cx+150*s*f,cy-170*s
    d.rounded_rectangle([hx-120*s,hy-90*s,hx+150*s,hy+60*s+roar*40*s],int(60*s),fill=GREEN,outline=OUT,width=8)
    if roar>0.1: d.rectangle([hx-10*s,hy+20*s,hx+140*s,hy+40*s+roar*40*s],fill=(150,40,60))
    for k in range(5): x=hx+k*28*s; d.polygon([(x,hy+18*s),(x+12*s,hy+40*s),(x+24*s,hy+18*s)],fill="white",outline=OUT)
    ex,ey=hx-20*s,hy-35*s
    if blink: d.arc([ex-26*s,ey-10*s,ex+26*s,ey+18*s],200,340,fill=OUT,width=7)
    else: d.ellipse([ex-28*s,ey-30*s,ex+28*s,ey+30*s],fill="white",outline=OUT,width=6); d.ellipse([ex-10*s,ey-14*s,ex+18*s,ey+20*s],fill=(30,20,40)); d.ellipse([ex-4*s,ey-10*s,ex+6*s,ey])
    d.ellipse([ex+30*s,ey+20*s,ex+70*s,ey+40*s],fill=(240,140,140))
    for k in (0,1): d.line([(cx+70*s*f,cy-30*s+k*25*s),(cx+115*s*f,cy+5*s+k*25*s)],fill=GD,width=int(16*s))
def stego(im,cx,cy,s,t,blink=False):
    d=ImageDraw.Draw(im); C=(150,170,210); CD=(110,130,180)
    for k in range(7):
        x=cx-180*s+k*60*s; h=(60+40*math.sin(k/6*math.pi))*s
        d.polygon([(x-30*s,cy-90*s),(x,cy-90*s-h),(x+30*s,cy-90*s)],fill=(230,110,90),outline=OUT)
    d.polygon([(cx-220*s,cy),(cx-380*s,cy+40*s),(cx-220*s,cy+70*s)],fill=C,outline=OUT)
    for k in range(2): d.line([(cx-360*s,cy+40*s),(cx-400*s,cy+10*s-k*30*s)],fill="white",width=int(10*s))
    for lx in (-140,-60,70,150): x=cx+lx*s; d.rounded_rectangle([x-25*s,cy+40*s,x+25*s,cy+180*s],int(18*s),fill=CD,outline=OUT,width=6)
    d.ellipse([cx-240*s,cy-110*s,cx+220*s,cy+110*s],fill=C,outline=OUT,width=8)
    hx,hy=cx+250*s,cy+20*s; d.ellipse([hx-60*s,hy-45*s,hx+70*s,hy+45*s],fill=C,outline=OUT,width=6)
    if blink: d.arc([hx-5*s,hy-20*s,hx+25*s,hy],200,340,fill=OUT,width=5)
    else: d.ellipse([hx-5*s,hy-25*s,hx+25*s,hy+5*s],fill="white",outline=OUT,width=4); d.ellipse([hx+5*s,hy-18*s,hx+20*s,hy],fill=OUT)
def chicken(im,cx,cy,s,t,blink=False):
    d=ImageDraw.Draw(im)
    for lx in (-30,30): d.line([(cx+lx*s,cy+90*s),(cx+lx*s,cy+170*s)],fill=(240,170,50),width=int(10*s))
    d.ellipse([cx-120*s,cy-80*s,cx+110*s,cy+120*s],fill="white",outline=OUT,width=7)
    d.ellipse([cx+20*s,cy-190*s,cx+150*s,cy-50*s],fill="white",outline=OUT,width=7)
    for k in range(3): d.ellipse([cx+50*s+k*28*s,cy-225*s,cx+85*s+k*28*s,cy-180*s],fill=(220,50,50),outline=OUT,width=4)
    d.polygon([(cx+148*s,cy-130*s),(cx+200*s,cy-110*s),(cx+148*s,cy-95*s)],fill=(240,170,50),outline=OUT)
    d.ellipse([cx+120*s,cy-95*s,cx+150*s,cy-55*s],fill=(220,50,50))
    if blink: d.arc([cx+85*s,cy-140*s,cx+115*s,cy-120*s],200,340,fill=OUT,width=5)
    else: d.ellipse([cx+88*s,cy-145*s,cx+115*s,cy-115*s],fill=OUT)
def timeline(d,t,k_st,k_tr,k_us):
    y=700; x0,x1=170,960; d.rounded_rectangle([x0,y-12,x1,y+12],12,fill="white",outline=OUT,width=5)
    pos={"st":x0+60,"tr":x0+40+(x1-x0-80)*(84/150),"us":x1-40}
    for key,k,lab,sub,col in [("st",k_st,"Estegosaurio","150 m. a.",(150,170,210)),("tr",k_tr,"T. rex","66 m. a.",GREEN),("us",k_us,"Tú","hoy",(255,214,60))]:
        if k<=0: continue
        a=min(1.1,back(k)); x=pos[key]
        d.ellipse([x-26*a,y-26*a,x+26*a,y+26*a],fill=col,outline=OUT,width=6); label(d,lab,x,y-90,int(58*a),fill="white"); label(d,sub,x,y+80,int(48*a),fill=OUT,stroke="white")
    return pos
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_sab=tl.wt("sabías",0); t_est=tl.wt("Estegosaurio",1); t_tr=tl.wt("rex",2); t_us=tl.wt("nosotros",2); t_aves=tl.wt("aves",3); t_gal=tl.wt("gallina",3)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    blink=((t+0.7)%3.3)<0.13; bob=8*math.sin(t*2.2); pop=back((t-0.15)/0.5)
    if i==0:
        trex(im,380,1180+bob,max(0.01,0.85*pop) if t<0.8 else 0.85,t,blink,roar=max(0,math.sin((t-0.2)*5)) if 0.2<t<0.9 else 0)
        stego(im,800,1330,0.45,t,blink); d=ImageDraw.Draw(im,"RGBA")
        thanks(d,t,USER,t_sab-0.3)
        if t>t_sab-0.1: title_sabias(d,t-(t_sab-0.1))
    elif i in (1,2):
        k_st=(t-t_est+0.2)/0.4 if t>t_est-0.2 else 0
        k_tr=(t-t_tr+0.2)/0.4 if t>t_tr-0.2 else 0
        k_us=(t-t_us+0.2)/0.4 if t>t_us-0.2 else 0
        pos=timeline(d,t,k_st,k_tr,k_us)
        if i==2 and k_tr>0:
            a=ease((t-t_tr)/0.8); label(d,"80 millones",(pos["st"]+pos["tr"])/2,540,int(56*max(0.1,a)),fill=(255,110,110))
        if k_us>0:
            a=ease((t-t_us)/0.8); label(d,"66 millones",(pos["tr"]+pos["us"])/2,540,int(56*max(0.1,a)),fill=(255,214,60))
        stego(im,280,1250,0.6,t,blink)
        if k_tr>0: trex(im,720,1180+bob,0.6,t,blink)
        d=ImageDraw.Draw(im,"RGBA")
        label(d,"Línea del tiempo",540,300,80,fill="white")
    elif i==3:
        label(d,"¡Siguen vivos!",540,300,100,fill=(255,214,60)); label(d,"Las aves son dinosaurios",540,420,64)
        trex(im,300,1150+bob,0.6,t,blink)
        if t>t_aves-0.2:
            a=min(1.1,back((t-t_aves+0.2)/0.5)); chicken(im,800,1250+bob,0.9*a,t,blink); d=ImageDraw.Draw(im,"RGBA")
        if t>t_gal: d=ImageDraw.Draw(im,"RGBA"); heart(d,560,700+10*math.sin(t*4),100); label(d,"¡Parientes!",560,840,80,fill=(255,110,160))
    else:
        trex(im,380,1260+bob,0.6,t,blink); chicken(im,820,1360,0.6,t,blink); d=ImageDraw.Draw(im,"RGBA")
        cta(d,t,tl,4)
    d=ImageDraw.Draw(im,"RGBA"); subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(0.25,"roar",0.6),(t_sab,"whoosh",0.35),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_est,"pop",0.5),(t_tr,"roar",0.5),(t_us,"ding",0.5),(tl.SC[3][0]-0.3,"whoosh",0.4),(t_aves,"cluck",0.6),(t_gal,"twinkle",0.5),(tl.SC[4][0]-0.3,"whoosh",0.4),(tl.wt("suscr",4),"ding",0.5),(tl.wt("like",4),"pop",0.6),(tl.wt("comenta",4),"pop",0.6),(tl.wt("comparte",4),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_dinos.mp4"); print("ok",round(tl.TOTAL,1))
