import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
def lerp(a,b,k): return a+(b-a)*k
random.seed(52); tl=Timeline(4)
G=(0,140,80); R=(210,40,50); GOLD=(255,214,60)
def make_bg():
    im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=mix((255,190,120),(250,120,110),y/H))
    d.rectangle([0,1480,W,H],fill=(200,150,90))
    return im.convert("RGBA")
BG=make_bg()
def flag(d,cx,cy,w,t):
    h=w*0.57
    for k in range(40):
        x0=cx-w/2+k*w/40; x1=x0+w/40+1; off=10*math.sin(t*4+k*0.3)*(k/40)
        col=G if k<14 else ((250,250,250) if k<27 else R)
        d.rectangle([x0,cy-h/2+off,x1,cy+h/2+off],fill=col)
    off=10*math.sin(t*4+20*0.3)*0.5; d.ellipse([cx-w*0.09,cy-w*0.09+off,cx+w*0.09,cy+w*0.09+off],fill=(150,100,40),outline=(90,60,20),width=4)
    d.line([(cx-w/2,cy-h/2),(cx-w/2,cy+h/2+260)],fill=OUT,width=10)
def pyramid(d,cx,base,w,steps,col,out=OUT):
    hs=w*0.09
    for k in range(steps):
        ww=w*(1-k/steps*0.8); y=base-k*hs
        d.rectangle([cx-ww/2,y-hs,cx+ww/2,y],fill=mix(col,(255,255,255),k*0.03),outline=out,width=4)
    d.polygon([(cx-w*0.06,base),(cx-w*0.06,base-hs*steps),(cx+w*0.06,base-hs*steps),(cx+w*0.06,base)],fill=mix(col,(0,0,0),0.15))
def giza(d,cx,base,w):
    d.polygon([(cx-w/2,base),(cx,base-w*0.64),(cx+w/2,base)],fill=(235,200,120),outline=OUT); d.polygon([(cx,base-w*0.64),(cx+w/2,base),(cx+w*0.1,base)],fill=(205,165,90))
def hill(d,cx,base,w,cut=0):
    d.chord([cx-w/2,base-w*0.55,cx+w/2,base+w*0.55],180,360,fill=(110,170,80),outline=OUT,width=6)
    for k in range(9): x=cx-w*0.4+k*w*0.1; y=base-w*0.12-abs(k-4)*-0+ -w*0.25*math.sin(math.pi*(k+0.5)/9); d.ellipse([x-28,y-28,x+28,y+28],fill=(80,140,60))
    if cut>0:
        ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov); pyramid(od,cx,base,w*0.82,7,(210,170,110))
        m=Image.new("L",(W,H),0); ImageDraw.Draw(m).ellipse([cx-w*0.42*cut,base-w*0.5*cut,cx+w*0.42*cut,base+w*0.1],fill=255)
        return ov,m
    return None,None
def church(d,cx,base,s):
    d.rectangle([cx-70*s,base-110*s,cx+70*s,base],fill=(250,230,120),outline=OUT,width=5)
    for x in (cx-70*s,cx+70*s):
        d.rectangle([x-22*s,base-200*s,x+22*s,base],fill=(250,230,120),outline=OUT,width=5); d.ellipse([x-22*s,base-240*s,x+22*s,base-180*s],fill=(240,200,80),outline=OUT,width=4)
    d.ellipse([cx-45*s,base-170*s,cx+45*s,base-80*s],fill=(240,200,80),outline=OUT,width=5); d.line([(cx,base-170*s),(cx,base-215*s)],fill=OUT,width=5); d.line([(cx-14*s,base-200*s),(cx+14*s,base-200*s)],fill=OUT,width=5)
    d.rounded_rectangle([cx-20*s,base-60*s,cx+20*s,base],8,fill=(140,90,50))
def seed(d,x,y,s): d.ellipse([x-22*s,y-14*s,x+22*s,y+14*s],fill=(130,75,40),outline=(70,35,20),width=3); d.line([(x-12*s,y),(x+12*s,y)],fill=(170,110,70),width=3)
def turkey(d,cx,cy,s,t):
    for k in range(7): a=math.radians(200+k*23); c=[(200,80,40),(240,160,50),(160,60,40)][k%3]; d.ellipse([cx+math.cos(a)*120*s-55*s,cy+math.sin(a)*120*s-90*s-55*s,cx+math.cos(a)*120*s+55*s,cy+math.sin(a)*120*s-90*s+55*s],fill=c,outline=OUT,width=4)
    d.ellipse([cx-90*s,cy-110*s,cx+90*s,cy+90*s],fill=(140,80,50),outline=OUT,width=6); d.ellipse([cx-45*s,cy-190*s,cx+45*s,cy-100*s],fill=(150,90,60),outline=OUT,width=5)
    d.polygon([(cx-10*s,cy-145*s),(cx+10*s,cy-145*s),(cx,cy-120*s)],fill=GOLD); d.ellipse([cx-8*s,cy-130*s,cx+12*s,cy-95*s],fill=R)
    for k in (-1,1): d.ellipse([cx+k*18*s-7*s,cy-170*s,cx+k*18*s+7*s,cy-156*s],fill=OUT)
