import sys; sys.path.insert(0,"/home/user/canal-sabias")
src=open("/home/user/canal-sabias/prohibicion/render.py").read(); exec(src[:src.index("os.makedirs")].replace("tl=Timeline(4)","tl=Timeline(4,tail=0.4)"))
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_utah=tl.wt("Utah",0); t_33=tl.wt("treinta",1); t_trece=tl.wt("trece",1); t_proh=tl.wt("prohibido",1)
t_36=tl.wt("treinta",2); t_U2=tl.wt("Utah",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i in (0,3):
        a=min(1.1,back(lt/0.3)); utah(d,540,950,1.6*a,GOLD); label(d,"UTAH",540,970,int(110*a),fill="white")
        label(d,"terminó la LEY SECA",540,330,int(86*a),fill="white"); label(d,"en todo EE. UU.",540,440,64,fill=GOLD)
        if i==3: stampbox(d,540,1340,"¡SÍ, UTAH!",lt/0.35,(40,150,80))
    elif i==1:
        label(d,"5 de diciembre de 1933",540,300,70,fill="white")
        for k in range(3): barrel(d,300+k*240,900,1.0)
        if t>t_proh: stampbox(d,540,900,"PROHIBIDO",(t-t_proh)/0.35)
        if t>t_trece:
            k=ease((t-t_trece)/1.0); d.rounded_rectangle([190,1150,890,1330],40,fill="white",outline=OUT,width=8); d.text((540,1240),f"{int(13*k)} años",font=F(96),fill=OUT,anchor="mm")
    elif i==2:
        label(d,"Faltaban 36 estados",540,300,80,fill="white")
        cnt=int(36*ease(lt/max(0.5,t_36-tl.SC[2][0]+0.8)))
        for j in range(36):
            x=150+(j%9)*98; y=470+(j//9)*98; col=(46,170,90) if j<cnt else (230,225,215)
            if j==35 and t>t_U2: col=GOLD
            d.rounded_rectangle([x-40,y-40,x+40,y+40],14,fill=col,outline=OUT,width=4)
        if t>t_U2: a=min(1.1,back((t-t_U2)/0.4)); utah(d,540,1150,1.0*a,GOLD); label(d,"#36: UTAH",540,1170,int(80*a),fill="white")
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"gavel",0.6),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_proh,"gavel",0.5),(t_trece,"ding",0.4),(tl.SC[2][0]-0.2,"whoosh",0.4),(t_U2,"fanfare",0.5),(tl.SC[3][0]-0.2,"whoosh",0.4)]
build_audio_video(tl,fx,"sabias_que_prohibicion_v2.mp4"); print("ok",round(tl.TOTAL,1))
