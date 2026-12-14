import sys; sys.path.insert(0,"/home/user/canal-sabias")
from comun5 import *
random.seed(12); tl=Timeline(5,tail=1.0); BG=ocean_bg()
ORG=(255,170,60); PNK=(250,140,180)
def seahorse(d,cx,cy,s,t,col=ORG,pouch=False,glow=0,flip=1):
    bob=math.sin(t*2.2)*12*s; cy=cy+bob; X=lambda v: cx+flip*v*s; Y=lambda v: cy+v*s
    sp=[]
    for j in range(13):  # cuerpo
        u=j/12; sp.append((X(55*math.sin(u*math.pi)-10),Y(-170+u*300),(68-30*u)*s))
    for j in range(16):  # cola en espiral
        a=j*0.42; r=(90-j*4.5); sp.append((X(-10-r*math.sin(a)+r*0.0+ (0)),Y(130+r*(1-math.cos(a))*0.9),max(8,(36-j*1.8))*s))
    blobs(d,sp,col)
    d.polygon([(X(-55),Y(-110)),(X(-120),Y(-60)),(X(-60),Y(10))],fill=(255,210,120),outline=OUT,width=6)  # aleta
    if pouch:
        if glow: d.ellipse([X(70)-95*s,Y(40)-95*s,X(70)+95*s,Y(40)+95*s],fill=(255,240,150,int(110*glow)))
        d.ellipse([X(70)-58*s,Y(40)-62*s,X(70)+58*s,Y(40)+62*s],fill=(255,210,140),outline=OUT,width=6)
    for j in range(5): d.line([(X(-40),Y(-120+j*45)),(X(-58),Y(-128+j*45))],fill=OUT,width=5)
    hx,hy=X(15),Y(-230)
    d.line([(hx,hy),(X(150),Y(-200))],fill=OUT,width=int(52*s)); d.line([(hx,hy),(X(150),Y(-200))],fill=col,width=int(38*s))
    d.ellipse([hx-72*s,hy-62*s,hx+72*s,hy+62*s],fill=col,outline=OUT,width=7)
    d.line([(X(150),Y(-200)),(X(150),Y(-199))],fill=col,width=1)
    for k in range(3): d.polygon([(X(-30+k*28),Y(-280)),(X(-18+k*28),Y(-325)),(X(-5+k*28),Y(-280))],fill=col,outline=OUT,width=5)
    d.ellipse([X(30)-16*s,hy-26*s,X(30)+16*s,hy+6*s],fill=OUT); d.ellipse([X(26)-5*s,hy-20*s,X(26)+3*s,hy-12*s],fill="white")
    return X(70),Y(40)
BAB=[(random.uniform(-1,1),random.uniform(0.6,1.2),random.random()) for _ in range(26)]
def babies(d,px,py,t,t0,n=26,side=False):
    for j,(dx,sp,ph) in enumerate(BAB[:n]):
        u=((t-t0)*sp*0.45+ph)%1; x=px+(0.3+abs(dx)*0.7 if side else dx)*420*u+30*math.sin(t*3+j); y=py-u*560
        seahorse(d,x,y,0.16,t+j,col=(255,190,90) if j%2 else (255,150,170),flip=1 if (side or dx>0) else -1)
t_hue=tl.wt("huevos",1); t_bol=tl.wt("bolsita",1); t_sem=tl.wt("semanas",2); t_dos=tl.wt("dos",2)
def draw(t,i,lt):
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    for x,h,c,p in [(120,500,(60,170,90),0),(980,600,(80,190,110),1.5)]: seaweed(d,x,t,h,c,p)
    if i in (0,3):
        px,py=seahorse(d,500,1120,1.35,t,pouch=True,glow=0.6+0.4*math.sin(t*6)); babies(d,px+40,py-40,t,0,12,True)
        hook(d,t,"¡EL PAPÁ","TIENE LOS BEBÉS!",s1=130,s2=104)
    elif i==1:
        label(d,"El CABALLITO",540,320,116); label(d,"DE MAR",540,450,116,fill=GOLD)
        seahorse(d,260,1150,0.8,t,col=PNK,flip=1); label(d,"mamá",240,1430,54,fill="white")
        px,py=seahorse(d,720,1100,1.0,t,pouch=True,glow=0.8 if t>t_bol-0.2 else 0,flip=-1); label(d,"papá",720,1430,54,fill="white")
        if t>t_hue-0.2:
            for j in range(7):
                u=((t-t_hue+0.2)*0.6+j/7)%1; ex=330+(px-330)*u; ey=1050+(py-1050)*u-90*math.sin(u*math.pi)
                d.ellipse([ex-14,ey-14,ex+14,ey+14],fill=(255,140,40),outline=OUT,width=4)
        fact(d,t,t_bol,"¡en la bolsita del papá!",y=620,size=72,fill="white")
    elif i==2:
        label(d,"¡HASTA",540,320,120); label(d,"2,000 BEBÉS!",540,450,120,fill=GOLD)
        px,py=seahorse(d,520,1150,1.2,t,pouch=True,glow=0.5)
        if t>t_dos-0.4: babies(d,px,py-40,t,t_dos-0.4)
        fact(d,t,t_dos,"¡de una sola vez!",y=1440,size=76)
    label(d,"Animal del día #12",540,170,44)
    return im,d
fx=[(0.05,"bubbles",0.4),(0.1,"twinkle",0.4),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_hue,"pop",0.5),(t_bol,"ding",0.5),(t_dos,"bubbles",0.6),(t_dos+0.2,"twinkle",0.5),(tl.SC[3][0]-0.1,"bubbles",0.4)]
run(tl,draw,fx,"sabias_que_caballito.mp4",bg=BG,num="#12")
