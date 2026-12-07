import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(9); tl=Timeline(4,tail=0.3)
GOLD=(255,214,60); BR=(125,82,52); BR2=(95,60,38); CR=(235,215,185); RED=(230,50,80)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((120,200,235),(20,80,130),y/H))
    for k in range(10):
        x=random.randint(0,W); d.line([(x,H),(x+random.randint(-80,80),H-random.randint(200,520))],fill=(150,120,40),width=random.randint(14,26))
    return im.convert("RGBA")
BG=make_bg()
def waves(d,t,y):
    for k in range(12):
        x=k*100-((t*60)%100); d.arc([x-60,y-30,x+60,y+30],200,340,fill=(230,245,255),width=8)
def nutria(d,cx,cy,s,t,blink=False,rock=False,pocket=0):
    bob=math.sin(t*2.5)*10*s; cy+=bob
    d.ellipse([cx-330*s,cy-90*s,cx+250*s,cy+110*s],fill=BR,outline=OUT,width=7)        # cuerpo flotando de espalda
    d.ellipse([cx-250*s,cy-70*s,cx+150*s,cy+60*s],fill=(150,105,70))                   # panza
    d.ellipse([cx+200*s,cy-40*s,cx+330*s,cy+40*s],fill=BR2,outline=OUT,width=6)        # pies
    d.ellipse([cx-470*s,cy-150*s,cx-250*s,cy+60*s],fill=CR,outline=OUT,width=7)        # cabeza
    for k in (-1,1): d.ellipse([cx-370*s+k*85*s-22*s,cy-170*s,cx-370*s+k*85*s+22*s,cy-125*s],fill=BR2,outline=OUT,width=4)
    ex=[cx-410*s,cy-60*s]; ex2=[cx-320*s,cy-60*s]
    for x,y in (ex,ex2):
        if blink: d.line([(x-14*s,y),(x+14*s,y)],fill=OUT,width=5)
        else: d.ellipse([x-14*s,y-14*s,x+14*s,y+14*s],fill=OUT); d.ellipse([x-5*s,y-9*s,x+2*s,y-2*s],fill="white")
    d.ellipse([cx-385*s,cy-30*s,cx-345*s,cy],fill=OUT)
    for k in (-1,1): d.line([(cx-365*s+k*20*s,cy-10*s),(cx-365*s+k*90*s,cy-20*s)],fill=OUT,width=3); d.line([(cx-365*s+k*20*s,cy),(cx-365*s+k*90*s,cy+8*s)],fill=OUT,width=3)
    if rock:
        d.ellipse([cx-180*s,cy-110*s,cx-60*s,cy-30*s],fill=(130,130,140),outline=OUT,width=5)
    for k in (0,1):  # patitas
        px=cx-210*s+k*120*s; d.ellipse([px-30*s,cy-130*s,px+30*s,cy-70*s],fill=BR2,outline=OUT,width=5)
    if pocket>0:
        d.ellipse([cx-120*s,cy-20*s,cx+40*s,cy+90*s],fill=(110,72,46),outline=GOLD,width=6)
        for k in range(3): r=18*s*pocket; x=cx-80*s+k*45*s; d.ellipse([x-r,cy+30*s-r,x+r,cy+30*s+r],fill=(240,120,70),outline=OUT,width=3)
def stamp_sq(d,x,y,s):
    d.rectangle([x-90*s,y-110*s,x+90*s,y+110*s],fill=(255,250,235),outline=OUT,width=6)
    for k in range(9): d.ellipse([x-90*s+k*22.5*s-6,y-116*s,x-90*s+k*22.5*s+6,y-104*s],fill=(120,200,235))
    d.rectangle([x-65*s,y-85*s,x+65*s,y+85*s],fill=BR)
    for k in range(60): rx=x+random.uniform(-60,60)*s; ry=y+random.uniform(-80,80)*s; d.line([(rx,ry),(rx+4,ry-14*s)],fill=BR2,width=3)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_den=tl.wt("denso",1); t_bol=tl.wt("bolsillos",2); t_pie=tl.wt("piedra",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t); random.seed(n//4)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.6)%3.0)<0.12
    label(d,"Animal del día #3",540,170,44,fill=(255,255,255))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"1 MILLÓN",540,350,int(170*a),fill=GOLD); label(d,"DE PELOS",540,500,int(110*a),fill="white")
        stamp_sq(d,540,780,1.2+0.04*math.sin(t*6)); label(d,"¡en este espacio!",540,1010,58,fill="white")
        nutria(d,620,1260,1.0,t,blink); waves(d,t,1330)
    elif i==1:
        label(d,"La NUTRIA MARINA",540,330,96,fill="white")
        nutria(d,620,960,1.2,t,blink); waves(d,t,1050)
        if t>t_den-0.3: a=min(1.1,back((t-t_den+0.3)/0.4)); label(d,"El pelaje más denso",540,1250,int(70*a),fill=GOLD); label(d,"del mundo",540,1340,int(70*a),fill=GOLD)
        if t>t_den+1.2: a=min(1.1,back((t-t_den-1.2)/0.4)); label(d,"y SIN grasa para el frío",540,1440,int(58*a),fill="white")
    elif i==2:
        pk=min(1,max(0,(t-t_bol+0.2)/0.4)); rk=t>t_pie-0.3
        label(d,"¡TIENE BOLSILLOS!",540,350,96,fill=GOLD)
        nutria(d,620,960,1.2,t,blink,rock=rk,pocket=pk); waves(d,t,1050)
        if rk:
            a=min(1.1,back((t-t_pie+0.3)/0.4)); label(d,"y usa una PIEDRA",540,1250,int(76*a),fill="white"); label(d,"para abrir conchas",540,1345,int(64*a),fill="white")
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"pop",0.6),(0.3,"water",0.5),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_den,"ding",0.5),(t_bol,"pop",0.5),(t_pie,"crack",0.7),(tl.SC[3][0]-0.2,"water",0.5)]
build_audio_video(tl,fx,"sabias_que_nutria.mp4"); print("ok",round(tl.TOTAL,1))
