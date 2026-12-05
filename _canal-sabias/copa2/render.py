import sys; sys.path.insert(0,"/home/user/canal-sabias")
src=open("/home/user/canal-sabias/copa/render.py").read(); exec(src[:src.index("os.makedirs")].replace("tl=Timeline(4)","tl=Timeline(4,tail=0.4)"))
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_lon=tl.wt("Londres",1); t_sem=tl.wt("semana",1); t_pick=tl.wt("Pickles",1); t_enc=tl.wt("encontró",1); t_arb=tl.wt("arbusto",1)
t_otra=tl.wt("otra",2); t_nun=tl.wt("nunca",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.4)%3.2)<0.13
    if i==0:
        a=min(1.1,back(lt/0.3)); label(d,"¡UN PERRO",540,300,int(120*a),fill=(255,214,60)); label(d,"encontró la copa robada!",540,430,int(70*a),fill="white")
        trophy(d,700,880,1.3,1,t); dog(d,330,1300+abs(math.sin(t*8))*-20,1.0,t,blink)
    elif i==1:
        label(d,"Londres, 1966",540,300,90,fill="white")
        if t<t_sem:
            d.rounded_rectangle([340,560,740,1150],20,fill=(220,240,255,120),outline=OUT,width=6); label(d,"¡ROBADA!",540,860,110,fill=(255,80,80))
        else:
            bush(d,700,1180,1.2); sn=0.5+0.5*math.sin(t*9) if t<t_enc else 0
            dog(d,330,1250,0.9,t,blink,sniff=sn); label(d,"Pickles",330,1480,64,fill="white")
            if t>t_enc:
                a=min(1.1,back((t-t_enc)/0.4)); paper(d,740,1050,1.2*a)
                if t>t_arb: b=ease((t-t_arb)/0.4); trophy(d,740,1050-260*b,1.0*b,1,t)
    elif i==2:
        label(d,"Brasil, 1983",540,300,90,fill=(255,214,60))
        g=ease((t-t_otra)/0.4) if t>t_otra else 0
        d.rounded_rectangle([340,560,740,1150],20,fill=(220,240,255,120),outline=OUT,width=6)
        if g<1: trophy(d,540,880,1.0*(1-g))
        if g>0.5: a=min(1.15,back((t-t_otra-0.2)/0.4)); label(d,"?",540,860,int(320*a),fill="white")
        if t>t_nun: a=min(1.1,back((t-t_nun)/0.4)); label(d,"¡Nunca apareció!",540,1320,int(96*a),fill=(255,90,90))
    else:
        d.rounded_rectangle([340,560,740,1150],20,fill=(220,240,255,120),outline=OUT,width=6); label(d,"?",540,860,300,fill="white")
        dog(d,330,1350,0.9,t,True); label(d,"Sin perro...",540,300,96,fill="white")
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"bark",0.6),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_pick,"bark",0.5),(t_arb,"crowd",0.45),(t_arb+0.2,"twinkle",0.5),(tl.SC[2][0]-0.2,"whoosh",0.4),(t_otra+0.2,"boing",0.5),(tl.SC[3][0]-0.2,"whoosh",0.4)]
build_audio_video(tl,fx,"sabias_que_copa_v2.mp4"); print("ok",round(tl.TOTAL,1))
