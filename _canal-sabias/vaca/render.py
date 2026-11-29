import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(101); tl=Timeline(4); USER="@MariaGarcia-jw5jq"
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((150,215,250),(210,240,255),min(1,y/1200)))
    d.ellipse([800,150,960,310],fill=(255,235,130))
    for x,y in [(120,260),(560,200)]: d.ellipse([x,y,x+200,y+70],fill="white"); d.ellipse([x+50,y-35,x+150,y+40],fill="white")
    d.ellipse([-300,1050,800,1500],fill=(120,200,100),outline=OUT,width=8); d.ellipse([400,1080,1400,1500],fill=(105,185,90),outline=OUT,width=8)
    d.rectangle([0,1300,W,H],fill=(105,185,90))
    for x in range(40,W,170): d.rectangle([x,1180,x+24,1320],fill=(230,220,200),outline=OUT,width=5)
    d.rectangle([0,1210,W,1230],fill=(230,220,200),outline=OUT,width=4)
    for x,y in [(200,1450),(860,1480),(520,1550)]:
        for k in range(5): d.ellipse([x+math.cos(k*1.26)*20-12,y+math.sin(k*1.26)*20-12,x+math.cos(k*1.26)*20+12,y+math.sin(k*1.26)*20+12],fill="white")
        d.ellipse([x-9,y-9,x+9,y+9],fill=(255,210,80))
    return im.convert("RGBA")
BG=make_bg()
def cow(im,cx,cy,s,t,blink=False,chew=0,spots=0,flip=False,happy=False,bow=None):
    d=ImageDraw.Draw(im); fx=-1 if flip else 1
    for k,lx in enumerate([-150,-80,90,160]):
        x=cx+lx*s*fx; d.rounded_rectangle([x-24*s,cy+60*s,x+24*s,cy+260*s],int(20*s),fill="white",outline=OUT,width=7)
        d.rounded_rectangle([x-28*s,cy+235*s,x+28*s,cy+275*s],int(10*s),fill=(70,55,50),outline=OUT,width=6)
    tx=cx-250*s*fx; d.line([(tx,cy-40*s),(tx-50*s*fx,cy+80*s+15*s*math.sin(t*3))],fill=OUT,width=int(10*s)); d.ellipse([tx-50*s*fx-18*s,cy+80*s-18*s,tx-50*s*fx+18*s,cy+80*s+18*s],fill=OUT)
    d.ellipse([cx-260*s,cy-130*s,cx+260*s,cy+130*s],fill="white",outline=OUT,width=9)
    for (sx,sy,r) in [(-120,-40,60),(60,30,50),(150,-60,40)][:3]:
        d.ellipse([cx+sx*s*fx-r*s,cy+sy*s-r*s*0.8,cx+sx*s*fx+r*s,cy+sy*s+r*s*0.8],fill=(40,35,40))
    d.ellipse([cx+20*s*fx-50*s,cy+90*s,cx+20*s*fx+50*s,cy+140*s],fill=(250,180,190),outline=OUT,width=5)
    hx,hy=cx+270*s*fx,cy-110*s
    for ex in (-1,1): d.ellipse([hx+ex*95*s-40*s,hy-80*s,hx+ex*95*s+40*s,hy-40*s],fill="white",outline=OUT,width=6)
    for ex in (-1,1): d.polygon([(hx+ex*45*s,hy-95*s),(hx+ex*65*s,hy-145*s),(hx+ex*80*s,hy-90*s)],fill=(240,220,170),outline=OUT)
    d.ellipse([hx-100*s,hy-100*s,hx+100*s,hy+100*s],fill="white",outline=OUT,width=8)
    d.ellipse([hx-40*s,hy-100*s,hx+40*s,hy-30*s],fill=(40,35,40))
    my=hy+60*s+chew*6*s; d.ellipse([hx-80*s,my-45*s,hx+80*s,my+50*s],fill=(250,180,190),outline=OUT,width=7)
    for nx in (-1,1): d.ellipse([hx+nx*35*s-10*s,my-12*s,hx+nx*35*s+10*s,my+8*s],fill=(170,90,110))
    for ex in (-1,1):
        x,y=hx+ex*42*s,hy-25*s
        if blink or happy: d.arc([x-22*s,y-10*s,x+22*s,y+16*s],200,340,fill=OUT,width=7)
        else: d.ellipse([x-22*s,y-25*s,x+22*s,y+25*s],fill="white",outline=OUT,width=5); d.ellipse([x-10*s,y-10*s,x+12*s,y+16*s],fill=(30,20,40)); d.ellipse([x-5*s,y-6*s,x+2*s,y+1*s],fill="white")
    if bow: d.polygon([(hx-30*s,hy-110*s),(hx-80*s,hy-140*s),(hx-80*s,hy-80*s)],fill=bow,outline=OUT); d.polygon([(hx-30*s,hy-110*s),(hx+20*s,hy-140*s),(hx+20*s,hy-80*s)],fill=bow,outline=OUT)
