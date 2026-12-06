import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(7); tl=Timeline(4,tail=0.3)
PINK=(255,170,195); PINK2=(240,120,160); GOLD=(255,214,60)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((90,190,200),(30,90,120),y/H))
    for k in range(14): x=random.randint(0,W); d.line([(x,H),(x+random.randint(-60,60),H-random.randint(150,420))],fill=(40,140,90),width=random.randint(10,22))
    return im.convert("RGBA")
BG=make_bg()
def ajolote(d,cx,cy,s,t,blink=False,legs=4,newleg=1.0):
    w=math.sin(t*3)*12*s
    d.ellipse([cx-60*s,cy-20*s+w*0.3,cx+380*s,cy+90*s],fill=PINK,outline=OUT,width=7)  # cola/cuerpo
    d.polygon([(cx+300*s,cy+10*s),(cx+470*s,cy-20*s+w),(cx+470*s,cy+60*s+w),(cx+300*s,cy+80*s)],fill=PINK,outline=OUT)
    legpos=[(cx+40*s,1),(cx+90*s,1),(cx+260*s,1),(cx+310*s,1)]
    for k,(lx,_) in enumerate(legpos):
        sc=1.0 if k<legs else newleg
        if k>=legs and newleg<=0.02: continue
        d.rounded_rectangle([lx-16*s*sc,cy+70*s,lx+16*s*sc,cy+70*s+70*s*sc],int(14*s*sc)+1,fill=PINK2 if k>=legs else PINK,outline=OUT,width=5)
    d.ellipse([cx-230*s,cy-120*s,cx+40*s,cy+110*s],fill=PINK,outline=OUT,width=7)
    for side in (-1,1):
        for j in range(3):
            a=math.radians(-150+j*30) if side<0 else math.radians(-30-j*30)
            bx=cx-95*s+math.cos(a)*120*s; by=cy-10*s+math.sin(a)*120*s
            ex=bx+math.cos(a)*90*s; ey=by+math.sin(a)*90*s+math.sin(t*4+j)*6*s
            d.line([(bx,by),(ex,ey)],fill=PINK2,width=int(22*s))
            for q in range(4): px=lerp(bx,ex,q/4); py=lerp(by,ey,q/4); d.ellipse([px-10*s,py-10*s,px+10*s,py+10*s],fill=(255,110,150))
    for k in (-1,1):
        ex,ey=cx-95*s+k*60*s,cy-10*s
        if blink: d.line([(ex-14*s,ey),(ex+14*s,ey)],fill=OUT,width=6)
        else: d.ellipse([ex-15*s,ey-15*s,ex+15*s,ey+15*s],fill=OUT); d.ellipse([ex-6*s,ey-9*s,ex+2*s,ey-1*s],fill="white")
    d.arc([cx-150*s,cy+10*s,cx-40*s,cy+70*s],20,160,fill=OUT,width=6)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_pierde=tl.wt("pierde",0); t_crece=tl.wt("crece",0)
t_xoch=tl.wt("Xochimilco",1); t_cola=tl.wt("cola,",2); t_cor=tl.wt("corazón",2); t_cer=tl.wt("cerebro.",2); t_bebe=tl.wt("bebé",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); blink=((t+0.3)%3.1)<0.13
    label(d,"Animal del día #1",540,170,44,fill=(200,240,255))
    if i in (0,3):
        a=1.0+0.05*math.sin(t*8); label(d,"¡LE CRECE",540,330,int(130*a),fill=GOLD); label(d,"OTRA PATA!",540,470,int(130*a),fill=GOLD)
        g=ease((t-t_crece)/0.9) if (i==0 and t>t_crece) else (1 if i==3 else 0)
        ajolote(d,400,950,1.35,t,blink,legs=3,newleg=g if i==0 else ease(lt/0.8))
        if g>0.3 or i==3:
            for j in range(4): a2=j*1.6+t*2; sparkle(d,400+310*1.35*0.0+ 310*1.35/1.0*0+ (310*1.35) ,1080+40*math.sin(a2),16) if False else sparkle(d,400+310*1.35+50*math.cos(a2),950+170*1.35+40*math.sin(a2),18)
    elif i==1:
        label(d,"El AJOLOTE",540,330,110,fill="white")
        if t>t_xoch-0.2: a=min(1.1,back((t-t_xoch+0.2)/0.4)); label(d,"Xochimilco, México",540,470,int(70*a),fill=GOLD)
        ajolote(d,420,1000,1.2,t,blink)
    elif i==2:
        ajolote(d,420,1100,1.0,t,blink)
        items=[(t_cola,"Patas y cola"),(t_cor,"Partes del corazón"),(t_cer,"Partes del cerebro")]
        for k,(tt,txt) in enumerate(items):
            if t>tt-0.3:
                a=min(1.1,back((t-tt+0.3)/0.35)); y=330+k*130
                d.rounded_rectangle([140,y-52,940,y+52],30,fill=(255,255,255),outline=OUT,width=6); d.text((540,y),txt,font=F(int(58*a)),fill=(220,60,110),anchor="mm")
        if t>t_bebe-0.2: a=min(1.1,back((t-t_bebe+0.2)/0.4)); label(d,"¡Cara de bebé siempre!",540,1420,int(72*a),fill=GOLD)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.02,"pop",0.6),(t_crece,"twinkle",0.6),(tl.SC[1][0]-0.2,"whoosh",0.4),(t_xoch,"water",0.5),(tl.SC[2][0]-0.2,"whoosh",0.4),(t_cola,"ding",0.4),(t_cor,"ding",0.45),(t_cer,"ding",0.5),(t_bebe,"boing",0.4),(tl.SC[3][0]-0.2,"whoosh",0.4)]
build_audio_video(tl,fx,"sabias_que_ajolote.mp4"); print("ok",round(tl.TOTAL,1))
