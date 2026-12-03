import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(1967); tl=Timeline(4)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((120,200,220),(70,130,190),y/H))
    for k in range(6): d.line([(0,1450+k*80),(W,1450+k*80)],fill=(60,115,170),width=3)
    return im.convert("RGBA")
BG=make_bg(); SKIN=(245,210,180)
def person(d,cx,cy,s,shirt,hair,blink=False,smile=True):
    d.rounded_rectangle([cx-130*s,cy+110*s,cx+130*s,cy+460*s],int(60*s),fill=shirt,outline=OUT,width=8)
    d.ellipse([cx-105*s,cy-110*s,cx+105*s,cy+115*s],fill=SKIN,outline=OUT,width=8)
    d.chord([cx-108*s,cy-118*s,cx+108*s,cy+10*s],180,360,fill=hair)
    for k in (-1,1):
        ex,ey=cx+k*38*s,cy
        if blink: d.arc([ex-16*s,ey-6*s,ex+16*s,ey+12*s],200,340,fill=OUT,width=5)
        else: d.ellipse([ex-15*s,ey-17*s,ex+15*s,ey+17*s],fill="white",outline=OUT,width=4); d.ellipse([ex-7*s,ey-7*s,ex+8*s,ey+11*s],fill=(30,20,40))
    if smile: d.arc([cx-30*s,cy+38*s,cx+30*s,cy+75*s],20,160,fill=OUT,width=6)
def doctor(d,cx,cy,s,blink):
    person(d,cx,cy,s,(240,245,250),(90,70,50),blink,smile=False)
    d.rounded_rectangle([cx-80*s,cy+30*s,cx+80*s,cy+100*s],int(20*s),fill=(120,200,190),outline=OUT,width=5)
    d.chord([cx-112*s,cy-150*s,cx+112*s,cy-10*s],180,360,fill=(120,200,190),outline=OUT,width=6)
    d.arc([cx-70*s,cy+150*s,cx+70*s,cy+330*s],0,180,fill=(70,80,90),width=int(10*s)); d.ellipse([cx-20*s,cy+310*s,cx+20*s,cy+350*s],fill=(150,160,170),outline=OUT,width=4)
def beat(t,bpm=80):
    ph=(t*bpm/60)%1; return 1+0.12*math.exp(-ph*10)+0.06*math.exp(-max(0,ph-0.25)*14)*(ph>0.25)
def counter(v): return f"{int(v):,}"
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_late=tl.wt("latir",0); t_otra=tl.wt("otra",0)
t_tres=tl.wt("tres",1); t_sud=tl.wt("Sudáfrica",1); t_doc=tl.wt("doctor",1); t_pri=tl.wt("primer",1)
t_pac=tl.wt("paciente",2); t_18=tl.wt("dieciocho",2); t_hoy=tl.wt("hoy,",2); t_cuatro=tl.wt("cuatro",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.5)%3.1)<0.13
    if i==0:
        title_sabias(d,t,200); label(d,"Un día como hoy · 1967",540,360,58,fill=(255,214,60))
        person(d,280,950,0.8,(230,90,90),(60,40,30),blink); person(d,800,950,0.8,(90,140,230),(120,80,40),blink)
        k=ease((t-t_late)/1.2) if t>t_late else 0
        hx=lerp(280,800,k); hy=1180-math.sin(k*math.pi)*380
        heart(d,hx,hy,120*beat(t)); 
        if k>=1:
            for j in range(5): a=j*1.25+t; sparkle(d,800+150*math.cos(a),1180+110*math.sin(a),16)
    elif i==1:
        label(d,"3 de diciembre de 1967",540,300,78,fill="white")
        if t>t_sud: a=min(1.1,back((t-t_sud)/0.4)); label(d,"Ciudad del Cabo, Sudáfrica",540,410,int(60*a),fill=(255,214,60))
        doctor(d,540,920,1.15,blink)
        if t>t_pri:
            a=min(1.1,back((t-t_pri)/0.45)); d.rounded_rectangle([140,1310,940,1450],40,fill=(255,255,255),outline=OUT,width=8)
            d.text((540,1380),"¡El primero del mundo!",font=F(int(64*a)),fill=(220,50,80),anchor="mm")
        heart(d,860,760,90*beat(t))
    elif i==2:
        if t<t_hoy-0.2:
            label(d,"Louis Washkansky",540,320,80,fill="white")
            person(d,540,700,0.75,(90,140,230),(120,80,40),blink); heart(d,540,1040,80*beat(t))
            days=int(18*ease((t-t_18)/1.4)) if t>t_18 else 0
            d.rounded_rectangle([240,1200,840,1440],36,fill=(255,255,255),outline=OUT,width=8)
            d.text((540,1290),f"{days}",font=F(120),fill=(220,50,80),anchor="mm"); d.text((540,1395),"días",font=F(56),fill=OUT,anchor="mm")
        else:
            label(d,"Hoy, solo en EE. UU.",540,320,80,fill=(255,214,60))
            k=ease((t-t_cuatro)/1.6) if t>t_cuatro else 0
            for j in range(int(k*30)):
                x=170+(j%6)*148; y=520+(j//6)*150; heart(d,x,y,70*(1+0.08*math.sin(t*6+j)))
            label(d,"+"+counter(4000*k),540,1330,130,fill="white")
            label(d,"trasplantes de corazón al año",540,1450,52,fill="white")
    else:
        heart(d,540,1100,220*beat(t)); cta(d,t,tl,3)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(t_late,"beat",0.6),(t_otra+0.6,"twinkle",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_pri,"fanfare",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_18,"beat",0.5),(t_hoy-0.2,"whoosh",0.4),(t_cuatro,"ding",0.5),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.wt("suscr",3),"ding",0.5),(tl.wt("like",3),"pop",0.6),(tl.wt("comenta",3),"pop",0.6),(tl.wt("comparte",3),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_trasplante.mp4"); print("ok",round(tl.TOTAL,1))
