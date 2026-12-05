import sys; sys.path.insert(0,"/home/user/canal-sabias")
src=open("/home/user/canal-sabias/salvador/render.py").read(); exec(src[:src.index("os.makedirs")].replace("tl=Timeline(4)","tl=Timeline(4,tail=0.4)"))
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_salv=tl.wt("Salvador",0); t_maya=tl.wt("maya",1); t_ent=tl.wt("enterró",1); t_ollas=tl.wt("ollas",1); t_dia=tl.wt("día",2); t_pup=tl.wt("pupusas",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA")
    if i in (0,3):
        for j in range(6): volcano(d,130+j*165,1480,0.6,0.6,t)
        label(d,"+20 VOLCANES",540,330,int(120*min(1.1,back(lt/0.3))),fill=GOLD)
        label(d,"en el país más pequeño",540,470,62,fill="white"); label(d,"de Centroamérica",540,545,62,fill="white")
        if i==3 or t>t_salv-0.2:
            a=1 if i==3 else min(1.1,back((t-t_salv+0.2)/0.4)); flag(d,560,900,420*a,t); label(d,"El Salvador",540,1150,int(90*a),fill="white")
    elif i==1:
        thanks(d,lt,"@MariaGarcia-jw5jq",2.6)
        label(d,"Joya de Cerén · 1,400 años",540,480 if lt<3.0 else 300,62,fill="white")
        sm=ease((t-t_ent)/0.8) if t>t_ent else 0.3
        volcano(d,820,1480,1.4,sm*2,t)
        for x in (180,380): hut(d,x,1480,1.0)
        if t>t_ent: a=ease((t-t_ent)/0.9); d.rectangle([0,1480-200*a,600,1480],fill=(150,145,140,230))
        if t>t_ollas: a=min(1.1,back((t-t_ollas)/0.4)); pot(d,300,1000,1.2*a,1); label(d,"¡Con frijoles!",300,780,int(66*a),fill=GOLD)
    elif i==2:
        label(d,"Día Nacional de la",540,330,76,fill="white"); label(d,"PUPUSA",540,450,130,fill=GOLD)
        d.ellipse([140,760,940,1100],fill=(60,60,70),outline=OUT,width=8)
        for k in range(3):
            a=back((lt-0.2-k*0.2)/0.35)
            if a>0.02: pupusa(d,330+k*210,930+6*math.sin(t*4+k),min(a,1.1))
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"rumble",0.6),(t_salv,"twinkle",0.5),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_ent,"rumble",0.5),(t_ollas,"ding",0.5),(tl.SC[2][0]-0.2,"whoosh",0.4),(t_pup,"fanfare",0.4),(tl.SC[3][0]-0.2,"whoosh",0.4)]
build_audio_video(tl,fx,"sabias_que_salvador_v2.mp4"); print("ok",round(tl.TOTAL,1))
