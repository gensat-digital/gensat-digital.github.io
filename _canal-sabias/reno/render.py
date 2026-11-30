import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(131); tl=Timeline(5)
def make_bg(summer):
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    top,bot=((140,210,250),(230,245,255)) if summer else ((25,30,70),(70,60,120))
    for y in range(H): d.line([(0,y),(W,y)],fill=mix(top,bot,min(1,y/1300)))
    if summer: d.ellipse([780,180,960,360],fill=(255,230,120))
    else: d.ellipse([800,180,940,320],fill=(250,250,230))
    g=(130,190,100) if summer else (235,240,250)
    d.ellipse([-300,1300,W+300,2200],fill=g,outline=OUT,width=8)
    for x,h in [(90,260),(980,300),(820,200)]:
        d.polygon([(x,1400-h),(x-90,1420),(x+90,1420)],fill=(50,120,80),outline=OUT)
        if not summer: d.polygon([(x,1400-h),(x-50,1400-h*0.45),(x+50,1400-h*0.45)],fill="white")
    return im.convert("RGBA")
SUM=make_bg(True); WIN=make_bg(False)
SNOW=[(random.uniform(0,W),random.uniform(0,H),random.uniform(4,9),random.uniform(50,110),random.uniform(0,6)) for _ in range(55)]
FUR=(150,105,70); FUR_L=(225,205,175)
def reindeer(im,cx,cy,s,t,blink=False,eye=(220,170,50),antlers=True,bow=None,nose=(60,40,40)):
    d=ImageDraw.Draw(im)
    for lx in (-150,-80,90,160):
        x=cx+lx*s; d.rounded_rectangle([x-22*s,cy+60*s,x+22*s,cy+280*s],int(18*s),fill=FUR,outline=OUT,width=7)
        d.rounded_rectangle([x-26*s,cy+255*s,x+26*s,cy+290*s],int(10*s),fill=(70,55,50),outline=OUT,width=6)
    d.ellipse([cx-250*s,cy-120*s,cx+250*s,cy+130*s],fill=FUR,outline=OUT,width=9)
    d.ellipse([cx-150*s,cy+10*s,cx+150*s,cy+120*s],fill=FUR_L)
    d.ellipse([cx-280*s,cy-60*s,cx-220*s,cy],fill=FUR_L,outline=OUT,width=5)
    nb=[(cx+160*s,cy-60*s),(cx+220*s,cy-280*s),(cx+320*s,cy-270*s),(cx+260*s,cy-30*s)]
    d.polygon(nb,fill=FUR,outline=OUT); d.line(nb+[nb[0]],fill=OUT,width=8)
    hx,hy=cx+290*s,cy-330*s
    if antlers:
        for k in (-1,1):
            bx=hx+k*45*s; pts=[(bx,hy-60*s),(bx+k*30*s,hy-180*s),(bx+k*90*s,hy-260*s)]
            d.line(pts,fill=(200,170,120),width=int(18*s),joint="curve")
            for (px,py) in [pts[1],((pts[1][0]+pts[2][0])/2,(pts[1][1]+pts[2][1])/2)]: d.line([(px,py),(px+k*70*s,py-30*s)],fill=(200,170,120),width=int(14*s))
    d.ellipse([hx-90*s,hy-80*s,hx+90*s,hy+90*s],fill=FUR,outline=OUT,width=8)
    d.ellipse([hx+20*s,hy,hx+170*s,hy+100*s],fill=FUR_L,outline=OUT,width=7)
    d.ellipse([hx+135*s,hy+25*s,hx+185*s,hy+75*s],fill=nose,outline=OUT,width=5)
    for k in (-1,1): d.polygon([(hx+k*60*s,hy-50*s),(hx+k*130*s,hy-90*s),(hx+k*75*s,hy-10*s)],fill=FUR,outline=OUT)
    ex,ey=hx+10*s,hy-10*s
    if blink: d.arc([ex-28*s,ey-12*s,ex+28*s,ey+20*s],200,340,fill=OUT,width=8)
    else:
        d.ellipse([ex-30*s,ey-34*s,ex+30*s,ey+34*s],fill="white",outline=OUT,width=6); d.ellipse([ex-18*s,ey-18*s,ex+22*s,ey+24*s],fill=eye); d.ellipse([ex-8*s,ey-6*s,ex+12*s,ey+14*s],fill=(20,20,30)); d.ellipse([ex-6*s,ey-14*s,ex+4*s,ey-4*s],fill="white")
    d.ellipse([ex+20*s,ey+32*s,ex+60*s,ey+50*s],fill=(240,140,140))
    if bow: d.polygon([(hx-20*s,hy-70*s),(hx-70*s,hy-100*s),(hx-70*s,hy-40*s)],fill=bow,outline=OUT); d.polygon([(hx-20*s,hy-70*s),(hx+30*s,hy-100*s),(hx+30*s,hy-40*s)],fill=bow,outline=OUT)
