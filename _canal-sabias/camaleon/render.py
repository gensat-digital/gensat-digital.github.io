import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(12); tl=Timeline(4,tail=0.3)
GOLD=(255,214,60); GR=(90,190,80); GR2=(50,140,60); PK=(240,110,130); RED=(230,50,80)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((170,230,200),(40,120,90),y/H))
    for k in range(9): x=random.randint(0,W); y=random.randint(0,H); d.ellipse([x-90,y-50,x+90,y+50],fill=(60,150,80))
    d.line([(0,1250),(W,1180)],fill=(110,70,40),width=34)
    return im.convert("RGBA")
BG=make_bg()
def eye(d,x,y,r,ang,blink=False):
    d.ellipse([x-r,y-r,x+r,y+r],fill=GR,outline=OUT,width=6)
    if blink: d.line([(x-r*0.5,y),(x+r*0.5,y)],fill=OUT,width=6); return
    px=x+math.cos(ang)*r*0.45; py=y+math.sin(ang)*r*0.45; d.ellipse([px-r*0.3,py-r*0.3,px+r*0.3,py+r*0.3],fill=OUT)
def camaleon(d,cx,cy,s,t,tongue=0,tx=None,ty=None,ang1=0,ang2=0,blink=False):
    # cola enrollada
    for k in range(3): r=(90-k*25)*s; d.arc([cx+150*s-r,cy+40*s-r,cx+150*s+r,cy+40*s+r],-90,180,fill=GR2,width=int(26*s))
    d.ellipse([cx-200*s,cy-110*s,cx+200*s,cy+90*s],fill=GR,outline=OUT,width=7)
    for k in range(4): d.ellipse([cx-120*s+k*70*s,cy-40*s,cx-80*s+k*70*s,cy],fill=(140,220,110))
    for k in (-1,1): d.line([(cx+k*100*s,cy+60*s),(cx+k*120*s,cy+150*s)],fill=GR2,width=int(22*s))
    hx,hy=cx-230*s,cy-40*s
    d.polygon([(hx+60*s,hy-110*s),(hx-110*s,hy-30*s),(hx-120*s,hy+60*s),(hx+80*s,hy+70*s)],fill=GR,outline=OUT)
    if tongue>0 and tx is not None:
        mx,my=hx-115*s,hy+20*s; ex=lerp(mx,tx,tongue); ey=lerp(my,ty,tongue)
        d.line([(mx,my),(ex,ey)],fill=PK,width=int(16*s)); d.ellipse([ex-22*s,ey-22*s,ex+22*s,ey+22*s],fill=PK,outline=OUT,width=4)
    eye(d,hx-10*s,hy-40*s,46*s,ang1,blink); eye(d,hx+40*s,hy-55*s,30*s,ang2,blink)
def fly(d,x,y,t):
    d.ellipse([x-18,y-12,x+18,y+12],fill=(40,40,50)); w=10*math.sin(t*40)
    d.ellipse([x-20,y-30-w,x,y-6],fill=(220,230,255,180)); d.ellipse([x,y-30+w,x+20,y-6],fill=(220,230,255,180))
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_disp=tl.wt("resorte",1); t_pun=tl.wt("puntería",1); t_ojo=tl.wt("ojo",2); t_dos=tl.wt("dos",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.6)%3.0)<0.12
    label(d,"Animal del día #6",540,170,44,fill=(255,255,255))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"¡SU LENGUA MIDE",540,330,int(96*a),fill="white"); label(d,"2 VECES SU CUERPO!",540,460,int(88*a),fill=GOLD)
        tg=0.5+0.5*math.sin(t*3.0); camaleon(d,780,1080,0.9,t,tongue=max(0.01,tg),tx=80,ty=900,ang1=math.pi,ang2=math.pi,blink=blink)
        if tg<0.95: fly(d,80,900,t)
        d.line([(760,1250),(990,1250)],fill="white",width=6); label(d,"cuerpo",875,1310,44,fill="white")
        d.line([(80,1380),(560,1380)],fill=PK,width=8); label(d,"lengua (x2)",320,1440,44,fill=PK)
    elif i==1:
        label(d,"El CAMALEÓN",540,330,110,fill="white")
        tg=0 if t<t_disp else min(1,(t-t_disp)/0.25) if t<t_disp+0.6 else max(0,1-(t-t_disp-0.6)/0.3)
        caught=t>t_disp+0.25
        if not caught: fly(d,200,820,t)
        camaleon(d,700,1000,1.1,t,tongue=max(0.0,tg),tx=200,ty=820,ang1=math.radians(220),ang2=math.radians(220),blink=blink)
        if t>t_pun-0.3: a=min(1.1,back((t-t_pun+0.3)/0.4)); label(d,"¡PUNTERÍA perfecta!",540,1420,int(72*a),fill=GOLD)
    elif i==2:
        label(d,"¡CADA OJO VA",540,330,100,fill="white"); label(d,"POR SU CUENTA!",540,450,96,fill=GOLD)
        camaleon(d,640,1000,1.2,t,ang1=math.pi+0.9*math.sin(t*2),ang2=-0.6+0.9*math.cos(t*1.6),blink=blink)
        if t>t_dos-0.3:
            a=min(1.1,back((t-t_dos+0.3)/0.4)); d.polygon([(130,700),(200,670),(200,730)],fill="white"); d.polygon([(950,700),(880,670),(880,730)],fill="white")
            label(d,"mira a 2 lados a la vez",540,1420,int(66*a),fill="white")
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"zip",0.6),(0.3,"jungle",0.4),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_disp,"zip",0.6),(t_pun,"ding",0.5),(t_ojo,"boing",0.4),(t_dos,"pop",0.5),(tl.SC[3][0]-0.2,"zip",0.6)]
build_audio_video(tl,fx,"sabias_que_camaleon.mp4"); print("ok",round(tl.TOTAL,1))
