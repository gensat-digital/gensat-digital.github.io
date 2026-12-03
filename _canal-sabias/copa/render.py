import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(66); tl=Timeline(4)
GOLD=(255,205,60); GOLD2=(220,160,30)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((90,170,240),(150,210,250),y/700) if y<700 else ((60,170,80) if (y//120)%2 else (50,155,70)))
    d.line([(0,1000),(W,1000)],fill="white",width=8); d.ellipse([340,860,740,1140],outline="white",width=8)
    return im.convert("RGBA")
BG=make_bg()
def trophy(d,cx,cy,s,shine=0,t=0):
    d.polygon([(cx-90*s,cy+160*s),(cx+90*s,cy+160*s),(cx+70*s,cy+100*s),(cx-70*s,cy+100*s)],fill=(70,50,140),outline=OUT)
    d.rectangle([cx-30*s,cy+20*s,cx+30*s,cy+100*s],fill=GOLD2,outline=OUT,width=5)
    d.polygon([(cx-40*s,cy+30*s),(cx-120*s,cy-150*s),(cx-40*s,cy-90*s)],fill=GOLD,outline=OUT); d.polygon([(cx+40*s,cy+30*s),(cx+120*s,cy-150*s),(cx+40*s,cy-90*s)],fill=GOLD,outline=OUT)
    d.ellipse([cx-80*s,cy-200*s,cx+80*s,cy-140*s],fill=GOLD,outline=OUT,width=5); d.chord([cx-80*s,cy-210*s,cx+80*s,cy-20*s],0,180,fill=GOLD,outline=OUT,width=5)
    d.ellipse([cx-28*s,cy-130*s,cx+28*s,cy-74*s],fill=GOLD,outline=OUT,width=4)
    if shine:
        for k in range(6): a=k*1.05+t*1.5; sparkle(d,cx+170*s*math.cos(a),cy-40*s+150*s*math.sin(a),18*s)
def dog(d,cx,cy,s,t,blink=False,sniff=0):
    d.ellipse([cx-120*s,cy-60*s,cx+120*s,cy+80*s],fill=(255,255,255),outline=OUT,width=7); d.ellipse([cx-40*s,cy-50*s,cx+40*s,cy+10*s],fill=(40,40,45))
    for k in (-80,-30,40,90): d.rounded_rectangle([cx+k*s-16*s,cy+50*s,cx+k*s+16*s,cy+140*s],10,fill="white",outline=OUT,width=5)
    w=20*math.sin(t*14); d.line([(cx-115*s,cy-10*s),(cx-170*s,cy-70*s+w*s)],fill=OUT,width=int(22*s)); d.line([(cx-115*s,cy-10*s),(cx-170*s,cy-70*s+w*s)],fill="white",width=int(12*s))
    hx,hy=cx+150*s,cy-80*s+sniff*40*s
    d.ellipse([hx-80*s,hy-75*s,hx+80*s,hy+75*s],fill="white",outline=OUT,width=7); d.ellipse([hx-90*s,hy-70*s,hx-30*s,hy+40*s],fill=(40,40,45),outline=OUT,width=5)
    d.ellipse([hx+40*s,hy+5*s,hx+125*s,hy+60*s],fill="white",outline=OUT,width=6); d.ellipse([hx+100*s,hy+5*s,hx+132*s,hy+35*s],fill=OUT)
    if blink: d.arc([hx-5*s,hy-25*s,hx+30*s,hy],200,340,fill=OUT,width=5)
    else: d.ellipse([hx-2*s,hy-30*s,hx+28*s,hy],fill=OUT); d.ellipse([hx+8*s,hy-26*s,hx+16*s,hy-18*s],fill="white")
    d.arc([hx+50*s,hy+30*s,hx+100*s,hy+70*s],20,160,fill=OUT,width=4)
def bush(d,cx,cy,s):
    for dx,dy,r in [(-110,0,90),(0,-50,110),(110,0,90),(0,30,100)]: d.ellipse([cx+dx*s-r*s,cy+dy*s-r*s,cx+dx*s+r*s,cy+dy*s+r*s],fill=(40,130,60),outline=OUT,width=6)
def thief(d,cx,cy,s,blink):
    d.rounded_rectangle([cx-110*s,cy+90*s,cx+110*s,cy+420*s],int(50*s),fill=(60,60,70),outline=OUT,width=7)
    for k in range(4): d.rectangle([cx-110*s,cy+130*s+k*70*s,cx+110*s,cy+160*s+k*70*s],fill=(240,240,240))
    d.ellipse([cx-95*s,cy-100*s,cx+95*s,cy+100*s],fill=(245,210,180),outline=OUT,width=7); d.rectangle([cx-95*s,cy-35*s,cx+95*s,cy+15*s],fill=OUT)
    for k in (-1,1): d.ellipse([cx+k*35*s-12*s,cy-22*s,cx+k*35*s+12*s,cy+2*s],fill="white")
    d.chord([cx-98*s,cy-110*s,cx+98*s,cy+20*s],180,360,fill=(60,60,70))
def paper(d,cx,cy,s):
    d.rounded_rectangle([cx-110*s,cy-70*s,cx+110*s,cy+70*s],12,fill=(235,235,225),outline=OUT,width=5)
    for k in range(5): d.line([(cx-85*s,cy-40*s+k*20*s),(cx+85*s,cy-40*s+k*20*s)],fill=(150,150,150),width=4)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_perro=tl.wt("perro",0)
t_lad=tl.wt("ladrones",1); t_rob=tl.wt("robaron",1); t_sem=tl.wt("semana",1); t_pick=tl.wt("Pickles",1); t_enc=tl.wt("encontró",1); t_arb=tl.wt("arbusto",1)
t_83=tl.wt("ochenta",2); t_otra=tl.wt("otra",2); t_nun=tl.wt("nunca",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.4)%3.2)<0.13
    if i==0:
        title_sabias(d,t,200); trophy(d,540,820,1.6,1,t)
        if t>t_perro-0.3: a=ease((t-t_perro+0.3)/0.6); dog(d,lerp(-300,470,a),1300+abs(math.sin(t*8))*-25*(a<1),1.0,t,blink)
    elif i==1:
        label(d,"Londres, 1966" if t<t_sem else "1 semana después...",540,300,84,fill="white")
        if t<t_sem:
            g=ease((t-t_rob)/0.8) if t>t_rob else 0
            d.rounded_rectangle([340,560,740,1150],20,fill=(220,240,255,120),outline=OUT,width=6)
            if t>t_lad-0.3: thief(d,lerp(1250,860,min(1,(t-t_lad+0.3)/0.6))+g*500,900,0.9,blink)
            trophy(d,540+g*820,880,1.0)
            if g>0.1: label(d,"¡ROBADA!",540,1300,110,fill=(255,80,80))
        else:
            bush(d,700,1180,1.2)
            sn=0.5+0.5*math.sin(t*9) if t<t_enc else 0
            dog(d,330,1250,0.9,t,blink,sniff=sn); label(d,"Pickles",330,1480,64,fill="white")
            if t>t_enc:
                a=min(1.1,back((t-t_enc)/0.5)); paper(d,740,1050,1.2*a)
                if t>t_arb: b=ease((t-t_arb)/0.5); trophy(d,740,1050-260*b,1.0*b,1,t)
    elif i==2:
        label(d,"Brasil, 1983",540,300,90,fill=GOLD)
        g=ease((t-t_otra)/0.4) if t>t_otra else 0
        d.rounded_rectangle([340,560,740,1150],20,fill=(220,240,255,120),outline=OUT,width=6)
        if g<1: trophy(d,540,880,1.0*(1-g))
        if g>0.5:
            a=min(1.15,back((t-t_otra-0.2)/0.4)); label(d,"?",540,860,int(320*a),fill="white")
        if t>t_nun: a=min(1.1,back((t-t_nun)/0.4)); label(d,"¡Nunca apareció!",540,1320,int(96*a),fill=(255,90,90))
    else:
        trophy(d,540,1130,1.2,1,t); cta(d,t,tl,3)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(t_perro,"bark",0.6),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_rob,"boing",0.45),(t_sem-0.2,"whoosh",0.4),(t_pick,"bark",0.5),(t_arb,"crowd",0.45),(t_arb+0.2,"twinkle",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_otra+0.2,"boing",0.5),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.wt("suscr",3),"ding",0.5),(tl.wt("like",3),"pop",0.6),(tl.wt("comenta",3),"pop",0.6),(tl.wt("comparte",3),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_copa.mp4"); print("ok",round(tl.TOTAL,1))
