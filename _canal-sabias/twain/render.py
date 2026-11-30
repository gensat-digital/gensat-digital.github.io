import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(121); tl=Timeline(5)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((20,20,60),(60,40,100),y/H))
    d.ellipse([-300,1550,W+300,2300],fill=(40,70,60),outline=OUT,width=8)
    for x in (150,880): d.rectangle([x-60,1430,x+60,1600],fill=(90,60,50),outline=OUT,width=5); d.polygon([(x-80,1430),(x,1360),(x+80,1430)],fill=(150,60,50),outline=OUT); d.rectangle([x-20,1480,x+20,1530],fill=(255,220,120))
    return im.convert("RGBA")
BG=make_bg()
STARS=[(random.uniform(0,W),random.uniform(0,1500),random.uniform(2,5),random.uniform(0,6)) for _ in range(80)]
def comet(im,x,y,s,t,ang=-0.45):
    lay=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    L=520*s
    for k in range(30):
        f=k/30; px=x-math.cos(ang)*L*f; py=y-math.sin(ang)*L*f; r=(46-38*f)*s
        d.ellipse([px-r,py-r,px+r,py+r],fill=(180,220,255,int(200*(1-f))))
    lay=lay.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(lay); d=ImageDraw.Draw(im)
    d.ellipse([x-40*s,y-40*s,x+40*s,y+40*s],fill=(255,255,240),outline=(180,220,255),width=6)
    for k in range(6): a=t*3+k; sparkle(d,x+70*s*math.cos(a),y+70*s*math.sin(a),12*s,(255,255,220))
def twain(im,cx,cy,s,t,blink=False,old=False,baby=False,mouth=0):
    d=ImageDraw.Draw(im); HAIR=(235,235,235) if old else (90,60,40)
    if baby:
        d.ellipse([cx-110*s,cy-20*s,cx+110*s,cy+140*s],fill=(240,240,255),outline=OUT,width=7)
        d.ellipse([cx-80*s,cy-140*s,cx+80*s,cy+20*s],fill=(245,205,175),outline=OUT,width=7)
        for k in (-1,1): d.arc([cx+k*30*s-14*s,cy-80*s,cx+k*30*s+14*s,cy-60*s],200,340,fill=OUT,width=5)
        d.arc([cx-18*s,cy-50*s,cx+18*s,cy-30*s],20,160,fill=OUT,width=5); return
    d.rounded_rectangle([cx-150*s,cy+130*s,cx+150*s,cy+460*s],int(60*s),fill=(240,240,240) if old else (60,60,80),outline=OUT,width=8)
    d.polygon([(cx-30*s,cy+130*s),(cx,cy+200*s),(cx+30*s,cy+130*s)],fill=(30,30,30))
    d.ellipse([cx-120*s,cy-150*s,cx+120*s,cy+130*s],fill=(245,205,175),outline=OUT,width=8)
    for k in (-1,1):
        for j in range(5): d.ellipse([cx+k*(70+j*12)*s-40*s,cy-(170-j*22)*s-30*s,cx+k*(70+j*12)*s+40*s,cy-(170-j*22)*s+30*s],fill=HAIR,outline=OUT,width=4)
    d.chord([cx-120*s,cy-160*s,cx+120*s,cy-40*s],180,360,fill=HAIR)
    for k in (-1,1):
        ex,ey=cx+k*45*s,cy-30*s
        if blink: d.arc([ex-20*s,ey-8*s,ex+20*s,ey+14*s],200,340,fill=OUT,width=6)
        else: d.ellipse([ex-18*s,ey-20*s,ex+18*s,ey+20*s],fill="white",outline=OUT,width=5); d.ellipse([ex-8*s,ey-8*s,ex+10*s,ey+14*s],fill=(30,20,40))
        d.line([(ex-28*s,ey-34*s),(ex+28*s,ey-30*s)],fill=HAIR,width=int(12*s))
    d.ellipse([cx-15*s,cy+5*s,cx+15*s,cy+40*s],fill=(230,180,150))
    d.chord([cx-90*s,cy+25*s,cx+90*s,cy+95*s],180,360,fill=HAIR,outline=OUT,width=5)
    if mouth>0.1: d.ellipse([cx-22*s,cy+70*s,cx+22*s,cy+70*s+30*s*mouth],fill=(120,40,50))