def bigeye(d,cx,cy,r,col,t):
    d.ellipse([cx-r*1.5,cy-r,cx+r*1.5,cy+r],fill="white",outline=OUT,width=10)
    d.ellipse([cx-r*0.8,cy-r*0.8,cx+r*0.8,cy+r*0.8],fill=col,outline=OUT,width=6)
    d.ellipse([cx-r*0.35,cy-r*0.35,cx+r*0.35,cy+r*0.35],fill=(15,15,25)); d.ellipse([cx-r*0.55,cy-r*0.6,cx-r*0.25,cy-r*0.3],fill="white")
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_col=tl.wt("color",0); t_dor=tl.wt("dorado.",1); t_azul=tl.wt("azul,",2); t_mach=tl.wt("pierden",3); t_hem=tl.wt("hembras",3); t_santa=tl.wt("Santa…",3)
GOLD=(225,170,40); BLUE=(40,90,200)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    winter = i>=2 or (i==0 and False)
    im=(WIN if winter else SUM).copy(); d=ImageDraw.Draw(im,"RGBA")
    if winter:
        for x,y0,r,v,ph in SNOW: y=(y0+t*v)%H; xx=x+20*math.sin(t+ph); d.ellipse([xx-r,y-r,xx+r,y+r],fill=(255,255,255,200))
    blink=((t+0.7)%3.3)<0.13; bob=6*math.sin(t*2.2); pop=back((t-0.15)/0.5)
    if i==0:
        reindeer(im,400,1050+bob,max(0.01,0.85*pop) if t<0.8 else 0.85,t,blink,eye=GOLD if int(t*2)%2==0 else BLUE); d=ImageDraw.Draw(im,"RGBA")
        title_sabias(d,t)
        if t>t_col: label(d,"¡Ojos que cambian de color!",540,500,int(64*min(1.1,back((t-t_col)/0.4))),fill=(255,214,60))
    elif i==1:
        label(d,"Verano en el Ártico",540,300,80,fill=OUT,stroke="white"); label(d,"(casi nunca oscurece)",540,400,50,fill=OUT,stroke="white")
        bigeye(d,540,820,170,GOLD,t); reindeer(im,420,1250+bob,0.55,t,blink,eye=GOLD); d=ImageDraw.Draw(im,"RGBA")
        if t>t_dor: label(d,"DORADO",540,1060,90,fill=GOLD)
    elif i==2:
        label(d,"Invierno",540,300,100,fill="white"); label(d,"(casi no hay luz)",540,410,50,fill="white")
        k=ease((t-t_azul+0.3)/0.8) if t>t_azul-0.3 else 0
        col=mix(GOLD,BLUE,k); bigeye(d,540,820,170,col,t); reindeer(im,420,1250+bob,0.55,t,blink,eye=col); d=ImageDraw.Draw(im,"RGBA")
        if k>0.5: label(d,"AZUL",540,1060,100,fill=(120,170,255))
    elif i==3:
        label(d,"¿Y los cuernos?",540,300,96,fill=(255,214,60))
        drop=ease((t-t_mach)/0.8) if t>t_mach else 0
        reindeer(im,260,1150+bob,0.5,t,blink,eye=BLUE,antlers=drop<0.5); d=ImageDraw.Draw(im,"RGBA"); label(d,"Macho",400,1380,54,fill="white")
        if 0<drop<1: 
            for k in (-1,1): d.line([(410+k*30,lerp(870,1400,drop)),(440+k*60,lerp(760,1300,drop))],fill=(200,170,120),width=12)
        reindeer(im,720,1150+bob,0.5,t,blink,eye=BLUE,bow=(255,110,160)); d=ImageDraw.Draw(im,"RGBA"); label(d,"Hembra",860,1380,54,fill="white")
        if t>t_santa-0.3:
            a=min(1.1,back((t-t_santa+0.3)/0.4)); d.rounded_rectangle([140,480,940,640],40,fill=(200,40,50),outline=OUT,width=8); label(d,"¡Los renos de Santa son hembras!",540,560,int(46*a),fill="white")
    else:
        reindeer(im,420,1230+bob,0.6,t,blink,eye=BLUE,bow=(255,110,160),nose=(220,40,40)); d=ImageDraw.Draw(im,"RGBA")
        cta(d,t,tl,4)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.1,"bells",0.4),(0.2,"pop",0.5),(t_col,"twinkle",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_dor,"ding",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_azul,"twinkle",0.5),(tl.SC[3][0]-0.3,"whoosh",0.4),(t_mach+0.4,"boing",0.45),(t_santa,"bells",0.5),(tl.SC[4][0]-0.3,"whoosh",0.4),(tl.wt("suscr",4),"ding",0.5),(tl.wt("like",4),"pop",0.6),(tl.wt("comenta",4),"pop",0.6),(tl.wt("comparte",4),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_reno.mp4"); print("ok",round(tl.TOTAL,1))
