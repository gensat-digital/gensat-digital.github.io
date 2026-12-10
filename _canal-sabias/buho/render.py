import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(11); tl=Timeline(4,tail=0.3)
GOLD=(255,214,60); BR=(150,100,60); BR2=(110,70,40); CR=(240,220,180); RED=(230,50,80)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((30,40,100),(80,60,140),y/H))
    for k in range(60): x=random.randint(0,W); y=random.randint(0,1100); r=random.choice([2,3,4]); d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,220))
    d.ellipse([50,640,160,750],fill=(255,245,200))
    d.rounded_rectangle([0,1500,W,1560],20,fill=(90,60,40))
    return im.convert("RGBA")
BG=make_bg()
def buho(d,cx,cy,s,turn,blink=False):
    # cuerpo
    d.ellipse([cx-170*s,cy-40*s,cx+170*s,cy+330*s],fill=BR,outline=OUT,width=7)
    d.ellipse([cx-110*s,cy+40*s,cx+110*s,cy+300*s],fill=CR)
    for k in range(4):
        for j in range(3): x=cx-60*s+j*60*s; y=cy+90*s+k*50*s; d.arc([x-20*s,y-12*s,x+20*s,y+12*s],20,160,fill=BR2,width=4)
    for k in (-1,1): d.ellipse([cx+k*40*s-25*s,cy+310*s,cx+k*40*s+25*s,cy+345*s],fill=GOLD,outline=OUT,width=4)
    # cabeza (turn: -1..1 desplaza la cara)
    d.ellipse([cx-190*s,cy-300*s,cx+190*s,cy+20*s],fill=BR,outline=OUT,width=7)
    fx=cx+turn*120*s; vis=max(0.25,1-abs(turn)*0.6)
    for k in (-1,1):  # orejas
        ex=cx+k*120*s; d.polygon([(ex-30*s,cy-260*s),(ex+k*20*s,cy-360*s),(ex+30*s,cy-270*s)],fill=BR2,outline=OUT)
    if abs(turn)<0.95:
        for k in (-1,1):
            ex=fx+k*75*s*vis; ey=cy-150*s; r=62*s
            d.ellipse([ex-r*vis-8,ey-r,ex+r*vis+8,ey+r],fill=CR,outline=OUT,width=5)
            d.ellipse([ex-42*s*vis,ey-42*s,ex+42*s*vis,ey+42*s],fill=GOLD)
            if blink: d.line([(ex-38*s*vis,ey),(ex+38*s*vis,ey)],fill=OUT,width=6)
            else: d.ellipse([ex-22*s*vis,ey-22*s,ex+22*s*vis,ey+22*s],fill=OUT); d.ellipse([ex-8*s*vis,ey-14*s,ex,ey-6*s],fill="white")
        d.polygon([(fx-16*s*vis,cy-100*s),(fx+16*s*vis,cy-100*s),(fx,cy-60*s)],fill=(240,170,50),outline=OUT)
    else:
        for k in range(5): d.arc([cx-120*s,cy-260*s+k*40*s,cx+120*s,cy-200*s+k*40*s],200,340,fill=BR2,width=6)
def arc270(d,cx,cy,r,k):
    d.arc([cx-r,cy-r,cx+r,cy+r],-90,-90+270*k,fill=GOLD,width=14)
    a=math.radians(-90+270*k); x=cx+r*math.cos(a); y=cy+r*math.sin(a); d.ellipse([x-18,y-18,x+18,y+18],fill=GOLD,outline=OUT,width=4)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_ojos=tl.wt("ojos",1); t_gira=tl.wt("gira",1); t_14=tl.wt("catorce",2); t_dob=tl.wt("doble",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.6)%3.0)<0.12
    label(d,"Animal del día #5",540,170,44,fill=(255,255,255))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"¡GIRA LA CABEZA",540,330,int(100*a),fill="white"); label(d,"270°!",540,480,int(170*a),fill=GOLD)
        k=(math.sin(t*2.2)+1)/2; turn=math.sin(t*2.2)
        arc270(d,540,950,330,0.15+0.85*k); buho(d,540,980,1.0,turn,blink)
    elif i==1:
        label(d,"El BÚHO",540,330,120,fill="white")
        turn=0 if t<t_gira-0.2 else math.sin((t-t_gira+0.2)*2.5)
        buho(d,540,900,1.2,turn,blink)
        if t>t_ojos-0.3: a=min(1.1,back((t-t_ojos+0.3)/0.4)); label(d,"Sus ojos NO se mueven",540,1380,int(66*a),fill=GOLD)
    elif i==2:
        label(d,"14 huesos en el cuello",540,340,78,fill=GOLD)
        sc=min(1,max(0,(t-t_14+0.3)/1.2))
        for k in range(14):
            if k/14<=sc: d.rounded_rectangle([340+k*29,560,360+k*29,640],6,fill=CR,outline=OUT,width=3)
        label(d,"búho",540,700,48,fill="white")
        if t>t_dob-0.3:
            for k in range(7): d.rounded_rectangle([438+k*29,800,458+k*29,880],6,fill=(255,200,200),outline=OUT,width=3)
            label(d,"humano: 7",540,940,48,fill="white")
            a=min(1.1,back((t-t_dob+0.3)/0.4)); label(d,"¡EL DOBLE!",540,1420,int(110*a),fill=GOLD)
        buho(d,540,1080,0.75,math.sin(t*2),blink)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"hoot",0.6),(0.4,"twist",0.5),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_ojos,"ding",0.5),(t_gira,"twist",0.5),(t_14,"pop",0.5),(t_dob,"ding",0.5),(tl.SC[3][0]-0.2,"hoot",0.6)]
build_audio_video(tl,fx,"sabias_que_buho.mp4"); print("ok",round(tl.TOTAL,1))
