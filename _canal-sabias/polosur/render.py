import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(111); tl=Timeline(5)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((70,120,200),(170,205,240),min(1,y/1300)))
    return im.convert("RGBA")
SKY=make_bg()
def mountains(d,base,h,col=(175,195,225)):
    pts=[(0,H)]; 
    for k in range(8): pts+= [(k*160,base),(k*160+80,base-h*(0.7+0.3*((k*37)%5)/5))]
    pts+=[(W,base),(W,H)]; d.polygon(pts,fill=col,outline=OUT)
    for k in range(8): x=k*160+80; y=base-h*(0.7+0.3*((k*37)%5)/5); d.polygon([(x,y),(x-28,y+50),(x+28,y+50)],fill="white")
SNOW=[(random.uniform(0,W),random.uniform(0,H),random.uniform(3,8),random.uniform(60,150)) for _ in range(50)]
def plane(d,x,y,s,t,tilt=0):
    d.ellipse([x-200*s,y-45*s,x+180*s,y+45*s],fill=(240,140,60),outline=OUT,width=7)
    d.rounded_rectangle([x-60*s,y-10*s-tilt,x+60*s,y+10*s-tilt],8,fill=(200,110,50))
    d.polygon([(x-40*s,y-5*s),(x+70*s,y-5*s),(x+30*s,y-20*s),(x-80*s,y-20*s)],fill=(220,120,55),outline=OUT)
    d.rectangle([x-260*s,y-12*s,x+260*s,y+8*s],fill=(230,130,60),outline=OUT,width=5)
    d.polygon([(x-200*s,y-10*s),(x-250*s,y-80*s),(x-170*s,y-20*s)],fill=(230,130,60),outline=OUT)
    for k in range(3): d.ellipse([x-20*s+k*45*s,y-30*s,x+10*s+k*45*s,y-5*s],fill=(200,230,250),outline=OUT,width=3)
    px=x+185*s; a=t*40; d.line([(px,y-60*s*math.cos(a)),(px,y+60*s*math.cos(a))],fill=OUT,width=int(10*s)); d.ellipse([px-12*s,y-12*s,px+12*s,y+12*s],fill=OUT)
    for wx in (-60,60): d.line([(x+wx*s,y+40*s),(x+wx*s,y+75*s)],fill=OUT,width=5); d.ellipse([x+wx*s-16*s,y+70*s,x+wx*s+16*s,y+100*s],fill=OUT)
def bag(d,x,y,s,rot=0):
    d.rounded_rectangle([x-40*s,y-50*s,x+40*s,y+50*s],int(12*s),fill=(190,160,110),outline=OUT,width=5); d.text((x,y),"COMIDA",font=F(int(17*s)),fill=OUT,anchor="mm")
def globe(d,cx,cy,r,t,mark):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(90,160,230),outline=OUT,width=8)
    d.ellipse([cx-r*0.9,cy+r*0.35,cx+r*0.9,cy+r*1.02],fill="white",outline=OUT,width=5)
    for dx,dy,rr in [(-0.3,-0.3,0.25),(0.35,-0.1,0.2),(0.05,0.0,0.15)]: d.ellipse([cx+dx*r-rr*r,cy+dy*r-rr*r,cx+dx*r+rr*r,cy+dy*r+rr*r],fill=(110,190,110))
    if mark>0:
        x,y=cx,cy+r*0.75; d.line([(x,y),(x,y-110*mark)],fill=OUT,width=6); d.polygon([(x,y-110*mark),(x+60,y-90*mark),(x,y-70*mark)],fill=(220,50,60),outline=OUT)
        label(d,"Polo Sur",x,y+60,50,fill="white")
