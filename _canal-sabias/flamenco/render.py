import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(10); tl=Timeline(4,tail=0.3)
GOLD=(255,214,60); PK=(250,110,150); PK2=(225,80,120); GRY=(200,200,205); OR=(255,150,60)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((255,215,170),(255,160,150),y/(H*0.62)) if y<H*0.62 else mix((90,170,200),(40,110,150),(y-H*0.62)/(H*0.38)))
    for k in range(8): x=random.randint(0,W); d.line([(x,int(H*0.62)),(x+random.randint(-30,30),int(H*0.62)-random.randint(60,160))],fill=(90,140,70),width=8)
    return im.convert("RGBA")
BG=make_bg()
def flamenco(d,cx,cy,s,t,col=PK,col2=PK2,blink=False,upside=0,oneleg=True,sleep=False):
    # patas
    d.line([(cx,cy+60*s),(cx,cy+420*s)],fill=col2,width=int(12*s)+1)
    if oneleg: d.line([(cx,cy+60*s),(cx+60*s,cy+180*s),(cx,cy+230*s)],fill=col2,width=int(12*s)+1)
    else: d.line([(cx+40*s,cy+60*s),(cx+40*s,cy+420*s)],fill=col2,width=int(12*s)+1)
    d.ellipse([cx-150*s,cy-70*s,cx+150*s,cy+90*s],fill=col,outline=OUT,width=7)
    d.polygon([(cx+120*s,cy-20*s),(cx+220*s,cy+10*s),(cx+120*s,cy+50*s)],fill=col2,outline=OUT)
    if sleep:
        hx,hy=cx-60*s,cy-90*s
        d.ellipse([hx-55*s,hy-45*s,hx+55*s,hy+45*s],fill=col,outline=OUT,width=6); d.line([(hx-25*s,hy),(hx+5*s,hy)],fill=OUT,width=5)
        return
    if upside>0:  # cuello hacia el agua, cabeza al revés
        nx,ny=cx-120*s,cy
        pts=[(nx,ny-10*s),(nx-80*s,ny-120*s*(1-upside)+40*s*upside),(nx-130*s,ny+180*s*upside)]
        d.line(pts,fill=col,width=int(34*s),joint="curve")
        hx,hy=pts[-1]; d.ellipse([hx-45*s,hy-40*s,hx+45*s,hy+40*s],fill=col,outline=OUT,width=6)
        d.polygon([(hx-20*s,hy+20*s),(hx+30*s,hy+30*s),(hx+10*s,hy+110*s)],fill=(40,30,40),outline=OUT)
        return
    nx,ny=cx-100*s,cy-20*s
    pts=[(nx,ny),(nx-60*s,ny-120*s),(nx+10*s,ny-230*s),(nx-30*s,ny-330*s)]
    d.line(pts,fill=col,width=int(34*s),joint="curve")
    hx,hy=pts[-1]; d.ellipse([hx-55*s,hy-48*s,hx+55*s,hy+48*s],fill=col,outline=OUT,width=6)
    d.polygon([(hx-45*s,hy-10*s),(hx-150*s,hy+20*s),(hx-120*s,hy+70*s),(hx-40*s,hy+25*s)],fill=(255,245,235),outline=OUT)
    d.polygon([(hx-120*s,hy+20*s),(hx-150*s,hy+20*s),(hx-120*s,hy+70*s)],fill=(40,30,40))
    ex,ey=hx-5*s,hy-12*s
    if blink: d.line([(ex-10*s,ey),(ex+10*s,ey)],fill=OUT,width=5)
    else: d.ellipse([ex-11*s,ey-11*s,ex+11*s,ey+11*s],fill=OUT); d.ellipse([ex-4*s,ey-7*s,ex+1*s,ey-2*s],fill="white")