def stomach(d,cx,cy,s,t,k):
    parts=[("Panza",(255,170,120),(-130,-60,120,95)),("Redecilla",(250,200,120),(110,-110,60,50)),("Librillo",(200,220,140),(130,30,65,55)),("Cuajar",(170,210,250),(10,110,90,55))]
    for j,(name,col,(dx,dy,rx,ry)) in enumerate(parts):
        a=back((k-j*0.25)/0.4)
        if a<=0.02: continue
        a=min(a,1.1); d.ellipse([cx+dx*s-rx*s*a,cy+dy*s-ry*s*a,cx+dx*s+rx*s*a,cy+dy*s+ry*s*a],fill=col,outline=OUT,width=7)
        label(d,f"{j+1}",cx+dx*s,cy+dy*s-12*s,int(54*s*a),fill="white"); label(d,name,cx+dx*s,cy+dy*s+38*s,int(30*s*a),fill="white")
def hr_line(d,x0,y,w,t,calm):
    pts=[]
    for k in range(60):
        xx=x0+k*w/60; ph=(k/60*6+t*2)%1
        amp=(30 if calm else 70)*math.exp(-((ph-0.5)/(0.07 if calm else 0.05))**2)
        if not calm: amp+=40*math.exp(-((((k/60*12+t*4)%1)-0.5)/0.05)**2)
        pts.append((xx,y-amp))
    d.line(pts,fill=(120,230,150) if calm else (240,80,80),width=8)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_sab=tl.wt("sabías",0); t_ami=tl.wt("amigas?",0); t_tran=tl.wt("tranquilas,",1); t_sep=tl.wt("separan,",1); t_cua=tl.wt("cuatro",2); t_rum=tl.wt("rumiando,",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    blink=((t+0.7)%3.3)<0.13; bob=6*math.sin(t*2.2); pop=back((t-0.15)/0.5)
    if i==0:
        if t<t_ami: cow(im,460,1020+bob,max(0.01,0.85*pop) if t<0.8 else 0.85,t,blink)
        else:
            k=ease((t-t_ami)/0.6); cow(im,lerp(460,300,k),1060+bob,0.62,t,blink,happy=True); cow(im,lerp(1200,780,k),1060+bob,0.62,t,blink,flip=True,happy=True,bow=(255,110,160)); d=ImageDraw.Draw(im,"RGBA")
            heart(d,540,780+10*math.sin(t*4),110*min(1.1,back((t-t_ami)/0.4)))
        d=ImageDraw.Draw(im,"RGBA"); thanks(d,t,USER,t_sab-0.3)
        if t>t_sab-0.1: title_sabias(d,t-(t_sab-0.1))
        if t>t_ami: label(d,"¡Mejores amigas!",540,500,int(84*min(1.1,back((t-t_ami)/0.4))),fill=(255,214,60))
    elif i==1:
        sep=t>t_sep
        k=ease((t-t_sep)/0.6) if sep else 0
        cow(im,lerp(300,140,k),1100+bob,0.55,t,blink,happy=not sep); cow(im,lerp(780,950,k),1100+bob,0.55,t,blink,flip=True,happy=not sep,bow=(255,110,160)); d=ImageDraw.Draw(im,"RGBA")
        d.rounded_rectangle([140,560,940,760],30,fill=(20,30,40,220),outline=OUT,width=6); hr_line(d,170,700,740,t,not sep)
        label(d,"Ritmo del corazón",540,600,44,fill="white")
        label(d,"¡Tranquila!" if not sep else "¡Estrés!",540,320,100,fill=(120,230,150) if not sep else (240,90,90))
        if not sep: heart(d,540,900,90)
    elif i==2:
        label(d,"Estómago con",540,300,90); label(d,"¡4 partes!",540,420,120,fill=(255,214,60))
        cow(im,540,1220+bob,0.55,t,blink,chew=math.sin(t*12) if t>t_rum else 0); d=ImageDraw.Draw(im,"RGBA")
        stomach(d,560,830,1.6,t,(t-t_cua)/1.2 if t>t_cua else 0)
        if t>t_rum: label(d,"8 h al día rumiando",540,1560-130,56,fill="white")
    else:
        cow(im,540,1200+bob,0.6,t,blink,happy=True); d=ImageDraw.Draw(im,"RGBA")
        cta(d,t,tl,3)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(0.4,"moo",0.6),(t_sab,"whoosh",0.35),(t_ami,"twinkle",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_sep,"boing",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_cua,"pop",0.5),(t_cua+0.3,"pop",0.5),(t_cua+0.6,"pop",0.5),(t_cua+0.9,"ding",0.5),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.SC[3][0]+0.2,"moo",0.5),(tl.wt("suscr",3),"ding",0.5),(tl.wt("like",3),"pop",0.6),(tl.wt("comenta",3),"pop",0.6),(tl.wt("comparte",3),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_vaca.mp4"); print("ok",round(tl.TOTAL,1))
