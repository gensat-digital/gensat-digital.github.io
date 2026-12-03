import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(161); tl=Timeline(5)
def grad(top,bot,horizon=None):
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix(top,bot,min(1,y/1400)))
    return im.convert("RGBA")
DAY=grad((120,200,250),(220,240,255)); NIGHT=grad((15,20,50),(45,40,90))
def flag(d,cx,cy,w,t):
    h=w*0.66; wave=lambda x: 10*math.sin(t*3+x/60)
    for k,col in enumerate([(252,209,22),(0,56,147),(207,9,33)]):
        pts=[]
        for x in range(0,int(w)+1,20): pts.append((cx-w/2+x,cy-h/2+k*h/3+wave(x)))
        for x in range(int(w),-1,-20): pts.append((cx-w/2+x,cy-h/2+(k+1)*h/3+wave(x)))
        d.polygon(pts,fill=col)
    for k in range(8):
        a=math.radians(200+k*(140/7)); sx=cx+h*0.26*math.cos(a); sy=cy+h*0.16+h*0.22*math.sin(a)+wave(sx-cx+w/2)
        d.regular_polygon((sx,sy,h*0.045),5,rotation=-90,fill="white")
    d.rectangle([cx-w/2-16,cy-h/2-20,cx-w/2-4,cy+h/2+300],fill=(120,90,60),outline=OUT,width=3)
def stilt_house(d,x,y,s):
    for k in (-50,0,50): d.line([(x+k*s,y),(x+k*s,y+140*s)],fill=(110,75,50),width=int(10*s))
    d.rectangle([x-80*s,y-90*s,x+80*s,y],fill=(230,190,130),outline=OUT,width=5)
    d.polygon([(x-100*s,y-90*s),(x,y-160*s),(x+100*s,y-90*s)],fill=(200,90,60),outline=OUT)
    d.rectangle([x-20*s,y-55*s,x+20*s,y],fill=(110,75,50))
def water(d,y,t,col=(70,150,210)):
    d.rectangle([0,y,W,H],fill=col)
    for k in range(7):
        yy=y+40+k*60
        d.line([(x,yy+8*math.sin(x/50+t*2+k)) for x in range(0,W+1,20)],fill=(150,200,240),width=5)
def gondola(d,x,y,s):
    d.chord([x-160*s,y-60*s,x+160*s,y+40*s],0,180,fill=(30,30,40),outline=OUT,width=5)
    d.line([(x+140*s,y-10*s),(x+170*s,y-70*s)],fill=(30,30,40),width=int(10*s))
def tepui(d,x,y,w,h,col=(150,110,90)):
    d.polygon([(x-w/2,y),(x-w/2+40,y-h),(x+w/2-40,y-h),(x+w/2,y)],fill=col,outline=OUT)
    d.rectangle([x-w/2+40,y-h-20,x+w/2-40,y-h],fill=(90,160,80),outline=OUT,width=4)
def falls(im,x,top,bot,t,w=70):
    d=ImageDraw.Draw(im,"RGBA")
    d.rectangle([x-w/2,top,x+w/2,bot],fill=(220,240,255,230))
    for k in range(10):
        yy=top+((t*600+k*90)%(bot-top)); d.line([(x-w/2+8+k*6%w,yy),(x-w/2+8+k*6%w,yy+50)],fill=(255,255,255),width=4)
    d.ellipse([x-120,bot-40,x+120,bot+40],fill=(240,250,255,200))
def bolt(d,x,y0,y1,t,seed):
    random.seed(seed); pts=[(x,y0)]; yy=y0
    while yy<y1: yy+=random.uniform(40,90); pts.append((x+random.uniform(-60,60),yy))
    d.line(pts,fill=(255,250,180),width=12); d.line(pts,fill="white",width=4)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_ven=tl.wt("Venecia?",0); t_casas=tl.wt("casas",1); t_rec=tl.wt("recordaron",1); t_salto=tl.wt("Salto",2); t_mil=tl.wt("mil",2); t_nia=tl.wt("Niágara!",2); t_cat=tl.wt("Catatumbo,",3); t_260=tl.wt("doscientas",3)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    night=i==3
    im=(NIGHT if night else DAY).copy(); d=ImageDraw.Draw(im,"RGBA")
    if i==0:
        title_sabias(d,t)
        a=ease((t-0.2)/0.6); flag(d,560,950,640*max(0.2,a),t)
        if t>t_ven: label(d,"«Pequeña Venecia»",540,1450,int(90*min(1.1,back((t-t_ven)/0.4))),fill=(255,214,60))
    elif i==1:
        label(d,"Lago de Maracaibo, 1499",540,300,64,fill=OUT,stroke="white")
        water(d,1100,t)
        for k,x in enumerate([200,480,760]):
            a=back((t-t_casas-k*0.25)/0.4) if t>t_casas else 0
            if a>0.02: stilt_house(d,x,1000,min(a,1.05)*1.1)
        if t>t_rec:
            a=min(1.1,back((t-t_rec)/0.4)); d.rounded_rectangle([600,480,1000,700],40,fill="white",outline=OUT,width=8)
            gondola(d,800,640,0.9*a); label(d,"¡Como Venecia!",800,540,int(50*a),fill=(70,110,220))
    elif i==2:
        label(d,"Salto Ángel",540,300,110,fill=(255,214,60),stroke=OUT)
        k=ease((t-t_salto+0.3)/1.0) if t>t_salto-0.3 else 0
        top=lerp(1300,520,k); tepui(d,420,top+60,520,40)
        d.polygon([(160,top+60),(680,top+60),(720,1500),(120,1500)],fill=(150,110,90),outline=OUT)
        falls(im,420,top+60,1450,t,80); d=ImageDraw.Draw(im,"RGBA")
        d.rectangle([0,1450,W,H],fill=(90,160,80))
        if t>t_mil: label(d,f"{int(979*ease((t-t_mil)/1.0))} m",420,top-60,90,fill="white")
        if t>t_nia:
            a=min(1.1,back((t-t_nia)/0.4)); d.rectangle([780,1450-int(52*a),940,1450],fill=(150,110,90),outline=OUT,width=4); falls(im,860,1450-int(52*a),1450,t,60); d=ImageDraw.Draw(im,"RGBA")
            label(d,"Niágara",860,1310,48,fill="white")
    elif i==3:
        label(d,"Relámpago del Catatumbo",540,300,64,fill=(255,214,60))
        water(d,1200,t,(30,50,90))
        if int(t*5)%3==0 or (t*7)%1<0.15:
            for k in range(2): bolt(d,250+k*500+80*math.sin(n),500,1200,t,n+k)
            glow=Image.new("RGBA",(W,H),(255,255,220,30)); im.alpha_composite(glow); d=ImageDraw.Draw(im,"RGBA")
        if t>t_260: label(d,f"{int(260*ease((t-t_260)/1.2))} noches",540,800,110,fill="white"); label(d,"al año",540,920,64,fill=(200,210,255))
    else:
        flag(d,560,1200,520,t); cta(d,t,tl,4)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.2,"pop",0.5),(t_ven,"ding",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_casas,"pop",0.5),(t_rec,"twinkle",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_salto,"water",0.5),(t_nia,"boing",0.45),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.SC[3][0]+0.3,"thunder",0.6),(t_260,"thunder",0.5),(tl.SC[4][0]-0.3,"whoosh",0.4),(tl.wt("suscr",4),"ding",0.5),(tl.wt("like",4),"pop",0.6),(tl.wt("comenta",4),"pop",0.6),(tl.wt("comparte",4),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_venezuela.mp4"); print("ok",round(tl.TOTAL,1))