os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
t_egi=tl.wt("Egipto",0); t_mex=tl.wt("México?",0)
t_chol=tl.wt("Cholula",1); t_doble=tl.wt("doble",1); t_esc=tl.wt("escondida",1); t_igl=tl.wt("iglesia",1)
t_cac=tl.wt("cacao",2); t_din=tl.wt("dinero",2); t_cien=tl.wt("cien",2); t_pavo=tl.wt("pavo",2)
for n in range(N):
    t=n/FPS; i,lt=tl.at(t)
    im=BG.copy(); d=ImageDraw.Draw(im,"RGBA"); bob=8*math.sin(t*3)
    if i==0:
        title_sabias(d,t,200); 
        if t>t_egi-0.2:
            giza(d,290,1450,330); label(d,"Egipto",290,1500,56)
            if t>t_egi+0.5: a=ease((t-t_egi-0.5)/0.3); d.line([(150,1200),(150+280*a,1200+260*a)],fill=R,width=26); d.line([(430,1200),(430-280*a,1200+260*a)],fill=R,width=26)
        if t>t_mex-0.2:
            a=min(1.1,back((t-t_mex+0.2)/0.4)); pyramid(d,780,1450,500*a,7,(210,170,110)); flag(d,780,560,300*a,t) if a>0.3 else None
            label(d,"México",780,1500,int(64*a),fill=GOLD)
    elif i==1:
        label(d,"Cholula, Puebla",540,300,84,fill="white")
        if t<t_esc-0.3:
            k=ease((t-t_doble)/1.0) if t>t_doble else 0
            for j,(nm,v,col) in enumerate([("Cholula",4.45,(210,170,110)),("Guiza",2.5,(235,200,120))]):
                x=360+j*360; h=170*v*(k if t>t_doble else 0.0)
                if t<t_doble: 
                    pyramid(d,540,1400,760,7,(210,170,110)); break
                d.rounded_rectangle([x-110,1400-h,x+110,1400],24,fill=col,outline=OUT,width=6); label(d,nm,x,1460,56)
                if k>0.3: label(d,f"{v:.2f}".rstrip("0").rstrip(".").replace(".",",")+" mill. m³",x,1400-h-60,48,fill="white")
        else:
            k=ease((t-t_esc)/1.0)
            ov,m=hill(d,540,1450,900,cut=k)
            if ov: im.paste(ov,(0,0),Image.composite(ov,Image.new("RGBA",(W,H),(0,0,0,0)),m).split()[3]); d=ImageDraw.Draw(im,"RGBA")
            if t>t_igl: a=min(1.1,back((t-t_igl)/0.4)); church(d,540,1450-900*0.47+10,1.0*a)
            if k>0.6: label(d,"¡Pirámide escondida!",540,560,70,fill=GOLD)
    elif i==2:
        label(d,"Cacao = dinero",540,320,90,fill=GOLD)
        cnt=int(100*ease((t-t_din)/(t_pavo-t_din+0.01))) if t>t_din else 0
        if True:
            for j in range(max(6,cnt) if t>t_din else 6):
                rr=random.Random(j); x=300+rr.random()*480; y=1300-(j//10)*28-rr.random()*30
                seed(d,x,y,1.0)
        label(d,f"{cnt} semillas",540,1440,70)
        if t>t_pavo-0.1:
            a=min(1.1,back((t-t_pavo+0.1)/0.45)); turkey(d,540,900+bob,1.3*a,t); label(d,"= 1 pavo",820,700,int(70*a),fill="white")
    else:
        flag(d,540,1050,520,t); cta(d,t,tl,3)
    subs(d,t,tl)
    finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
fx=[(0.15,"pop",0.5),(t_egi+0.5,"boing",0.4),(t_mex,"fanfare",0.5),(tl.SC[1][0]-0.3,"whoosh",0.4),(t_doble,"ding",0.5),(t_esc,"whoosh",0.4),(t_igl,"twinkle",0.5),(tl.SC[2][0]-0.3,"whoosh",0.4),(t_din,"coins",0.5),(t_pavo,"pop",0.6),(tl.SC[3][0]-0.3,"whoosh",0.4),(tl.wt("suscr",3),"ding",0.5),(tl.wt("like",3),"pop",0.6),(tl.wt("comenta",3),"pop",0.6),(tl.wt("comparte",3),"ding",0.5)]
build_audio_video(tl,fx,"sabias_que_mexico.mp4"); print("ok",round(tl.TOTAL,1))
