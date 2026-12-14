import sys; sys.path.insert(0,"/home/user/canal-sabias")
from comun5 import *
random.seed(9); tl=Timeline(5,tail=1.0); BG=ocean_bg()
SEG=[(40,170,110),(70,190,90),(30,150,140)]
def mantis(d,cx,cy,s,t,strike):
    # cola en abanico
    d.polygon([(cx-300*s,cy),(cx-420*s,cy-90*s),(cx-440*s,cy),(cx-420*s,cy+90*s)],fill=(60,110,220),outline=OUT,width=7)
    d.polygon([(cx-330*s,cy),(cx-400*s,cy-45*s),(cx-400*s,cy+45*s)],fill=(240,80,80))
    for k in range(6):
        x=cx-280*s+k*70*s; r=(62+k*4)*s
        d.ellipse([x-r,cy-r,x+r,cy+r],fill=SEG[k%3],outline=OUT,width=7)
        d.ellipse([x-12*s,cy-r*0.6-12*s,x+12*s,cy-r*0.6+12*s],fill=(255,150,60))
    for k in range(5):  # patitas
        x=cx-240*s+k*60*s; d.line([(x,cy+55*s),(x-15*s,cy+110*s)],fill=(240,90,60),width=int(12*s))
    hx=cx+150*s; d.ellipse([hx-80*s,cy-75*s,hx+80*s,cy+70*s],fill=(60,190,130),outline=OUT,width=7)
    for ex,ey in [(hx+20*s,cy-190*s),(hx+80*s,cy-170*s)]:  # ojos con tallo
        d.line([(hx+20*s,cy-50*s),(ex,ey)],fill=OUT,width=int(18*s))
        d.ellipse([ex-34*s,ey-44*s,ex+34*s,ey+44*s],fill=(250,130,50),outline=OUT,width=6)
        d.rectangle([ex-34*s,ey-6*s,ex+34*s,ey+6*s],fill=OUT); d.ellipse([ex-10*s,ey-30*s,ex+4*s,ey-16*s],fill="white")
    # brazo-mazo
    sx,sy=hx+40*s,cy+40*s
    if strike>0.5: ex,ey=hx+210*s,cy+10*s; mx,my=hx+280*s,cy
    else: ex,ey=hx+110*s,cy+110*s; mx,my=hx+70*s,cy+150*s
    d.line([(sx,sy),(ex,ey)],fill=OUT,width=int(40*s)); d.line([(sx,sy),(ex,ey)],fill=(240,90,110),width=int(26*s))
    d.ellipse([mx-48*s,my-48*s,mx+48*s,my+48*s],fill=(240,90,110),outline=OUT,width=7)
    return mx,my
def burst(d,x,y,r,col=(255,240,150)):
    pts=[]
    for k in range(16):
        rr=r if k%2==0 else r*0.45; a=k*math.pi/8; pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    d.polygon(pts,fill=col,outline=OUT,width=6)
BUB=[(random.uniform(-1,1),random.uniform(0.3,1),random.uniform(10,34)) for _ in range(18)]
def boil(d,x,y,t,k=1.0,glow=False):
    for j,(dx,sp,r) in enumerate(BUB):
        ph=(t*sp*1.4+j*0.13)%1; bx=x+dx*180*k+math.sin(t*6+j)*12; by=y-ph*420*k
        bubble(d,bx,by,r*k*(0.6+ph*0.6),glow and j%3==0)
t_mph=tl.wt("cincuenta",1); t_parp=tl.wt("parpadeo",1); t_burb=tl.wt("burbujitas",2); t_luz=tl.wt("luz",2); t_bala=tl.wt("bala",2)
def draw(t,i,lt):
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    label(d,"Animal del día #9",540,170,44)
    hit=(t%1.1)<0.18
    if i in (0,3):
        hook(d,t,"¡GOLPEA TAN RÁPIDO","QUE HIERVE EL AGUA!",s1=104,s2=92)
        mx,my=mantis(d,520,1050,1.1,t,hit); boil(d,mx-60,my-40,t,1.0,True)
        if hit: burst(d,mx+20,my,100)
    elif i==1:
        label(d,"La MANTIS",540,320,120); label(d,"CAMARÓN",540,450,110,fill=GOLD)
        mx,my=mantis(d,520,1000,1.1,t,hit and t>t_mph-0.3)
        if hit and t>t_mph-0.3: burst(d,mx+20,my,90)
        fact(d,t,t_mph,"¡50 millas por hora!",y=1320,size=76)
        fact(d,t,t_parp,"más rápido que un parpadeo",y=1440,size=56,fill="white")
    elif i==2:
        label(d,"¡EL AGUA",540,320,120); label(d,"HACE BURBUJAS!",540,450,100,fill=GOLD)
        mx,my=mantis(d,480,1080,1.0,t,True)
        if t>t_burb-0.3: boil(d,mx-40,my+40,t,1.4,t>t_luz-0.2)
        if t>t_luz-0.2 and (t*10)%2<1: burst(d,mx+20,my,80,(255,255,200))
        fact(d,t,t_luz,"¡con luz y calor!",y=1300,size=70)
        fact(d,t,t_bala,"¡golpea como una bala!",y=1430,size=66,fill="white")
    return im,d
fx=[(0.05,"punch",0.7),(0.15,"bubbles",0.4),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_mph,"punch",0.6),(t_burb,"bubbles",0.6),(t_bala,"punch",0.7),(tl.SC[3][0]-0.1,"punch",0.6)]
run(tl,draw,fx,"sabias_que_mantis.mp4",bg=BG,num="#9")