def chick(d,cx,cy,s,t,blink=False):
    d.line([(cx-20*s,cy+70*s),(cx-20*s,cy+180*s)],fill=(120,120,130),width=int(10*s)); d.line([(cx+20*s,cy+70*s),(cx+20*s,cy+180*s)],fill=(120,120,130),width=int(10*s))
    d.ellipse([cx-100*s,cy-60*s,cx+100*s,cy+90*s],fill=GRY,outline=OUT,width=7)
    d.ellipse([cx-90*s,cy-170*s,cx+30*s,cy-50*s],fill=GRY,outline=OUT,width=7)
    d.polygon([(cx-80*s,cy-115*s),(cx-150*s,cy-100*s),(cx-80*s,cy-90*s)],fill=(60,60,70),outline=OUT)
    ex,ey=cx-40*s,cy-125*s
    if blink: d.line([(ex-10*s,ey),(ex+10*s,ey)],fill=OUT,width=5)
    else: d.ellipse([ex-11*s,ey-11*s,ex+11*s,ey+11*s],fill=OUT); d.ellipse([ex-4*s,ey-7*s,ex+1*s,ey-2*s],fill="white")
def shrimp(d,x,y,r):
    d.arc([x-r,y-r,x+r,y+r],200,520,fill=OR,width=int(r*0.6)); d.ellipse([x+r*0.5,y-r*1.0,x+r*0.8,y-r*0.7],fill=OUT)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_alg=tl.wt("algas",1); t_zan=tl.wt("zanahoria",1); t_pata=tl.wt("pata",2); t_rev=tl.wt("revés",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.6)%3.0)<0.12
    label(d,"Animal del día #4",540,170,44,fill=(255,255,255))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"¡NACE GRIS!",540,340,int(150*a),fill="white")
        chick(d,280,1000,1.1,t,blink); flamenco(d,770,930,0.95,t,blink=blink)
        for k in range(3): d.polygon([(450+k*45,960),(495+k*45,990),(450+k*45,1020)],fill=(255,255,255,200))
        label(d,"y se vuelve ROSADO",540,1430,int(74*a),fill=PK)
    elif i==1:
        label(d,"El FLAMENCO",540,330,110,fill="white")
        flamenco(d,620,960,1.0,t,blink=blink)
        if t>t_alg-0.3:
            a=min(1.1,back((t-t_alg+0.3)/0.4))
            for k in range(4): shrimp(d,170+k*95,1230+15*math.sin(t*4+k),int(42*a))
            label(d,"algas + camaroncitos",540,1350,int(62*a),fill="white")
        if t>t_zan-0.3:
            a=min(1.1,back((t-t_zan+0.3)/0.4))
            d.polygon([(900,1120),(860,1290),(940,1290)],fill=OR,outline=OUT); d.polygon([(900,1120),(880,1080),(920,1080)],fill=(80,170,70))
            label(d,"= el color de la zanahoria",540,1440,int(54*a),fill=GOLD)
    elif i==2:
        if t<t_pata-0.4:
            label(d,"¡COME AL REVÉS!",540,350,100,fill=GOLD)
            u=min(1,max(0,(t-tl.SC[2][0]-0.1)/0.6)); flamenco(d,640,860,1.15,t,blink=blink,upside=max(0.01,u),oneleg=False)
        else:
            label(d,"¡DUERME EN 1 PATA!",540,350,96,fill=GOLD)
            flamenco(d,560,860,1.15,t,sleep=True)
            for k in range(3): z=(t*0.8+k*0.33)%1; label(d,"z",700+k*40+40*z,700-120*z-k*30,int(50+20*k),fill=(255,255,255))
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"chirp",0.6),(0.5,"pop",0.4),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_alg,"splash",0.5),(t_zan,"ding",0.5),(tl.SC[2][0]+0.3,"splash",0.5),(t_pata,"twinkle",0.5),(tl.SC[3][0]-0.2,"chirp",0.6)]
build_audio_video(tl,fx,"sabias_que_flamenco.mp4"); print("ok",round(tl.TOTAL,1))
