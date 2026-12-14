import sys; sys.path.insert(0,"/home/user/canal-sabias")
from comun5 import *
random.seed(13); tl=Timeline(5,tail=1.0)
GR=(150,160,175); GR2=(120,128,145); RED=(230,50,70)
GROUND=1380
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((255,200,120),(255,235,170),y/GROUND) if y<GROUND else mix((215,170,100),(185,140,80),(y-GROUND)/(H-GROUND)))
    d.ellipse([700,560,900,760],fill=(255,240,190))
    d.rectangle([900,1000,930,GROUND],fill=(110,75,50)); d.ellipse([760,900,1080,1030],fill=(110,150,70))
    for k in range(30): x=random.randint(0,W); y=random.randint(GROUND+20,H); d.line([(x,y),(x+8,y-26)],fill=(150,120,60),width=5)
    return im.convert("RGBA")
BG=make_bg()
def elephant(d,cx,s,t,sq=0,trunk=0,glowfeet=False):
    fy=GROUND+20*s; by=fy-260*s+sq*40*s; bw=1+sq*0.12
    legs=[cx-150*s,cx-60*s,cx+70*s,cx+150*s]
    for k,x in enumerate(legs):
        col=GR2 if k in (1,2) else GR
        d.rounded_rectangle([x-42*s,by,x+42*s,fy],int(20*s),fill=col,outline=OUT,width=7)
        if glowfeet: g=0.5+0.5*math.sin(t*8+k); d.ellipse([x-70*s,fy-25*s,x+70*s,fy+25*s],outline=(255,240,120),width=int(8+6*g))
        d.line([(x-25*s,fy-8*s),(x+25*s,fy-8*s)],fill=(230,230,230),width=int(8*s))
    d.ellipse([cx-230*s*bw,by-190*s,cx+230*s*bw,by+90*s],fill=GR,outline=OUT,width=7)
    d.line([(cx-225*s,by-60*s),(cx-270*s,by+40*s)],fill=OUT,width=int(10*s))
    hx,hy=cx+230*s,by-150*s
    # trompa: curva hacia abajo (trunk 0..1 = estirada hasta el suelo hacia adelante)
    pts=[]
    for j in range(12):
        u=j/11; x=hx+70*s+u*(60+trunk*200)*s; y=hy+40*s+u*(230+trunk*120)*s-math.sin(u*math.pi)*30*s
        if trunk<0.3 and u>0.8: x+=(u-0.8)*200*s
        pts.append((x,y))
    d.line(pts,fill=OUT,width=int(64*s),joint="curve"); d.line(pts,fill=GR,width=int(48*s),joint="curve")
    d.ellipse([hx-110*s,hy-110*s,hx+110*s,hy+110*s],fill=GR,outline=OUT,width=7)
    d.ellipse([hx-170*s,hy-120*s,hx-10*s,hy+100*s],fill=(170,150,170),outline=OUT,width=7)
    d.polygon([(hx+60*s,hy+60*s),(hx+130*s,hy+90*s),(hx+70*s,hy+80*s)],fill="white",outline=OUT,width=4)
    d.ellipse([hx+30*s,hy-40*s,hx+56*s,hy-10*s],fill=OUT); d.ellipse([hx+38*s,hy-36*s,hx+46*s,hy-28*s],fill="white")
    return pts[-1]
def bones(d,x,y,s):
    for (x0,y0,x1,y1) in [(-120,0,60,-30),(-40,30,130,40),(-150,50,-20,70)]:
        a=(x+x0*s,y+y0*s); b=(x+x1*s,y+y1*s); d.line([a,b],fill=OUT,width=int(30*s)); d.line([a,b],fill=(245,240,225),width=int(18*s))
        for p in (a,b):
            for o in (-9,9): d.ellipse([p[0]-14*s,p[1]+o*s-14*s,p[0]+14*s,p[1]+o*s+14*s],fill=(245,240,225),outline=OUT,width=4)
    d.ellipse([x+90*s,y-90*s,x+200*s,y],fill=(245,240,225),outline=OUT,width=6)
def xmark(d,x,y,r):
    for a,b in [((x-r,y-r),(x+r,y+r)),((x-r,y+r),(x+r,y-r))]: d.line([a,b],fill=OUT,width=40); d.line([a,b],fill=RED,width=26)
t_pesa=tl.wt("pesa",1); t_cua=tl.wt("cuatro",1); t_hue=tl.wt("huesos",2); t_toc=tl.wt("toca",2); t_desp=tl.wt("despidiera",2)
def draw(t,i,lt):
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i in (0,3):
        sq=max(0,math.sin(t*5)); elephant(d,420,1.15,t,sq=sq)
        arrow(d,420,900,420,640,GOLD,16); xmark(d,420,760,80)
        hook(d,t,"¡NO PUEDE","SALTAR!",s1=140,s2=160,y2=500)
    elif i==1:
        label(d,"El ELEFANTE",540,330,124)
        elephant(d,440,1.2,t,glowfeet=t>t_cua-0.3)
        fact(d,t,t_pesa,"¡pesa muchísimo!",y=560,size=76,fill="white")
        fact(d,t,t_cua,"¡4 patas siempre en el suelo!",y=1500,size=64)
    elif i==2:
        label(d,"VISITA A",540,320,120); label(d,"SUS MUERTOS",540,450,110,fill=GOLD)
        if t>t_hue-0.3: a=pop_in(t,t_hue-0.3,0.4,1.0); bones(d,740,GROUND+50,1.4*a)
        k=0 if t<t_toc-0.3 else min(1,(t-t_toc+0.3)/0.8); tip=elephant(d,330,1.0,t,trunk=ease(k))
        if t>t_desp-0.3: a=pop_in(t,t_desp-0.3); heart(d,440,770+10*math.sin(t*5),150*a)
        fact(d,t,t_toc,"¡los toca con la trompa!",y=620,size=70,fill="white")
    label(d,"Animal del día #13",540,170,44)
    return im,d
fx=[(0.05,"trumpet",0.5),(0.3,"thud",0.6),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_cua,"thud",0.6),(t_hue,"pop",0.5),(t_desp,"twinkle",0.5),(tl.SC[3][0]-0.1,"thud",0.6)]
run(tl,draw,fx,"sabias_que_elefante.mp4",bg=BG,num="#13")
