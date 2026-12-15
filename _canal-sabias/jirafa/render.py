import sys; sys.path.insert(0,"/home/user/canal-sabias")
from comun5 import *
random.seed(14); tl=Timeline(5,tail=1.0)
YEL=(245,195,90); SPOT=(170,100,45); TONG=(95,60,120); GROUND=1500
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((140,200,245),(250,230,170),y/GROUND) if y<GROUND else mix((200,165,95),(175,135,75),(y-GROUND)/(H-GROUND)))
    for k in range(25): x=random.randint(0,W); y=random.randint(GROUND+20,H); d.line([(x,y),(x+8,y-26)],fill=(150,120,60),width=5)
    return im.convert("RGBA")
BG=make_bg()
SP=[(random.uniform(-0.8,0.8),random.uniform(-0.6,0.6)) for _ in range(9)]
def giraffe(d,bx,s,t,tongue=0,vert=0,hx=None,hy=None):
    by=GROUND-330*s; hx=hx or bx+260*s; hy=hy or by-450*s
    for k,x in enumerate([bx-120*s,bx-70*s,bx+90*s,bx+140*s]):
        d.rounded_rectangle([x-20*s,by,x+20*s,GROUND],int(14*s),fill=YEL if k%3==0 else (230,180,80),outline=OUT,width=6)
        d.rectangle([x-20*s,GROUND-30*s,x+20*s,GROUND],fill=(90,60,40))
    d.ellipse([bx-190*s,by-110*s,bx+190*s,by+60*s],fill=YEL,outline=OUT,width=7)
    for sx,sy in SP: d.rounded_rectangle([bx+sx*150*s-22*s,by-25*s+sy*60*s-18*s,bx+sx*150*s+22*s,by-25*s+sy*60*s+18*s],8,fill=SPOT)
    nx,ny=bx+120*s,by-60*s
    d.line([(nx,ny),(hx-20*s,hy+30*s)],fill=OUT,width=int(86*s)); d.line([(nx,ny),(hx-20*s,hy+30*s)],fill=YEL,width=int(70*s))
    for k in range(1,7):
        u=k/7; x=nx+(hx-20*s-nx)*u; y=ny+(hy+30*s-ny)*u
        if vert<=0: d.rounded_rectangle([x-14*s,y-12*s,x+14*s,y+12*s],6,fill=SPOT)
    if vert>0:
        for k in range(7):
            if vert*7<k+0.2: continue
            u=(k+0.5)/7; x=nx+(hx-20*s-nx)*u; y=ny+(hy+30*s-ny)*u
            d.ellipse([x-34*s,y-34*s,x+34*s,y+34*s],fill="white",outline=OUT,width=5); d.text((x,y),str(k+1),font=F(int(40*s)),fill=OUT,anchor="mm")
    d.line([(hx-40*s,hy-60*s),(hx-50*s,hy-120*s)],fill=OUT,width=int(14*s)); d.ellipse([hx-66*s,hy-138*s,hx-34*s,hy-106*s],fill=SPOT,outline=OUT,width=4)
    d.line([(hx,hy-60*s),(hx+5*s,hy-120*s)],fill=OUT,width=int(14*s)); d.ellipse([hx-11*s,hy-138*s,hx+21*s,hy-106*s],fill=SPOT,outline=OUT,width=4)
    d.ellipse([hx-90*s,hy-40*s,hx-40*s,hy-5*s],fill=YEL,outline=OUT,width=5)
    d.rounded_rectangle([hx-60*s,hy-70*s,hx+120*s,hy+40*s],int(50*s),fill=YEL,outline=OUT,width=7)
    d.ellipse([hx+60*s,hy-20*s,hx+130*s,hy+40*s],fill=(235,190,110),outline=OUT,width=5)
    d.ellipse([hx+5*s,hy-45*s,hx+30*s,hy-20*s],fill=OUT); d.ellipse([hx+11*s,hy-41*s,hx+18*s,hy-34*s],fill="white")
    tip=(hx+125*s,hy+25*s)
    if tongue>0:
        L=tongue*300*s; pts=[(tip[0]+u*L,tip[1]+30*s*math.sin(u*3+t*6)*u) for u in [j/10 for j in range(11)]]
        d.line(pts,fill=OUT,width=int(40*s),joint="curve"); d.line(pts,fill=TONG,width=int(28*s),joint="curve"); tip=pts[-1]
    return tip
def ruler(d,x0,x1,y,txt):
    d.rounded_rectangle([x0,y,x1,y+70],12,fill=(255,230,120),outline=OUT,width=6)
    for k in range(19): x=x0+(x1-x0)*k/18; d.line([(x,y),(x,y+(30 if k%6==0 else 16))],fill=OUT,width=4)
    label(d,txt,(x0+x1)/2,y+120,60,fill=GOLD)
def acacia(d,x,y):
    d.rectangle([x-18,y,x+18,GROUND],fill=(110,75,50)); d.ellipse([x-200,y-90,x+200,y+60],fill=(100,150,60),outline=OUT,width=6)
    for k in range(7): d.ellipse([x-170+k*50-14,y+40-14,x-170+k*50+14,y+40+14],fill=(130,190,80))
t_esp=tl.wt("espinas",1); t_siete=tl.wt("siete",2); t_tuyo=tl.wt("tuyo",2); t_pie=tl.wt("pie",2)
def draw(t,i,lt):
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i in (0,3):
        k=0.85+0.15*math.sin(t*4); tip=giraffe(d,260,1.0,t,tongue=k)
        x0=260+260+125; ruler(d,x0,x0+300*k,830,"18 PULGADAS")
        hook(d,t,"¡SU LENGUA MIDE","18 PULGADAS!",s1=104,s2=120)
    elif i==1:
        label(d,"La JIRAFA",540,330,124)
        acacia(d,900,780)
        k=0 if t<t_esp-0.6 else min(1,(t-t_esp+0.6)/0.8); giraffe(d,280,1.0,t,tongue=0.2+0.6*ease(k))
        fact(d,t,t_esp,"¡agarra hojas entre espinas!",y=520,size=64,fill=GOLD)
    elif i==2:
        label(d,"¡7 HUESOS",540,320,120); label(d,"en el cuello!",540,450,100,fill=GOLD)
        v=0 if t<t_siete-0.2 else min(1,(t-t_siete+0.2)/1.2); giraffe(d,230,1.0,t,vert=max(v,0.001) if v>0 else 0)
        if t>t_tuyo-0.3: a=pop_in(t,t_tuyo-0.3); fit(d,"¡igual que tú!",790,900,int(70*a),maxw=520)
        if t>t_pie-0.3: a=pop_in(t,t_pie-0.3); fit(d,"cada uno:",790,1020,int(56*a),fill=GOLD,maxw=520); fit(d,"casi 1 pie",790,1100,int(64*a),fill=GOLD,maxw=520)
    label(d,"Animal del día #14",540,170,44)
    return im,d
fx=[(0.05,"slurp",0.6),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_esp,"leaves",0.5),(t_siete,"pop",0.5),(t_tuyo,"ding",0.5),(tl.SC[3][0]-0.1,"slurp",0.5)]
run(tl,draw,fx,"sabias_que_jirafa.mp4",bg=BG,num="#14")