def clock(d,cx,cy,r,k):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill="white",outline=OUT,width=8)
    for j in range(12): a=j*math.pi/6; d.line([(cx+0.8*r*math.cos(a),cy+0.8*r*math.sin(a)),(cx+0.92*r*math.cos(a),cy+0.92*r*math.sin(a))],fill=OUT,width=5)
    a=-math.pi/2+k*19*2*math.pi; d.line([(cx,cy),(cx+0.7*r*math.cos(a),cy+0.7*r*math.sin(a))],fill=(220,50,60),width=8)
    a2=-math.pi/2+k*19/12*2*math.pi; d.line([(cx,cy),(cx+0.45*r*math.cos(a2),cy+0.45*r*math.sin(a2))],fill=OUT,width=12)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_avion=tl.wt("avión",0); t_polo=tl.wt("Sur?",0); t_mont=tl.wt("montañas",1); t_pes=tl.wt("pesaba",1); t_tir=tl.wt("Tiraron",2); t_pasar=tl.wt("pasar!",2); t_19=tl.wt("diecinueve",3)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=SKY.copy(); d=ImageDraw.Draw(im,"RGBA")
    for x,y0,r,v in SNOW: y=(y0+t*v)%H; xx=x+15*math.sin(t+y0); d.ellipse([xx-r,y-r,xx+r,y+r],fill=(255,255,255,210))
    if i==0:
        title_sabias(d,t,200); label(d,"Un día como hoy · 1929",540,360,58,fill=(40,60,140),stroke="white")
        globe(d,540,1000,300,t,ease((t-t_polo)/0.6) if t>t_polo else 0)
        if t>t_avion:
            a=ease((t-t_avion)/1.5); ang=lerp(math.pi*1.1,math.pi*0.45,a)
            plane(d,540+380*math.cos(ang),1000+380*math.sin(ang)*0.8,0.6,t)
    elif i==1:
        label(d,"Expedición de Richard Byrd",540,300,62,fill=(40,60,140),stroke="white")
        mountains(d,1500,lerp(300,560,ease((t-t_mont)/0.8)) if t>t_mont else 300)
        y=lerp(800,1080,ease((t-t_pes)/1.0)) if t>t_pes else 800; shake=6*math.sin(t*30) if t>t_pes else 0
        plane(d,lerp(-200,520,ease(lt/1.2)),y+shake,1.2,t)
        if t>t_pes: label(d,"¡Muy pesado!",540,560,int(90*min(1.1,back((t-t_pes)/0.4))),fill=(220,50,60),stroke="white")
    elif i==2:
        mountains(d,1500,560)
        k=ease((t-t_tir-0.8)/1.6) if t>t_tir else 0
        py=lerp(1080,620,k); plane(d,520,py,1.2,t)
        if t>t_tir:
            for j in range(4):
                ft=t-t_tir-j*0.3
                if ft>0 and ft<2.5: bag(d,470+j*60+ft*40,py+90+ft*ft*180,1.2)
            label(d,"¡Fuera la comida!",540,360,90,fill=(255,214,60),stroke=OUT)
        if t>t_pasar-0.3: label(d,"¡Lo lograron!",540,480,int(90*min(1.1,back((t-t_pasar+0.3)/0.4))),fill=(80,170,90),stroke="white")
    elif i==3:
        label(d,"Volvieron a salvo",540,300,90,fill=(40,60,140),stroke="white")
        clock(d,540,900,260,ease((t-t_19+0.5)/2.0) if t>t_19-0.5 else 0)
        label(d,"~19 horas",540,1270,110,fill=(255,214,60),stroke=OUT)
    else:
        plane(d,540,1250+10*math.sin(t*3),0.7,t); cta(d,t,tl,4)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(t_avion,"plane",0.5),(t_polo,"ding",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_mont,"wind",0.5),(t_pes,"boing",0.45),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_tir,"pop",0.5),(t_tir+0.3,"pop",0.5),(t_tir+0.6,"pop",0.5),(t_pasar,"twinkle",0.5),(tl.SC[3][0]-0.3,"whoosh",0.4),(t_19,"ding",0.5),(tl.SC[4][0]-0.3,"whoosh",0.4),(tl.wt("suscr",4),"ding",0.5),(tl.wt("like",4),"pop",0.6),(tl.wt("comenta",4),"pop",0.6),(tl.wt("comparte",4),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_polosur.mp4"); print("ok",round(tl.TOTAL,1))