def book(d,x,y,s):
    d.rounded_rectangle([x-120*s,y-160*s,x+120*s,y+160*s],int(14*s),fill=(180,60,50),outline=OUT,width=6)
    d.rectangle([x-120*s,y-160*s,x-95*s,y+160*s],fill=(140,40,35))
    d.text((x+10*s,y-50*s),"Tom",font=F(int(54*s)),fill=(255,230,150),anchor="mm"); d.text((x+10*s,y+20*s),"Sawyer",font=F(int(54*s)),fill=(255,230,150),anchor="mm")
def year(d,x,y,txt,a,col=(255,214,60)):
    if a>0.02: label(d,txt,x,y,int(110*min(a,1.1)),fill=col)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_com=tl.wt("cometa?",0); t_twain=tl.wt("Twain,",1); t_tom=tl.wt("Tom",1); t_hal=tl.wt("Halley",1); t_dijo=tl.wt("dijo:",2); t_1910=tl.wt("diez,",3); t_dia=tl.wt("después",3)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    for x,y,r,ph in STARS: d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,230,int(140+110*math.sin(t*3+ph))))
    blink=((t+0.7)%3.3)<0.13
    if i==0:
        title_sabias(d,t,200); label(d,"Un día como hoy · 1835",540,360,58,fill=(150,200,255))
        if t>t_com-0.6: k=ease((t-t_com+0.6)/1.8); comet(im,lerp(1250,620,k),lerp(500,780,k),1.0,t)
        twain(im,540,1250,1.0,t,baby=True); d=ImageDraw.Draw(im,"RGBA")
    elif i==1:
        comet(im,800+20*math.sin(t),620,0.9,t); d=ImageDraw.Draw(im,"RGBA")
        label(d,"Mark Twain",540,300,110,fill=(255,214,60))
        twain(im,380,1120,0.9,t,blink); d=ImageDraw.Draw(im,"RGBA")
        if t>t_tom-0.2: book(d,800,1250,min(1.1,back((t-t_tom+0.2)/0.4)))
        if t>t_hal: label(d,"Cometa Halley",780,840,56,fill=(180,220,255))
    elif i==2:
        twain(im,540,1050,1.1,t,blink,old=True,mouth=abs(math.sin(t*9)) if lt<3.2 else 0); d=ImageDraw.Draw(im,"RGBA")
        d.rounded_rectangle([120,420,960,640],50,fill="white",outline=OUT,width=10)
        d.polygon([(480,636),(560,636),(500,720)],fill="white",outline=OUT); d.rectangle([484,620,556,640],fill="white")
        d.text((540,490),"«Llegué con el cometa,",font=F(54),fill=OUT,anchor="mm"); d.text((540,570),"y espero irme con él»",font=F(54),fill=(70,110,220),anchor="mm")
        label(d,"1909",540,300,90,fill=(255,214,60))
    elif i==3:
        k=ease(lt/1.5); comet(im,lerp(1200,560,k),lerp(450,720,k),1.0,t); d=ImageDraw.Draw(im,"RGBA")
        a1=back(lt/0.4); year(d,280,1150,"1835",a1); a2=back((t-t_1910+0.3)/0.4); year(d,800,1150,"1910",a2)
        d.line([(400,1150),(680,1150)],fill="white",width=8); label(d,"75 años",540,1080,50,fill="white")
        if t>t_dia: label(d,"Se fue con el cometa",540,1380,72,fill=(180,220,255))
    else:
        comet(im,760,620,0.8,t); d=ImageDraw.Draw(im,"RGBA"); twain(im,540,1300,0.7,t,blink,old=True); d=ImageDraw.Draw(im,"RGBA")
        cta(d,t,tl,4)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(t_com-0.6,"comet",0.6),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_tom,"pop",0.5),(t_hal,"twinkle",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.SC[3][0],"comet",0.5),(t_1910,"ding",0.5),(tl.SC[4][0]-0.3,"whoosh",0.4),(tl.wt("suscr",4),"ding",0.5),(tl.wt("like",4),"pop",0.6),(tl.wt("comenta",4),"pop",0.6),(tl.wt("comparte",4),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_twain.mp4"); print("ok",round(tl.TOTAL,1))
