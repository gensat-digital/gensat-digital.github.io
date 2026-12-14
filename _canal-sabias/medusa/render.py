import sys; sys.path.insert(0,"/home/user/canal-sabias")
from comun5 import *
random.seed(11); tl=Timeline(5,tail=1.0)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((40,90,170),(10,25,70),y/H))
    for k in range(70):
        x,y=random.randint(0,W),random.randint(0,1650); r=random.randint(2,5); d.ellipse([x-r,y-r,x+r,y+r],fill=(150,200,255))
    d.ellipse([-300,1650,W+300,2300],fill=(70,80,120)); d.ellipse([-300,1660,W+300,2310],outline=(40,45,80),width=8)
    return im.convert("RGBA")
BG=make_bg()
PINK=(255,140,190); RED=(235,60,80)
def jelly(d,cx,cy,s,t,col=PINK,ph=0):
    p=1+0.06*math.sin(t*4+ph)
    d.ellipse([cx-170*s*p,cy-170*s*p,cx+170*s*p,cy+170*s*p],fill=(255,170,220,45))
    for k in range(10):
        x0=cx-120*s+k*26.6*s; pts=[(x0+16*s*math.sin(t*3+ph+k+j*0.7),cy+j*26*s) for j in range(10)]
        d.line(pts,fill=(255,200,230,200),width=max(2,int(6*s)),joint="curve")
    for k in (-1,0,1):
        pts=[(cx+k*40*s+22*s*math.sin(t*2.4+ph+j*0.6+k),cy+j*24*s) for j in range(8)]
        d.line(pts,fill=(255,120,170,230),width=max(3,int(16*s)),joint="curve")
    w=140*s*p; h=120*s/p
    d.pieslice([cx-w,cy-h,cx+w,cy+h],180,360,fill=col+(215,),outline=OUT,width=max(3,int(7*s)))
    d.ellipse([cx-w,cy-14*s,cx+w,cy+14*s],fill=col+(235,),outline=OUT,width=max(3,int(6*s)))
    d.ellipse([cx-46*s,cy-80*s,cx+46*s,cy-14*s],fill=RED+(230,))
    d.ellipse([cx-90*s,cy-95*s,cx-50*s,cy-60*s],fill=(255,255,255,140))
def polyp(d,x,y,s,t,n=1):
    sw=math.sin(t*2)*10*s
    d.line([(x,y),(x+sw,y-150*s)],fill=OUT,width=int(30*s)+6); d.line([(x,y),(x+sw,y-150*s)],fill=(250,170,200),width=int(30*s))
    hx,hy=x+sw,y-165*s
    for k in range(7):
        a=math.radians(200+k*23); d.line([(hx,hy),(hx+60*s*math.cos(a),hy+60*s*math.sin(a)-10*s*math.sin(t*4+k))],fill=(255,200,230),width=max(2,int(8*s)))
    d.ellipse([hx-30*s,hy-24*s,hx+30*s,hy+24*s],fill=PINK,outline=OUT,width=5)
    return hx,hy
def cyc(d,t):
    for k,(a0,a1) in enumerate([(200,330),(20,150)]):
        pts=[(540+300*math.cos(math.radians(a)),1020+300*math.sin(math.radians(a))) for a in range(a0,a1,5)]
        d.line(pts,fill=OUT,width=26); d.line(pts,fill=GOLD,width=14)
        x1,y1=pts[-1]; x0,y0=pts[-3]; arrow(d,x0,y0,x1,y1,GOLD,14)
t_enc=tl.wt("encoge",1); t_beb=tl.wt("bebé",1); t_fon=tl.wt("fondo",2); t_nac=tl.wt("nacen",2); t_igu=tl.wt("iguales",2)
def draw(t,i,lt):
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i in (0,3):
        hook(d,t,"¡VUELVE A SER","BEBÉ!",s1=118,s2=150,y2=500)
        cyc(d,t); jelly(d,330,820,0.95,t); polyp(d,760,1330,1.3,t)
        label(d,"adulta",300,1110,54,fill="white"); label(d,"bebé",780,1400,54,fill=GOLD)
        label(d,"una y otra vez",540,1460,56,fill="white") if i==0 and t>1.5 else None
    elif i==1:
        label(d,"La MEDUSA",540,320,120); label(d,"INMORTAL",540,450,120,fill=GOLD)
        k=0 if t<t_enc-0.2 else min(1,(t-t_enc+0.2)/1.6)
        if k<1: jelly(d,540,900+500*ease(k),1.5*(1-0.8*ease(k)),t)
        if k>0.7: a=pop_in(t,t_enc+1.0,0.5,1.0); polyp(d,540,1650,1.6*a,t)
        fact(d,t,t_beb,"¡vuelve a ser bebé!",y=1000,size=86)
    elif i==2:
        label(d,"¡NACEN",540,320,120); label(d,"MEDUSAS NUEVAS!",540,450,100,fill=GOLD)
        for x in (300,540,780): polyp(d,x,1650,1.4,t+x)
        if t>t_nac-0.2:
            for j in range(6):
                u=((t-t_nac+0.2)*0.35+j/6)%1; x=300+240*(j%3)+30*math.sin(t*2+j); jelly(d,x,1380-u*700,0.25+0.25*u,t,ph=j)
        fact(d,t,t_igu,"¡iguales a ella!",y=600,size=86,fill="white")
    label(d,"Animal del día #11",540,170,44)
    return im,d
fx=[(0.05,"twinkle",0.5),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_enc,"boing",0.5),(t_beb,"twinkle",0.5),(t_nac,"bubbles",0.5),(t_igu,"ding",0.5),(tl.SC[3][0]-0.1,"twinkle",0.5)]
run(tl,draw,fx,"sabias_que_medusa.mp4",bg=BG,num="#11")
