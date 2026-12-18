import sys; sys.path.insert(0,"/home/user/canal-sabias")
from comun5 import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(15); tl=Timeline(6,gap=0.25,tail=0.8)
PINK=(255,170,195); PINK2=(240,120,160)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((90,190,200),(30,90,120),y/H))
    for k in range(14): x=random.randint(0,W); d.line([(x,H),(x+random.randint(-60,60),H-random.randint(150,420))],fill=(40,140,90),width=random.randint(10,22))
    return im.convert("RGBA")
BG=make_bg()
def ajolote(d,cx,cy,s,t,blink=False,legs=4,newleg=1.0):
    w=math.sin(t*3)*12*s
    d.ellipse([cx-60*s,cy-20*s+w*0.3,cx+380*s,cy+90*s],fill=PINK,outline=OUT,width=7)  # cola/cuerpo
    d.polygon([(cx+300*s,cy+10*s),(cx+470*s,cy-20*s+w),(cx+470*s,cy+60*s+w),(cx+300*s,cy+80*s)],fill=PINK,outline=OUT)
    legpos=[(cx+40*s,1),(cx+90*s,1),(cx+260*s,1),(cx+310*s,1)]
    for k,(lx,_) in enumerate(legpos):
        sc=1.0 if k<legs else newleg
        if k>=legs and newleg<=0.02: continue
        d.rounded_rectangle([lx-16*s*sc,cy+70*s,lx+16*s*sc,cy+70*s+70*s*sc],int(14*s*sc)+1,fill=PINK2 if k>=legs else PINK,outline=OUT,width=5)
    d.ellipse([cx-230*s,cy-120*s,cx+40*s,cy+110*s],fill=PINK,outline=OUT,width=7)
    for side in (-1,1):
        for j in range(3):
            a=math.radians(-150+j*30) if side<0 else math.radians(-30-j*30)
            bx=cx-95*s+math.cos(a)*120*s; by=cy-10*s+math.sin(a)*120*s
            ex=bx+math.cos(a)*90*s; ey=by+math.sin(a)*90*s+math.sin(t*4+j)*6*s
            d.line([(bx,by),(ex,ey)],fill=PINK2,width=int(22*s))
            for q in range(4): px=lerp(bx,ex,q/4); py=lerp(by,ey,q/4); d.ellipse([px-10*s,py-10*s,px+10*s,py+10*s],fill=(255,110,150))
    for k in (-1,1):
        ex,ey=cx-95*s+k*60*s,cy-10*s
        if blink: d.line([(ex-14*s,ey),(ex+14*s,ey)],fill=OUT,width=6)
        else: d.ellipse([ex-15*s,ey-15*s,ex+15*s,ey+15*s],fill=OUT); d.ellipse([ex-6*s,ey-9*s,ex+2*s,ey-1*s],fill="white")
    d.arc([cx-150*s,cy+10*s,cx-40*s,cy+70*s],20,160,fill=OUT,width=6)

def brain(d,x,y,s):
    d.ellipse([x-80*s,y-60*s,x+80*s,y+60*s],fill=(255,160,190),outline=OUT,width=6)
    d.line([(x,y-55*s),(x,y+55*s)],fill=OUT,width=5)
    for k in (-1,1):
        for j in range(3): d.arc([x+k*40*s-30*s,y-45*s+j*30*s,x+k*40*s+30*s,y-15*s+j*30*s],180 if j%2 else 0,360 if j%2 else 180,fill=OUT,width=4)
def glow(d,x,y,r,t): g=0.5+0.5*math.sin(t*6); d.ellipse([x-r,y-r,x+r,y+r],fill=(255,240,150,int(60+60*g)))
t_xoc=tl.wt("Xochimilco",1); t_agua=tl.wt("agua",1); t_pata=tl.wt("pata",2); t_crec=tl.wt("crecer",2); t_cic=tl.wt("cicatriz",2)
t_larva=tl.wt("larva",3); t_med=tl.wt("medicina",3)
def draw(t,i,lt):
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.3)%3.1)<0.13
    if i==0:
        ajolote(d,420,1160,1.2,t,blink)
        glow(d,300,820,110,t); heart(d,300,830,130); glow(d,780,820,110,t+1); brain(d,780,820,1.1)
        hook(d,t,"¿UN ANIMAL QUE","REGENERA SU CEREBRO?",s1=110,s2=88)
    elif i==1:
        label(d,"AXOLOTE",540,330,130); fit(d,"Ambystoma mexicanum",540,460,64,fill=GOLD)
        ajolote(d,400+30*math.sin(t*0.8),1050,1.2,t,blink)
        fact(d,t,t_xoc,"Xochimilco, México",y=700,size=70,fill="white")
        fact(d,t,t_agua,"¡vive siempre en el agua!",y=1440,size=64)
    elif i==2:
        label(d,"REGENERA",540,320,124); label(d,"SIN CICATRIZ",540,450,110,fill=GOLD)
        k=0 if t<t_crec else min(1,(t-t_crec)/1.6)
        ajolote(d,400,1020,1.3,t,blink,legs=3,newleg=ease(k))
        if 0<k<1: sparkle(d,400+310*1.3,1020+150*1.3,30+20*math.sin(t*10))
        fact(d,t,t_crec,"hueso, músculo, nervios y piel",y=1380,size=58,fill="white")
    elif i==3:
        label(d,"NUNCA «CRECE»",540,320,110); label(d,"DEL TODO",540,450,120,fill=GOLD)
        ajolote(d,420,1020,1.3,t,blink)
        fact(d,t,t_larva,"rasgos de larva de adulto",y=720,size=64,fill="white")
        fact(d,t,t_med,"¡medicina del futuro!",y=1400,size=72)
    elif i==4:
        ajolote(d,420,1080,1.3,t,blink)
        for k in range(5): sparkle(d,200+170*k,820+40*math.sin(t*3+k),26+10*math.sin(t*7+k))
        hook(d,t,"¡NO SE REPARA:","SE RECONSTRUYE!",s1=110,s2=104)
    label(d,"Animal del día #15",540,170,44,fill=(200,240,255))
    return im,d
fx=[(0.05,"water",0.5),(0.2,"twinkle",0.4),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_xoc,"pop",0.5),(t_crec,"twinkle",0.6),(t_larva,"pop",0.5),(t_med,"ding",0.5),(tl.SC[4][0],"twinkle",0.5)]
run(tl,draw,fx,"sabias_que_axolote.mp4",bg=BG,num="#15",q=("¿Qué animal quieres","en el #16?"))
