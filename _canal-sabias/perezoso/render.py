import sys; sys.path.insert(0,"/home/user/canal-sabias")
from comun5 import *
random.seed(10); tl=Timeline(5,tail=1.0)
BR=(150,110,75); FUR=(165,130,95); FACE=(235,215,180); MASK=(80,55,40)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((170,225,190),(60,140,90),y/H))
    for k in range(26):
        x=random.randint(-50,W+50); y=random.randint(560,1500); r=random.randint(40,90); d.ellipse([x-r,y-r*0.6,x+r,y+r*0.6],fill=mix((70,160,90),(40,120,70),random.random()))
    d.rectangle([860,560,940,H],fill=(110,75,50))
    return im.convert("RGBA")
BG=make_bg()
def branch(d,y): d.rounded_rectangle([-20,y-26,W+20,y+26],26,fill=(120,85,55),outline=OUT,width=7)
def leaf(d,x,y,s,ang=0):
    pts=[(x+math.cos(ang+a)*r*s,y+math.sin(ang+a)*r*s) for a,r in [(0,50),(0.8,26),(math.pi,50),(-0.8,26)]]
    d.polygon(pts,fill=(90,200,90),outline=OUT,width=5); d.line([(x-40*s*math.cos(ang),y-40*s*math.sin(ang)),(x+40*s*math.cos(ang),y+40*s*math.sin(ang))],fill=(40,120,50),width=3)
def sloth(d,cx,by,s,t,belly=False,grip=1.0):
    sw=math.sin(t*1.2)*14*s; cy=by+300*s
    for k in (-1,1):  # brazos al tronco
        hx=cx+k*120*s*grip; d.line([(hx,by),(cx+k*90*s+sw,cy-60*s)],fill=OUT,width=int(70*s)); d.line([(hx,by),(cx+k*90*s+sw,cy-60*s)],fill=FUR,width=int(54*s))
        for c in (-18,0,18): d.line([(hx+c*s,by-30*s),(hx+c*s+6*s,by+8*s)],fill=(70,50,40),width=int(9*s))
    d.ellipse([cx-130*s+sw,cy-120*s,cx+130*s+sw,cy+190*s],fill=FUR,outline=OUT,width=7)
    if belly: d.ellipse([cx-80*s+sw,cy-20*s,cx+80*s+sw,cy+140*s],fill=(200,170,130),outline=OUT,width=5)
    hx=cx+sw; hy=cy-150*s
    d.ellipse([hx-110*s,hy-95*s,hx+110*s,hy+95*s],fill=FUR,outline=OUT,width=7)
    d.ellipse([hx-85*s,hy-65*s,hx+85*s,hy+75*s],fill=FACE)
    for k in (-1,1):
        d.polygon([(hx+k*20*s,hy-25*s),(hx+k*80*s,hy-15*s),(hx+k*70*s,hy+15*s),(hx+k*25*s,hy+5*s)],fill=MASK)
        d.ellipse([hx+k*50*s-10*s,hy-14*s,hx+k*50*s+10*s,hy+6*s],fill=(20,15,15)); d.ellipse([hx+k*50*s-4*s,hy-11*s,hx+k*50*s+2*s,hy-5*s],fill="white")
    d.ellipse([hx-16*s,hy+12*s,hx+16*s,hy+34*s],fill=(60,40,35)); d.arc([hx-36*s,hy+20*s,hx+36*s,hy+58*s],20,160,fill=OUT,width=5)
    return hx,hy,cy
def calendar(d,x,y,s,txt,sub):
    d.rounded_rectangle([x-150*s,y-140*s,x+150*s,y+150*s],int(30*s),fill="white",outline=OUT,width=7)
    d.rounded_rectangle([x-150*s,y-140*s,x+150*s,y-60*s],int(30*s),fill=(230,60,70),outline=OUT,width=7)
    for k in (-1,1): d.rounded_rectangle([x+k*80*s-10*s,y-165*s,x+k*80*s+10*s,y-110*s],6,fill=OUT)
    label(d,sub,x,y-100*s,int(40*s)); d.text((x,y+40*s),txt,font=F(int(130*s)),fill=OUT,anchor="mm")
t_hoja=tl.wt("hoja",1); t_30=tl.wt("treinta",1); t_sem=tl.wt("semana",2); t_ban=tl.wt("baño",2)
def draw(t,i,lt):
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i in (0,3):
        branch(d,700); hx,hy,cy=sloth(d,420,700,1.25,t,True); hook(d,t,"¡HASTA UN MES","para hacer la digestión",s2=84)
        k=(t*0.25)%1; leaf(d,hx+(0)*k,hy+60+k*260,1.1,1.2+k*2)
        calendar(d,820,1120,0.85,"30","DÍAS")
    elif i==1:
        label(d,"El PEREZOSO",540,330,120); branch(d,700); hx,hy,cy=sloth(d,480,700,1.25,t,True)
        if t>t_hoja-0.2:
            k=min(1,(t-t_hoja+0.2)/4.5); leaf(d,hx+70*math.sin(k*9),hy+60+k*330,1.1,k*8)
        if t>t_30-0.3: a=pop_in(t,t_30-0.3); calendar(d,850,1180,0.75*a,"30","DÍAS")
        fact(d,t,t_30+0.3,"¡1 hoja = hasta 30 días!",y=1440,size=70)
    elif i==2:
        label(d,"1 VEZ POR",540,330,120); label(d,"SEMANA",540,460,110,fill=GOLD)
        down=0 if t<t_ban-0.3 else min(1,(t-t_ban+0.3)/1.2)
        branch(d,700); d.line([(480,700),(480,H)],fill=OUT,width=40); d.line([(480,700),(480,H)],fill=(80,150,60),width=26)
        sloth(d,480,700+380*ease(down),1.0,t,grip=1-0.8*min(1,down*3))
        if t>t_sem-0.3: a=pop_in(t,t_sem-0.3); calendar(d,840,1000,0.7*a,"7","DÍAS")
        if down>0: arrow(d,220,900,220,1200,GOLD)
        fact(d,t,t_ban,"¡baja al baño!",y=1440,size=80)
    label(d,"Animal del día #10",540,170,44)
    return im,d
fx=[(0.05,"yawn",0.6),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_hoja,"leaves",0.5),(t_30,"ding",0.5),(t_sem,"pop",0.5),(t_ban,"boing",0.5),(tl.SC[3][0]-0.1,"yawn",0.5)]
run(tl,draw,fx,"sabias_que_perezoso.mp4",bg=BG,num="#10")
