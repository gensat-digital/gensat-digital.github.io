import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(13); tl=Timeline(4,tail=0.3)
GOLD=(255,214,60); GY=(160,165,175); GY2=(120,125,135); WHT=(240,240,245); RED=(230,50,80)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((255,220,170),(150,200,150),y/H))
    d.line([(80,H),(560,700),(1000,520)],fill=(120,85,55),width=60)
    for k in range(18):
        x=random.randint(0,W); y=random.randint(300,1300); d.ellipse([x-60,y-22,x+60,y+22],fill=(110,170,120))
    return im.convert("RGBA")
BG=make_bg()
def koala(d,cx,cy,s,t,sleep=True):
    br=math.sin(t*2)*6*s
    d.ellipse([cx-150*s,cy-60*s-br,cx+150*s,cy+220*s],fill=GY,outline=OUT,width=7)
    d.ellipse([cx-90*s,cy+10*s,cx+90*s,cy+200*s],fill=WHT)
    for k in (-1,1):  # orejas
        ex=cx+k*150*s; d.ellipse([ex-80*s,cy-250*s,ex+80*s,cy-90*s],fill=GY,outline=OUT,width=7); d.ellipse([ex-45*s,cy-215*s,ex+45*s,cy-125*s],fill=WHT)
    d.ellipse([cx-160*s,cy-260*s,cx+160*s,cy+20*s],fill=GY,outline=OUT,width=7)
    d.ellipse([cx-45*s,cy-150*s,cx+45*s,cy-40*s],fill=(60,55,65))
    for k in (-1,1):
        ex,ey=cx+k*80*s,cy-150*s
        if sleep: d.arc([ex-25*s,ey-15*s,ex+25*s,ey+15*s],20,160,fill=OUT,width=6)
        else: d.ellipse([ex-14*s,ey-14*s,ex+14*s,ey+14*s],fill=OUT); d.ellipse([ex-5*s,ey-9*s,ex+2*s,ey-2*s],fill="white")
    for k in (-1,1): d.ellipse([cx+k*130*s-40*s,cy+40*s,cx+k*130*s+40*s,cy+110*s],fill=GY2,outline=OUT,width=5)
def zz(d,x,y,t):
    for k in range(3): z=(t*0.7+k*0.33)%1; label(d,"z",x+40*z+k*30,y-130*z-k*30,int(46+18*k),fill="white")
def finger(d,x,y,s,col):
    d.rounded_rectangle([x-90*s,y-130*s,x+90*s,y+130*s],int(80*s),fill=col,outline=OUT,width=6)
    for k in range(7): r=(20+k*11)*s; d.arc([x-r,y-r*1.25,x+r,y+r*1.25],200,340,fill=OUT,width=4); d.arc([x-r,y-r*1.25+12,x+r,y+r*1.25+12],20,160,fill=OUT,width=4)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_rama=tl.wt("ramas",1); t_hue=tl.wt("huellas",2); t_per=tl.wt("persona",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    label(d,"Animal del día #7",540,170,44,fill=(255,255,255))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"¡DUERME",540,330,int(130*a),fill="white"); label(d,"22 HORAS AL DÍA!",540,480,int(100*a),fill=GOLD)
        koala(d,540,1000,1.25,t); zz(d,760,800,t)
    elif i==1:
        label(d,"El KOALA",540,330,120,fill="white")
        koala(d,560,980,1.2,t,sleep=((t%3)>0.4) or t<t_rama); zz(d,780,800,t)
        if t>t_rama-0.3: a=min(1.1,back((t-t_rama+0.3)/0.4)); label(d,"duerme entre las ramas",540,1450,int(64*a),fill=GOLD)
    elif i==2:
        label(d,"¡HUELLAS DIGITALES",540,330,90,fill="white"); label(d,"como las tuyas!",540,450,84,fill=GOLD)
        if t>t_hue-0.4:
            a=min(1.05,back((t-t_hue+0.4)/0.4)); finger(d,330,900,a,(200,200,210)); label(d,"koala",330,1120,52,fill="white")
        if t>t_per-0.4:
            a=min(1.05,back((t-t_per+0.4)/0.4)); finger(d,750,900,a,(240,200,170)); label(d,"persona",750,1120,52,fill="white")
            label(d,"=",540,900,int(110*a),fill=GOLD)
        if t<t_hue-0.4: koala(d,540,1000,1.1,t,sleep=False)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"snore",0.6),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_rama,"leaves",0.5),(t_hue,"pop",0.5),(t_per,"ding",0.5),(tl.SC[3][0]-0.2,"snore",0.6)]
build_audio_video(tl,fx,"sabias_que_koala.mp4"); print("ok",round(tl.TOTAL,1))
