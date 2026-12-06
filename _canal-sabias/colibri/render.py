import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(8); tl=Timeline(4,tail=0.3)
GOLD=(255,214,60); GR=(40,170,110); RED=(230,50,80)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((150,220,255),(255,230,200),y/H))
    for k in range(7):
        x=random.randint(60,1020); y=random.randint(1250,1750); d.line([(x,y),(x,H)],fill=(60,150,70),width=10)
        for j in range(6): a=j*1.05; d.ellipse([x+50*math.cos(a)-28,y+50*math.sin(a)-28,x+50*math.cos(a)+28,y+50*math.sin(a)+28],fill=(255,120,170))
        d.ellipse([x-22,y-22,x+22,y+22],fill=GOLD)
    return im.convert("RGBA")
BG=make_bg()
def colibri(im,cx,cy,s,t,blink=False,back_=0):
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(3):
        ph=math.sin(t*60+k*2); a=int(70+40*k)
        d.ellipse([cx-40*s,cy-230*s+ph*40*s,cx+150*s,cy-40*s],fill=(200,240,255,a))
    d.ellipse([cx-120*s,cy-80*s,cx+120*s,cy+80*s],fill=GR,outline=OUT,width=7)
    d.polygon([(cx+90*s,cy+20*s),(cx+260*s,cy+70*s+math.sin(t*8)*10*s),(cx+230*s,cy+120*s)],fill=(30,120,80),outline=OUT)
    d.ellipse([cx-210*s,cy-120*s,cx-50*s,cy+30*s],fill=GR,outline=OUT,width=7)
    d.chord([cx-200*s,cy-60*s,cx-60*s,cy+40*s],0,180,fill=RED)
    d.polygon([(cx-200*s,cy-50*s),(cx-420*s,cy-30*s),(cx-200*s,cy-30*s)],fill=(50,40,40),outline=OUT)
    ex,ey=cx-140*s,cy-60*s
    if blink: d.line([(ex-12*s,ey),(ex+12*s,ey)],fill=OUT,width=5)
    else: d.ellipse([ex-14*s,ey-14*s,ex+14*s,ey+14*s],fill=OUT); d.ellipse([ex-5*s,ey-8*s,ex+2*s,ey-1*s],fill="white")
def coin(d,x,y,r):
    d.ellipse([x-r,y-r,x+r,y+r],fill=(205,127,50),outline=OUT,width=6); d.text((x,y),"1¢",font=F(int(r*0.8)),fill=OUT,anchor="mm")
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_col=tl.wt("colibrí.",1); t_cuba=tl.wt("Cuba,",1); t_mon=tl.wt("moneda",1)
t_atras=tl.wt("atrás,",2); t_80=tl.wt("ochenta",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.6)%3.0)<0.12
    label(d,"Animal del día #2",540,170,44,fill=(40,90,150))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"+1,000",540,350,int(170*a),fill=RED); label(d,"LATIDOS POR MINUTO",540,500,int(72*a),fill="white")
        colibri(im,600,950+10*math.sin(t*3),1.4,t,blink); d=ImageDraw.Draw(im,"RGBA")
        p=1+0.18*abs(math.sin(t*math.pi*17/2)); heart(d,640,1230,int(110*p))
    elif i==1:
        label(d,"El COLIBRÍ",540,330,110,fill="white")
        if t<t_cuba: colibri(im,600,950,1.2,t,blink)
        else:
            colibri(im,480,900,0.5,t,blink); d=ImageDraw.Draw(im,"RGBA"); label(d,"Colibrí abeja · Cuba",540,470,62,fill=GOLD)
            if t>t_mon-0.3:
                a=min(1.1,back((t-t_mon+0.3)/0.4)); coin(d,700,1180,int(150*a))
                label(d,"pesa MENOS que 1 centavo",540,1420,int(62*a),fill="white")
    elif i==2:
        x=lerp(700,380,ease((t-t_atras+0.6)/1.2)) if t>t_atras-0.6 else 700
        colibri(im,x,950,1.1,t*1.6,blink); d=ImageDraw.Draw(im,"RGBA")
        label(d,"¡VUELA HACIA ATRÁS!",540,350,84,fill=GOLD)
        if t>t_atras-0.6: 
            for k in range(3): d.polygon([(900+k*40,1240),(950+k*40,1270),(900+k*40,1300)],fill=(255,255,255,180))
        if t>t_80-0.2: a=min(1.1,back((t-t_80+0.2)/0.4)); label(d,"80 aleteos por segundo",540,1440,int(70*a),fill="white")
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"heart",0.7),(0.4,"wings",0.4),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_mon,"ding",0.5),(tl.SC[2][0]-0.2,"wings",0.5),(t_80,"pop",0.5),(tl.SC[3][0]-0.2,"heart",0.6)]
build_audio_video(tl,fx,"sabias_que_colibri.mp4"); print("ok",round(tl.TOTAL,1))
