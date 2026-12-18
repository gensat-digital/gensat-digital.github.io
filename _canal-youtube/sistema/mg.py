# Motion graphics para Plata Clara: escenas que ENSEÑAN con objetos animados (estilo adulto, limpio).
import math
from PIL import Image, ImageDraw, ImageFont
FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; FBL="/usr/share/fonts/opentype/inter/Inter-Black.otf"; FM="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
_F={}
def F(p,s):
    k=(p,int(s))
    if k not in _F: _F[k]=ImageFont.truetype(p,max(8,int(s)))
    return _F[k]
W,H=1080,1920
INK=(14,17,22); CARD=(30,35,44); CARD2=(44,51,64); WH=(245,245,240); GR=(150,158,170); RED=(231,76,60); YEL=(241,196,15)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def back(x): x=max(0,min(1,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,k): return a+(b-a)*k
def ctext(d,x,y,txt,f,col): d.text((x,y),txt,font=f,fill=col,anchor="mm")
def phone(d,cx,cy,w,h,acc):
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],int(w*0.12),fill=(10,12,16),outline=(70,78,92),width=6)
    d.rounded_rectangle([cx-w/2+16,cy-h/2+16,cx+w/2-16,cy+h/2-16],int(w*0.09),fill=CARD)
    d.rounded_rectangle([cx-50,cy-h/2+28,cx+50,cy-h/2+42],7,fill=(10,12,16))
def tag(d,cx,cy,s,txt,col=WH,txtcol=INK,ang=0):
    w,h=300*s,170*s
    pts=[(cx-w/2,cy-h/2),(cx+w/2-50*s,cy-h/2),(cx+w/2,cy),(cx+w/2-50*s,cy+h/2),(cx-w/2,cy+h/2)]
    d.polygon(pts,fill=col,outline=(70,78,92)); d.ellipse([cx+w/2-75*s,cy-12*s,cx+w/2-51*s,cy+12*s],fill=INK)
    ctext(d,cx-25*s,cy,txt,F(FBL,72*s),txtcol)
def strike(d,x0,y,x1,k,col=RED,w=10):
    if k>0: d.line([(x0,y),(lerp(x0,x1,k),y)],fill=col,width=w)
def stamp(d,cx,cy,txt,k,col=RED,size=60):
    if k<=0: return
    s=lerp(1.6,1.0,ease(k)); f=F(FBL,size*s); tw=d.textlength(txt,font=f)
    d.rounded_rectangle([cx-tw/2-24,cy-size*s*0.7,cx+tw/2+24,cy+size*s*0.7],14,outline=col,width=8)
    ctext(d,cx,cy,txt,f,col)
def cart(d,cx,cy,s,acc):
    d.line([(cx-200*s,cy-130*s),(cx-150*s,cy-130*s),(cx-100*s,cy+60*s),(cx+150*s,cy+60*s),(cx+190*s,cy-80*s),(cx-130*s,cy-80*s)],fill=WH,width=int(14*s),joint="curve")
    for x in (cx-70*s,cx+120*s): d.ellipse([x-22*s,cy+90*s,x+22*s,cy+134*s],outline=WH,width=int(10*s))
def box(d,x,y,s,col):
    d.rounded_rectangle([x-45*s,y-40*s,x+45*s,y+40*s],8,fill=col,outline=INK,width=4); d.line([(x,y-40*s),(x,y+40*s)],fill=INK,width=4)
def bar(d,x0,y0,x1,h,k,col,bg=CARD2):
    d.rounded_rectangle([x0,y0,x1,y0+h],h//2,fill=bg)
    if k>0.01: d.rounded_rectangle([x0,y0,x0+max(h,(x1-x0)*min(1,k)),y0+h],h//2,fill=col)
def hand(d,x,y,press=0):
    y+=press*12
    d.rounded_rectangle([x-18,y-70,x+18,y+20],18,fill=(232,196,160),outline=INK,width=4)
    d.rounded_rectangle([x-40,y,x+50,y+90],30,fill=(232,196,160),outline=INK,width=4)
    if press>0.5: d.ellipse([x-50,y-120,x+50,y-20],outline=WH,width=4)
# ---------- escenas de "3 trampas de Black Friday" ----------
def bf_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,980
    sw=math.sin(t*2.4)*4
    d.line([(cx-120,cy-260),(cx,cy-330),(cx+120,cy-260)],fill=GR,width=6)
    d.rounded_rectangle([cx-280,cy-260+sw,cx+280,cy+180+sw],30,fill=(20,20,24),outline=(70,78,92),width=6)
    ctext(d,cx,cy-120+sw,"BLACK",F(FBL,110),WH); ctext(d,cx,cy+10+sw,"FRIDAY",F(FBL,110),acc)
    ctext(d,cx,cy+120+sw,"HASTA -70%",F(FB,52),YEL)
    for k,(x,y) in enumerate([(220,700),(860,760),(830,1260)]):
        a=back((lt-1.0-k*0.35)/0.4)
        if a>0.02:
            r=70*min(a,1.15); d.regular_polygon((x,y,r),3,rotation=0,fill=RED,outline=INK); ctext(d,x,y+12,"!",F(FBL,r*0.9),WH)
def bf_tachado(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    k1=ease((lt-0.2)/0.6); k2=ease((lt-1.6)/0.8); k3=ease((lt-3.2)/0.5)
    ctext(d,300,620,"Octubre",F(FB,48),GR); ctext(d,780,620,"Black Friday",F(FB,48),GR)
    tag(d,300,820,0.95*max(0.01,k1),"$79")
    if k2>0:
        price=int(lerp(79,129,k2)); tag(d,780,820,0.95,f"${price}")
        if k3>0:
            strike(d,660,820,880,k3,RED,12)
            a=back((lt-3.4)/0.4)
            if a>0.02: tag(d,780,1060,0.8*min(a,1.1),"$99",col=acc)
    if lt>4.6:
        a=ease((lt-4.6)/0.5); d.rounded_rectangle([140,1230,940,1380],30,fill=(60,20,20,int(230*a)),outline=RED,width=6)
        ctext(d,540,1305,"Pagas $20 MÁS que en octubre",F(FB,48),(255,220,220))
def bf_reloj(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000
    phone(d,cx,cy,520,860,acc)
    d.rounded_rectangle([cx-200,cy-330,cx+200,cy-90],24,fill=CARD2); box(d,cx,cy-210,1.6,(200,150,90))
    ctext(d,cx,cy-40,"Audífonos Pro",F(FB,46),WH); ctext(d,cx,cy+20,"$89",F(FBL,64),acc)
    secs=max(0,599-int(lt*7)); blink=(int(t*4)%2==0)
    d.rounded_rectangle([cx-200,cy+80,cx+200,cy+180],20,fill=(RED if blink else (150,40,30)))
    ctext(d,cx,cy+130,f"⏱ {secs//60:02d}:{secs%60:02d}".replace("⏱ ",""),F(FBL,64),WH)
    ctext(d,cx,cy+225,"¡Solo quedan 3!",F(FB,40),(255,200,200))
    press=1 if (lt%1.2)<0.25 and lt>1.5 else 0
    d.rounded_rectangle([cx-200,cy+270,cx+200,cy+360],45,fill=acc); ctext(d,cx,cy+315,"COMPRAR YA",F(FBL,44),INK)
    if lt>1.2: hand(d,cx+120,cy+340,press)
def bf_envio(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx=540
    cart(d,cx,1080,1.5,acc)
    items=[(20,0.3,(80,140,220)),(25,1.0,(200,90,120)),(18,1.7,(230,170,60))]
    total=82; 
    for k,(p,t0,col) in enumerate(items):
        a=ease((lt-t0)/0.6)
        if a>0: box(d,cx-120+k*120,lerp(560,1000,a),1.0,col)
        if lt>t0+0.6: total+=p
    goal=100; bar(d,140,640,940,46,total/goal,acc if total>=goal else YEL)
    ctext(d,540,590,"Envío gratis desde $100",F(FB,46),WH)
    ctext(d,540,740,f"Tu carrito: ${total}",F(FBL,64),WH if total<goal else acc)
    if lt>2.8:
        a=ease((lt-2.8)/0.5); d.rounded_rectangle([140,1330,940,1470],30,fill=(60,20,20,int(230*a)),outline=RED,width=6)
        ctext(d,540,1400,"Gastaste $63 para ahorrar $8",F(FB,48),(255,220,220))
def bf_compara(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,(x,store,price) in enumerate([(300,"Tienda A","$99"),(780,"Tienda B","$84")]):
        a=ease((lt-0.2-k*0.4)/0.5)
        if a<=0: continue
        y=lerp(1200,1000,a); phone(d,x,y,380,640,acc)
        ctext(d,x,y-200,store,F(FB,44),GR); box(d,x,y-60,1.2,(200,150,90)); ctext(d,x,y+90,price,F(FBL,80),WH)
    if lt>1.6:
        a=back((lt-1.6)/0.4); r=70*min(a,1.15)
        d.ellipse([780-r,720-r,780+r,720+r],fill=acc,outline=INK,width=6); d.line([(780-r*0.45,720),(780-r*0.1,720+r*0.35),(780+r*0.5,720-r*0.35)],fill=INK,width=int(r*0.2),joint="curve")
    if lt>2.4:
        a=ease((lt-2.4)/0.5); cx,cy=540,1440; R=70
        d.ellipse([cx-R,cy-R,cx+R,cy+R],outline=WH,width=8); ang=-math.pi/2+(lt*2)%6.28
        d.line([(cx,cy),(cx+R*0.7*math.cos(ang),cy+R*0.7*math.sin(ang))],fill=WH,width=8); ctext(d,cx+250,cy,"espera 10 min",F(FB,44),WH)
def bf_cta(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,n in enumerate(["1","2","3"]):
        a=back((lt-0.3-k*0.25)/0.4)
        if a<=0.02: continue
        x=260+k*280; y=1000+10*math.sin(t*3+k); s=min(a,1.1)
        d.rounded_rectangle([x-110*s,y-90*s,x+110*s,y+90*s],40,fill=CARD2,outline=acc,width=6)
        d.polygon([(x-30*s,y+88*s),(x+20*s,y+88*s),(x-50*s,y+140*s)],fill=CARD2)
        ctext(d,x,y,n,F(FBL,100*s),acc)
SCENES={"bf_hook":bf_hook,"bf_tachado":bf_tachado,"bf_reloj":bf_reloj,"bf_envio":bf_envio,"bf_compara":bf_compara,"bf_cta":bf_cta}

# ---------- piezas reutilizables extra ----------
def coin(d,x,y,r,txt="$",col=YEL):
    d.ellipse([x-r,y-r,x+r,y+r],fill=col,outline=INK,width=5); ctext(d,x,y,txt,F(FBL,r*0.9),INK)
def calendar(d,cx,cy,s,marks=(),acc=(46,204,113),title="Diciembre"):
    w,h=420*s,380*s
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy+h/2],20,fill=WH,outline=INK,width=6)
    d.rounded_rectangle([cx-w/2,cy-h/2,cx+w/2,cy-h/2+80*s],20,fill=acc); ctext(d,cx,cy-h/2+40*s,title,F(FB,40*s),INK)
    for r in range(4):
        for c in range(6):
            x=cx-w/2+40*s+c*68*s; y=cy-h/2+120*s+r*62*s; k=r*6+c
            col=(225,228,232); 
            if k in marks: col=marks[k] if isinstance(marks,dict) else RED
            d.rounded_rectangle([x-24*s,y-22*s,x+24*s,y+22*s],6,fill=col)
def browser(d,x0,y0,x1,y1,url,urlcol=INK):
    d.rounded_rectangle([x0,y0,x1,y1],24,fill=WH,outline=(70,78,92),width=6)
    d.rounded_rectangle([x0,y0,x1,y0+90],24,fill=(225,228,232)); d.rectangle([x0,y0+60,x1,y0+90],fill=(225,228,232))
    for k,c in enumerate([(231,76,60),(241,196,15),(46,204,113)]): d.ellipse([x0+30+k*36,y0+30,x0+54+k*36,y0+54],fill=c)
    d.rounded_rectangle([x0+150,y0+22,x1-30,y0+68],22,fill=WH); d.text((x0+175,y0+45),url,font=F(FB,36),fill=urlcol,anchor="lm")
def flag(d,x,y,s=1):
    d.line([(x,y-60*s),(x,y+60*s)],fill=WH,width=int(8*s)); d.polygon([(x,y-60*s),(x+80*s,y-38*s),(x,y-16*s)],fill=RED,outline=INK)
def bubble(d,x,y,s,txt,acc):
    d.rounded_rectangle([x-130*s,y-90*s,x+130*s,y+90*s],40,fill=CARD2,outline=acc,width=6)
    d.polygon([(x-30*s,y+88*s),(x+20*s,y+88*s),(x-50*s,y+140*s)],fill=CARD2); ctext(d,x,y,txt,F(FBL,80*s),acc)
def cta_bubbles(items):
    def f(im,lt,t,acc):
        d=ImageDraw.Draw(im,"RGBA"); n=len(items)
        for k,txt in enumerate(items):
            a=back((lt-0.3-k*0.25)/0.4)
            if a>0.02: bubble(d,540+(k-(n-1)/2)*330,1000+10*math.sin(t*3+k),min(a,1.1),txt,acc)
    return f
# ---------- Compra ahora, paga después ----------
def bnpl_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1020; phone(d,cx,cy,520,860,acc)
    d.rounded_rectangle([cx-200,cy-330,cx+200,cy-110],24,fill=CARD2); box(d,cx,cy-220,1.5,(120,140,200))
    ctext(d,cx,cy-60,"Total: $100",F(FBL,56),WH)
    g=0.5+0.5*math.sin(t*5)
    d.rounded_rectangle([cx-210,cy+40,cx+210,cy+150],55,fill=(int(46+60*g),204,113),outline=INK,width=4); ctext(d,cx,cy+95,"Paga en 4 de $25",F(FBL,42),INK)
    d.rounded_rectangle([cx-210,cy+190,cx+210,cy+290],50,outline=GR,width=4); ctext(d,cx,cy+240,"Pagar $100",F(FB,40),GR)
    if lt>1.0: hand(d,cx+130,cy+130,1 if (lt%1.3)<0.25 else 0)
def bnpl_split(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    k=ease((lt-0.2)/0.8)
    for i in range(4):
        x=lerp(540,180+i*240,k); coin(d,x,650,lerp(110,80,k),"$25" if k>0.5 else "$100")
    bal=400; n=0
    for i in range(4):
        tt=1.2+i*0.7
        if lt>tt: n+=1
        calendar_marks={}
    marks={j*6+1:(RED if j<n else (225,228,232)) for j in range(4)}
    calendar(d,320,1100,0.85,marks,acc,"Pagos")
    bal=400-25*n; ctext(d,800,960,"Tu cuenta",F(FB,44),GR); ctext(d,800,1040,f"${bal}",F(FBL,90),WH)
    if n and (lt-1.2)%0.7<0.35: ctext(d,800,1140,"-$25 automático",F(FB,40),RED)
def bnpl_fee(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    ctext(d,540,640,"Tu cuenta",F(FB,48),GR); ctext(d,540,740,"$12",F(FBL,120),WH)
    a=ease((lt-0.4)/0.6); coin(d,lerp(1000,860,a),740,70,"$25")
    if lt>1.2:
        shake=int(10*math.sin(t*40)) if lt<1.8 else 0
        stamp(d,540+shake,900,"RECHAZADO",(lt-1.2)/0.3,RED,64)
    for k,txt in enumerate(["+ Cargo por atraso","+ Cargo del banco"]):
        b=back((lt-2.2-k*0.6)/0.4)
        if b>0.02:
            y=1110+k*150; w=360*min(b,1.1)
            d.rounded_rectangle([540-w,y-55,540+w,y+55],28,fill=(60,20,20),outline=RED,width=5); ctext(d,540,y,txt,F(FB,50*min(b,1.1)),(255,210,210))
def bnpl_varios(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); total=0
    plans=[("Zapatos","$25"),("Celular","$60"),("Ropa","$30"),("TV","$75")]
    for k,(name,p) in enumerate(plans):
        a=ease((lt-0.3-k*0.6)/0.5)
        if a<=0: continue
        y=lerp(1500,620+k*150,a); total+=int(p[1:])
        d.rounded_rectangle([140,y-60,940,y+60],24,fill=CARD2,outline=(70,78,92),width=4)
        d.text((180,y),name,font=F(FB,48),fill=WH,anchor="lm"); d.text((900,y),p+"/2 sem",font=F(FBL,48),fill=RED,anchor="rm")
    if lt>2.8:
        a=ease((lt-2.8)/0.5); ctext(d,540,1330,f"Debes: ${total*4}",F(FBL,int(90*max(a,0.1))),RED)
def bnpl_ok(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    coin(d,320,800,130,"$",acc); a=back((lt-0.6)/0.4)
    if a>0.02: stamp(d,320,1000,"YA LO TIENES",min(1,(lt-0.6)/0.3),acc,44)
    calendar(d,760,880,0.75,{1:acc,7:acc,13:acc,19:acc},acc,"Anota fechas")
# ---------- Tarjeta de la tienda ----------
def tc_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); x0,y0,x1,y1=150,620,930,1300
    d.rounded_rectangle([x0,y0,x1,y1],30,fill=(20,24,30),outline=(70,78,92),width=8)
    ctext(d,540,720,"Caja",F(FB,40),GR); ctext(d,540,850,"¿Abrir la tarjeta",F(FBL,60),WH); ctext(d,540,930,"y ahorrar 15%?",F(FBL,60),acc)
    for k,(txt,col) in enumerate([("SÍ",acc),("NO",GR)]):
        x=380+k*320; d.rounded_rectangle([x-120,1080,x+120,1180],50,fill=col if k==0 else None,outline=col,width=5); ctext(d,x,1130,txt,F(FBL,52),INK if k==0 else GR)
    a=ease((lt-1.0)/0.6)
    if a>0:
        x=lerp(1200,820,a); d.rounded_rectangle([x-150,1320,x+150,1500],22,fill=acc,outline=INK,width=6); d.rounded_rectangle([x-110,1370,x-50,1415],8,fill=YEL)
def tc_ahorro(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    d.rectangle([300,620,780,1200],fill=WH); 
    for k in range(10): d.polygon([(300+k*48,1200),(324+k*48,1230),(348+k*48,1200)],fill=WH)
    d.text((340,690),"Compra",font=F(FB,44),fill=INK); d.text((740,690),"$200",font=F(FBL,48),fill=INK,anchor="ra")
    a=ease((lt-0.6)/0.5)
    if a>0: d.text((340,790),"Desc. 15%",font=F(FB,44),fill=(30,140,80)); d.text((740,790),"-$30",font=F(FBL,48),fill=(30,140,80),anchor="ra")
    d.line([(340,890),(740,890)],fill=GR,width=4)
    if a>0.9: d.text((340,930),"Pagas",font=F(FB,44),fill=INK); d.text((740,930),"$170",font=F(FBL,48),fill=INK,anchor="ra")
    for k in range(3):
        b=ease((lt-1.2-k*0.25)/0.4)
        if b>0: coin(d,880,lerp(700,1250-k*60,b),60,"$",acc)
def tc_interes(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    bars=[("Tarjeta normal",0.22*3,(120,170,230),"~22%"),("Tarjeta de tienda",0.30*3,RED,"~30%")]
    for k,(name,v,col,lab) in enumerate(bars):
        a=ease((lt-0.3-k*0.5)/0.9); x=340+k*400; h=600*v*a
        d.rounded_rectangle([x-90,1350-h,x+90,1350],20,fill=col); ctext(d,x,1400,name,F(FB,38),WH)
        if a>0.2: ctext(d,x,1350-h-60,lab,F(FBL,64),col)
    ctext(d,540,640,"Interés al año (APR)",F(FB,48),GR)
def tc_meses(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    m=min(12,int(lt*3)+1); calendar(d,540,800,0.8,{},(120,170,230),f"Mes {m} de 12")
    paid=int(34*min(1,lt/4)); ctext(d,540,1050,f"Intereses: ${paid}",F(FBL,72),RED)
    a=ease((lt-1.0)/0.8); tilt=8*a
    cx,cy=540,1300; d.line([(cx,cy-40),(cx,cy+80)],fill=GR,width=10)
    lx,ly,rx,ry=cx-260,cy-40+tilt*6,cx+260,cy-40-tilt*6; d.line([(lx,ly),(rx,ry)],fill=GR,width=10)
    for x,y,txt,col in [(lx,ly,"Ahorro $30",acc),(rx,ry,"Interés $34",RED)]:
        d.rounded_rectangle([x-120,y+10,x+120,y+80],20,fill=col); ctext(d,x,y+45,txt,F(FB,36),INK)
def tc_ok(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); x=540; y=880
    d.rounded_rectangle([x-260,y-160,x+260,y+160],30,fill=acc,outline=INK,width=8); d.rounded_rectangle([x-200,y-80,x-110,y-10],10,fill=YEL)
    stamp(d,x,y+40,"PAGADA COMPLETA",(lt-0.5)/0.3,INK,52)
    if lt>1.2: ctext(d,540,1200,"Intereses: $0",F(FBL,80),acc)
# ---------- Tienda falsa ----------
def tf_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); browser(d,110,600,970,1380,"cyber-ofertas.shop")
    ctext(d,540,800,"CYBER MONDAY",F(FBL,80),INK); ctext(d,540,920,"-90% EN TODO",F(FBL,90),RED)
    for k,(x,y) in enumerate([(220,1100),(540,1180),(860,1100),(540,1300)]):
        a=back((lt-0.8-k*0.35)/0.4)
        if a>0.02: flag(d,x,y,min(a,1.1))
def tf_precio(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,460,760,acc)
    ctext(d,cx,cy-240,"Celular nuevo",F(FB,44),WH)
    k=ease((lt-0.5)/1.0); price=int(lerp(999,100,k)); ctext(d,cx,cy-100,f"${price}",F(FBL,110),RED if k>0.9 else WH)
    if k>0.95: flag(d,cx+250,cy-260,1.0); ctext(d,cx,cy+80,"¿Demasiado barato?",F(FB,44),(255,200,200))
def tf_url(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    browser(d,110,620,970,900,"megatienda.com",(30,140,80)); ctext(d,540,800,"✓ Original".replace("✓ ",""),F(FB,46),(30,140,80))
    a=ease((lt-0.8)/0.5)
    if a>0:
        browser(d,110,980,970,1260,"rnegatienda.com",RED); ctext(d,540,1160,"Falsa",F(FB,46),RED)
        if lt>1.6:
            r=40+6*math.sin(t*8); d.ellipse([310-r*1.5,1025-r,310+r*1.5,1025+r],outline=RED,width=6)
            ctext(d,540,1340,"\"rn\" se parece a \"m\"",F(FB,46),(255,200,200))
def tf_pago(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); opts=[("Tarjeta de crédito",False),("Zelle",True),("Transferencia",True),("Tarjeta de regalo",True)]
    ctext(d,540,640,"Formas de pago",F(FB,50),GR)
    for k,(name,only) in enumerate(opts):
        a=ease((lt-0.3-k*0.35)/0.4)
        if a<=0: continue
        y=760+k*150; d.rounded_rectangle([160,y-55,920,y+55],24,fill=CARD2 if only else (25,28,34),outline=RED if only else (60,66,78),width=5)
        d.text((200,y),name,font=F(FB,46),fill=WH if only else (90,96,108),anchor="lm")
        if not only: d.line([(190,y),(890,y)],fill=(90,96,108),width=5)
    if lt>2.2: stamp(d,540,1400,"NO PUEDES RECLAMAR",(lt-2.2)/0.3,RED,52)
def tf_contacto(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); d.rounded_rectangle([160,620,920,1000],24,fill=CARD2)
    ctext(d,540,680,"Contacto",F(FB,48),GR)
    for k,lab in enumerate(["Teléfono:","Dirección:"]): d.text((210,780+k*110),lab,font=F(FB,48),fill=WH); d.text((870,780+k*110),"—",font=F(FBL,48),fill=RED,anchor="ra")
    a=ease((lt-1.6)/0.6)
    if a>0:
        x,y=540,1250; d.rounded_rectangle([x-230,y-130,x+230,y+130],26,fill=(46,204,113),outline=INK,width=6); d.rounded_rectangle([x-180,y-70,x-100,y-10],10,fill=YEL)
        sx,sy=x+170,y-110; d.polygon([(sx,sy-60),(sx+60,sy-35),(sx+50,sy+40),(sx,sy+75),(sx-50,sy+40),(sx-60,sy-35)],fill=WH,outline=INK); ctext(d,sx,sy+5,"✓".replace("✓","OK"),F(FBL,34),INK)
SCENES.update({"bnpl_hook":bnpl_hook,"bnpl_split":bnpl_split,"bnpl_fee":bnpl_fee,"bnpl_varios":bnpl_varios,"bnpl_ok":bnpl_ok,"bnpl_cta":cta_bubbles(["SÍ","NO"]),
 "tc_hook":tc_hook,"tc_ahorro":tc_ahorro,"tc_interes":tc_interes,"tc_meses":tc_meses,"tc_ok":tc_ok,"tc_cta":cta_bubbles(["Comenta"]),
 "tf_hook":tf_hook,"tf_precio":tf_precio,"tf_url":tf_url,"tf_pago":tf_pago,"tf_contacto":tf_contacto,"tf_cta":cta_bubbles(["1","2","3","4"])})

# ---------- Cyber Monday: 3 cosas antes de pagar ----------
def check(d,x,y,r,ok=True):
    d.ellipse([x-r,y-r,x+r,y+r],fill=(46,204,113) if ok else RED,outline=INK,width=5)
    if ok: d.line([(x-r*0.45,y),(x-r*0.1,y+r*0.35),(x+r*0.5,y-r*0.35)],fill=INK,width=int(r*0.22),joint="curve")
    else: d.line([(x-r*0.4,y-r*0.4),(x+r*0.4,y+r*0.4)],fill=INK,width=int(r*0.22)); d.line([(x+r*0.4,y-r*0.4),(x-r*0.4,y+r*0.4)],fill=INK,width=int(r*0.22))
def cm_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,980
    browser(d,130,620,950,1320,"tienda.com/checkout")
    ctext(d,540,760,"CYBER MONDAY",F(FBL,70),INK)
    for k,txt in enumerate(["Precio total","Devoluciones","Cómo pagas"]):
        a=ease((lt-0.6-k*0.4)/0.4)
        if a<=0: continue
        y=890+k*120; d.rounded_rectangle([200,y-45,880,y+45],22,fill=(240,242,246))
        d.rounded_rectangle([225,y-25,275,y+25],8,outline=INK,width=4); d.text((310,y),txt,font=F(FB,44),fill=INK,anchor="lm")
def cm_total(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); x0,x1=230,850
    d.rectangle([x0,620,x1,1260],fill=WH)
    for k in range(13): d.polygon([(x0+k*48,1260),(x0+24+k*48,1290),(x0+48+k*48,1260)],fill=WH)
    rows=[("Producto","$50.00",0.2,INK),("Envío","$8.00",1.0,RED),("Impuesto (7%)","$3.50",1.8,RED)]
    y=700
    for name,val,t0,col in rows:
        if lt>t0: d.text((x0+40,y),name,font=F(FB,46),fill=INK,anchor="lm"); d.text((x1-40,y),val,font=F(FBL,48),fill=col,anchor="rm")
        y+=110
    if lt>2.6:
        d.line([(x0+40,y-30),(x1-40,y-30)],fill=GR,width=4)
        tot=50+11.5*ease((lt-2.6)/0.8); d.text((x0+40,y+30),"Total",font=F(FBL,54),fill=INK,anchor="lm"); d.text((x1-40,y+30),f"${tot:.2f}",font=F(FBL,60),fill=RED,anchor="rm")
    if lt>3.6: stamp(d,540,1400,"+23% MÁS",(lt-3.6)/0.3,RED,64)
def cm_devol(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,(txt,ok) in enumerate([("Devolución gratis 30 días",True),("Venta final: sin devolución",False)]):
        a=ease((lt-0.3-k*0.7)/0.5)
        if a<=0: continue
        y=lerp(1500,820+k*300,a); d.rounded_rectangle([140,y-110,940,y+110],30,fill=CARD2,outline=(46,204,113) if ok else RED,width=6)
        box(d,250,y,1.2,(200,150,90)); d.text((340,y),txt,font=F(FB,44),fill=WH,anchor="lm")
        check(d,860,y-70,40,ok)
def cm_tarjeta(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,(lab,col,ok) in enumerate([("Crédito",acc,True),("Débito",(120,170,230),False)]):
        x=300+k*480; y=900; a=ease((lt-0.2-k*0.3)/0.5)
        if a<=0: continue
        d.rounded_rectangle([x-200,y-130,x+200,y+130],24,fill=col,outline=INK,width=6); d.rounded_rectangle([x-150,y-60,x-80,y-10],10,fill=YEL)
        ctext(d,x,y+70,lab,F(FBL,52),INK)
    if lt>1.4:
        a=back((lt-1.4)/0.4); s=min(a,1.1); x,y=300,1220
        d.polygon([(x,y-110*s),(x+95*s,y-70*s),(x+80*s,y+60*s),(x,y+120*s),(x-80*s,y+60*s),(x-95*s,y-70*s)],fill=(46,204,113),outline=INK)
        check(d,x,y,40*s,True); ctext(d,x,y+180,"Puedes disputar",F(FB,40),WH); ctext(d,x,y+230,"el cargo",F(FB,40),WH)
    if lt>2.2: ctext(d,780,1240,"Menos protección",F(FB,40),(255,190,190))
SCENES.update({"cm_hook":cm_hook,"cm_total":cm_total,"cm_devol":cm_devol,"cm_tarjeta":cm_tarjeta,"cm_cta":cta_bubbles(["1","2","3"])})

# ---------- Diciembre sin deudas ----------
def dec_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); calendar(d,540,960,1.2,{k:RED for k in range(min(24,int(lt*10)))},RED,"Diciembre")
    if lt>1.0:
        a=back((lt-1.0)/0.4); s=min(a,1.1); cx,cy=820,1250
        d.rounded_rectangle([cx-170*s,cy-90*s,cx+170*s,cy+90*s],24,fill=(60,20,20),outline=RED,width=6); ctext(d,cx,cy,"Deuda: $1,250",F(FBL,44*s),(255,200,200))
def dec_lista(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); d.rectangle([250,600,830,1350],fill=WH)
    items=[("Mamá",80),("Papá",60),("Niños",150),("Amigos",60)]
    for k,(n,v) in enumerate(items):
        if lt>0.3+k*0.45: y=690+k*110; d.text((300,y),n,font=F(FB,48),fill=INK,anchor="lm"); d.text((780,y),f"${v}",font=F(FBL,50),fill=INK,anchor="rm")
    if lt>2.2:
        d.line([(300,1130),(780,1130)],fill=GR,width=4); d.text((300,1200),"Tope",font=F(FBL,54),fill=INK,anchor="lm"); d.text((780,1200),"$350",font=F(FBL,58),fill=(30,140,80),anchor="rm")
        stamp(d,540,1440,"ANTES DE COMPRAR",(lt-2.4)/0.3,acc,48)
def dec_efectivo(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(3):
        a=ease((lt-0.2-k*0.3)/0.5)
        if a>0: d.rounded_rectangle([360-k*20,lerp(1300,760+k*30,a),720-k*20,lerp(1480,940+k*30,a)],16,fill=(46,160,90),outline=INK,width=5); ctext(d,540-k*20,lerp(1390,850+k*30,a),"$",F(FBL,70),INK)
    if lt>1.4:
        d.rounded_rectangle([200,1100,880,1240],30,fill=CARD2,outline=acc,width=6); ctext(d,540,1170,"Se acaba = se acabó",F(FB,52),WH)
def dec_planes(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,(txt,price) in enumerate([("Amigo secreto","1 regalo"),("Regalos hechos en casa","casi $0"),("Experiencias juntos","tiempo")]):
        a=ease((lt-0.2-k*0.5)/0.4)
        if a<=0: continue
        y=lerp(1500,720+k*190,a); d.rounded_rectangle([130,y-75,950,y+75],30,fill=CARD2,outline=(70,78,92),width=5)
        d.text((170,y),txt,font=F(FB,42),fill=WH,anchor="lm"); d.text((910,y),price,font=F(FBL,42),fill=acc,anchor="rm")
def dec_enero(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); calendar(d,540,900,1.1,{},(120,170,230),"Enero")
    a=back((lt-0.6)/0.4)
    if a>0.02: s=min(a,1.1); d.rounded_rectangle([540-260*s,1220-70*s,540+260*s,1220+70*s],30,fill=acc,outline=INK,width=6); ctext(d,540,1220,"Deuda: $0",F(FBL,60*s),INK)
SCENES.update({"dec_hook":dec_hook,"dec_lista":dec_lista,"dec_efectivo":dec_efectivo,"dec_planes":dec_planes,"dec_enero":dec_enero,"dec_cta":cta_bubbles(["1","2","3"])})
# ---------- Estafa del paquete ----------
def pq_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,520,860,acc)
    a=back((lt-0.4)/0.4)
    if a>0.02:
        s=min(a,1.05); d.rounded_rectangle([cx-215*s,cy-300*s,cx+215*s,cy-60*s],26,fill=WH)
        d.text((cx-190*s,cy-260*s),"Mensaje · ahora",font=F(FB,26*s),fill=GR,anchor="lm")
        for j,l in enumerate(["Tu paquete no pudo","entregarse. Paga $1.99","de envío aquí:"]): d.text((cx-190*s,cy-210*s+j*42*s),l,font=F(FB,32*s),fill=INK,anchor="lm")
        d.text((cx-190*s,cy-85*s),"envios-paquete.co/pago",font=F(FB,30*s),fill=(40,90,220),anchor="lm")
    box(d,cx,cy+180,2.0,(200,150,90))
def pq_link(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); browser(d,110,640,970,1100,"envios-paquete.co/pago",RED)
    ctext(d,540,800,"Pagar $1.99",F(FBL,64),INK)
    for k,lab in enumerate(["Número de tarjeta","Fecha · CVV"]): d.rounded_rectangle([200,880+k*90,880,950+k*90],16,fill=(235,238,242),outline=GR,width=3); d.text((230,915+k*90),lab,font=F(FB,32),fill=GR,anchor="lm")
    if lt>1.2: stamp(d,540,1300,"¡ROBAN TU TARJETA!",(lt-1.2)/0.3,RED,52)
def pq_senales(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,txt in enumerate(["Te piden pagar poquito","Link raro (.co, .top, letras)","Prisa: \"hoy o se devuelve\""]):
        a=ease((lt-0.2-k*0.6)/0.4)
        if a<=0: continue
        y=lerp(1500,740+k*190,a); d.rounded_rectangle([130,y-75,950,y+75],30,fill=(60,20,20),outline=RED,width=5)
        flag(d,200,y+30,0.8); d.text((280,y),txt,font=F(FB,42),fill=(255,220,220),anchor="lm")
def pq_ok(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,460,760,acc)
    ctext(d,cx,cy-200,"App oficial",F(FB,46),WH); box(d,cx,cy-40,1.6,(200,150,90)); ctext(d,cx,cy+130,"Rastrea aquí",F(FBL,48),acc)
    if lt>1.0: stamp(d,cx,cy+400,"NO TOQUES EL LINK",(lt-1.0)/0.3,acc,46)
SCENES.update({"pq_hook":pq_hook,"pq_link":pq_link,"pq_senales":pq_senales,"pq_ok":pq_ok,"pq_cta":cta_bubbles(["SÍ","NO"])})
# ---------- Pago mínimo de la tarjeta ----------
def gift(d,x,y,s,col):
    d.rounded_rectangle([x-60*s,y-50*s,x+60*s,y+60*s],10,fill=col,outline=INK,width=5)
    d.rectangle([x-12*s,y-50*s,x+12*s,y+60*s],fill=YEL); d.rectangle([x-60*s,y-10*s,x+60*s,y+10*s],fill=YEL)
    d.ellipse([x-40*s,y-85*s,x-2*s,y-50*s],outline=YEL,width=int(8*s)); d.ellipse([x+2*s,y-85*s,x+40*s,y-50*s],outline=YEL,width=int(8*s))
def ccard(d,x,y,s,acc):
    d.rounded_rectangle([x-200*s,y-125*s,x+200*s,y+125*s],int(24*s),fill=acc,outline=INK,width=6)
    d.rounded_rectangle([x-150*s,y-60*s,x-80*s,y-10*s],8,fill=YEL); d.text((x-150*s,y+60*s),"**** 4821",font=F(FB,36*s),fill=INK,anchor="lm")
def mp_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,col in enumerate([(231,76,60),(120,170,230),(155,89,182)]):
        a=back((lt-0.1-k*0.2)/0.4)
        if a>0.02: gift(d,330+k*210,780,min(a,1.1),col)
    ccard(d,540,1080,1.0,acc)
    if lt>1.3:
        yr=2027+min(3,int((lt-1.3)*2.2)); s=min(1.1,back((lt-1.3)/0.3))
        d.rounded_rectangle([540-230*s,1300,540+230*s,1300+150*s],30,fill=(60,20,20),outline=RED,width=6)
        ctext(d,540,1300+75*s,f"Hasta {yr}",F(FBL,64*s),(255,200,200))
def mp_35(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); ctext(d,540,640,"Tarjeta al 24% · pagas $35/mes",F(FB,44),GR)
    k=ease(lt/3.2); n=int(43*k)
    d.rounded_rectangle([130,760,950,840],40,fill=CARD2); d.rounded_rectangle([130,760,130+820*k,840],40,fill=RED)
    ctext(d,540,920,f"{n} meses",F(FBL,80),WH)
    ctext(d,540,1010,"≈ 3 años y medio" if k>0.95 else "",F(FB,46),GR)
    ctext(d,540,1180,f"Intereses: ${int(498*k)}",F(FBL,86),RED)
    if lt>3.3: stamp(d,540,1400,"SOLO INTERESES",(lt-3.3)/0.3,RED,50)
def mp_100(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); ctext(d,540,640,"Intereses que pagas",F(FB,48),GR)
    for k,(name,v,col,lab,mes) in enumerate([("$35/mes",498,RED,"$498","43 meses"),("$100/mes",127,acc,"$127","12 meses")]):
        a=ease((lt-0.2-k*0.6)/0.9); x=340+k*400; h=650*v/498*a
        d.rounded_rectangle([x-100,1400-h,x+100,1400],20,fill=col); ctext(d,x,1450,name,F(FB,42),WH); ctext(d,x,1510,mes,F(FB,36),GR)
        if a>0.2: ctext(d,x,1400-h-60,lab,F(FBL,66),col)
def mp_full(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); x,y0,y1=540,620,1300
    d.rectangle([300,y0,780,y1],fill=WH)
    d.text((340,y0+60),"Estado de cuenta",font=F(FB,40),fill=INK)
    d.text((340,y0+170),"Saldo",font=F(FB,40),fill=INK); d.text((740,y0+170),"$1,000",font=F(FBL,44),fill=INK,anchor="ra")
    d.text((340,y0+260),"Mínimo",font=F(FB,40),fill=GR); d.text((740,y0+260),"$35",font=F(FBL,44),fill=GR,anchor="ra")
    a=ease((lt-0.5)/0.5)
    if a>0: d.rounded_rectangle([330,y0+360,750,y0+460],20,outline=acc,width=8); d.text((350,y0+410),"Pagas todo",font=F(FBL,42),fill=(30,140,80),anchor="lm"); check(d,710,y0+410,32)
    if lt>1.3: s=min(1.1,back((lt-1.3)/0.4)); ctext(d,540,1450,"Intereses: $0",F(FBL,90*s),acc)
SCENES.update({"mp_hook":mp_hook,"mp_35":mp_35,"mp_100":mp_100,"mp_full":mp_full,"mp_cta":cta_bubbles(["$35","$100","TODO"])})
# ---------- Código de verificación ----------
def cod_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,520,860,acc)
    a=back((lt-0.3)/0.4)
    if a>0.02:
        s=min(a,1.05); d.rounded_rectangle([cx-215*s,cy-300*s,cx+215*s,cy-40*s],26,fill=WH)
        d.text((cx-190*s,cy-260*s),"Mensaje · ahora",font=F(FB,26*s),fill=GR,anchor="lm")
        d.text((cx-190*s,cy-205*s),"Tu código es:",font=F(FB,34*s),fill=INK,anchor="lm")
        ctext(d,cx,cy-140*s,"482 913",F(FBL,70*s),(40,90,220))
        d.text((cx-190*s,cy-75*s),"No lo compartas con nadie.",font=F(FB,28*s),fill=RED,anchor="lm")
    if lt>1.4: stamp(d,cx,cy+260,"NO LO DES",(lt-1.4)/0.3,RED,56)
def cod_llamada(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,520,860,acc)
    ctext(d,cx,cy-280,"Llamada entrante",F(FB,40),GR); ctext(d,cx,cy-200,"\"Tu banco\"",F(FBL,56),WH)
    r=70+8*math.sin(t*8); d.ellipse([cx-r,cy-40-r,cx+r,cy-40+r],fill=acc)
    if lt>0.8:
        a=min(1.05,back((lt-0.8)/0.4)); d.rounded_rectangle([cx-240*a,cy+90,cx+240*a,cy+300],30,fill=WH,outline=INK,width=5)
        for j,l in enumerate(["Dime el código que","te acaba de llegar"]): ctext(d,cx,cy+150+j*60,l,F(FB,38*a),INK)
def cod_entran(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,txt in enumerate(["Entran a tu cuenta del banco","Se roban tu WhatsApp","Cambian tu contraseña"]):
        a=ease((lt-0.2-k*0.6)/0.4)
        if a<=0: continue
        y=lerp(1500,740+k*190,a); d.rounded_rectangle([130,y-75,950,y+75],30,fill=(60,20,20),outline=RED,width=5)
        flag(d,200,y+30,0.8); d.text((280,y),txt,font=F(FB,42),fill=(255,220,220),anchor="lm")
def cod_regla(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); x,y=540,900
    d.rounded_rectangle([x-400,y-260,x+400,y+260],40,fill=CARD2,outline=acc,width=8)
    ctext(d,x,y-130,"El banco NUNCA",F(FBL,66),WH); ctext(d,x,y-40,"te pide ese código",F(FBL,66),acc)
    if lt>0.9: check(d,x,y+130,60)
    if lt>1.6: stamp(d,x,y+420,"CUELGA Y LLAMA TÚ",(lt-1.6)/0.3,acc,48)
SCENES.update({"cod_hook":cod_hook,"cod_llamada":cod_llamada,"cod_entran":cod_entran,"cod_regla":cod_regla,"cod_cta":cta_bubbles(["SÍ","NO"])})
# ---------- Tarjetas de regalo ----------
def giftcard(d,x,y,s,acc,scratched=False,torn=False):
    d.rounded_rectangle([x-190*s,y-120*s,x+190*s,y+120*s],int(22*s),fill=(155,89,182),outline=INK,width=6)
    gift(d,x-100*s,y-10*s,0.9*s,(231,76,60)); ctext(d,x+70*s,y-40*s,"$50",F(FBL,70*s),WH)
    d.rounded_rectangle([x-20*s,y+40*s,x+170*s,y+95*s],10,fill=(230,230,230) if scratched else (180,185,195)); 
    if scratched: d.text((x-5*s,y+67*s),"7291-0045",font=F(FB,28*s),fill=INK,anchor="lm")
    if torn: d.polygon([(x+190*s,y-120*s),(x+110*s,y-120*s),(x+190*s,y-40*s)],fill=INK)
def gc_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); a=back((lt-0.2)/0.4)
    if a>0.02: giftcard(d,540,950,1.4*min(a,1.05),acc)
    if lt>1.2: stamp(d,540,1300,"REVISA ANTES",(lt-1.2)/0.3,acc,56)
def gc_empaque(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); giftcard(d,540,900,1.3,acc,scratched=lt>0.6,torn=lt>0.6)
    if lt>0.9:
        for k,txt in enumerate(["Empaque abierto","Código raspado"]): a=ease((lt-0.9-k*0.4)/0.4); d.rounded_rectangle([200,1180+k*140,880,1290+k*140],30,fill=(60,20,20),outline=RED,width=5); flag(d,260,1265+k*140,0.7); d.text((330,1235+k*140),txt,font=F(FB,44),fill=(255,220,220),anchor="lm")
def gc_recibo(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); d.rectangle([330,620,750,1250],fill=WH)
    for k in range(9): d.polygon([(330+k*47,1250),(353+k*47,1280),(376+k*47,1250)],fill=WH)
    d.text((370,690),"Recibo",font=F(FBL,50),fill=INK)
    for j,(a,b) in enumerate([("Tarjeta regalo","$50"),("Fecha","5 dic")]): d.text((370,800+j*80),a,font=F(FB,32),fill=INK); d.text((710,800+j*80),b,font=F(FBL,38),fill=INK,anchor="ra")
    if lt>0.8: stamp(d,540,1080,"GUÁRDALO",(lt-0.8)/0.3,acc,52)
def gc_pago(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,950; phone(d,cx,cy,520,760,acc)
    d.rounded_rectangle([cx-215,cy-260,cx+215,cy-30],26,fill=WH)
    for j,l in enumerate(["Debes una multa.","Paga HOY con tarjetas","de regalo de $500"]): d.text((cx-190,cy-210+j*55),l,font=F(FB,34),fill=INK,anchor="lm")
    if lt>1.0: stamp(d,cx,cy+180,"¡ES ESTAFA!",(lt-1.0)/0.3,RED,64)
SCENES.update({"gc_hook":gc_hook,"gc_empaque":gc_empaque,"gc_recibo":gc_recibo,"gc_pago":gc_pago,"gc_cta":cta_bubbles(["1","2","3"])})
# ---------- Falso departamento de fraude del banco ----------
def alert_card(d,cx,cy,s,lines,col=RED):
    d.rounded_rectangle([cx-230*s,cy-130*s,cx+230*s,cy+130*s],26,fill=WH,outline=col,width=8)
    d.ellipse([cx-200*s,cy-100*s,cx-120*s,cy-20*s],fill=col); ctext(d,cx-160*s,cy-60*s,"!",F(FBL,60*s),WH)
    for j,l in enumerate(lines): d.text((cx-100*s,cy-80*s+j*55*s),l,font=F(FBL if j==0 else FB,(32 if j==0 else 30)*s),fill=RED if j==0 else INK,anchor="lm")
def bk_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1020; phone(d,cx,cy,520,860,acc)
    p=1+0.04*math.sin(t*10); alert_card(d,cx,cy-150,0.92*p,["ALERTA DE FRAUDE","Cargo sospechoso","de $1,200"])
    for k in range(int(min(lt,2)*6)):
        a=k*0.9; coin(d,cx+300*math.cos(a+t),cy+250+120*math.sin(a+t),40,"$",YEL)
    if lt>0.6: stamp(d,cx,cy+260,"ES FALSA",(lt-0.6)/0.3,RED,64)
def bk_llamada(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,520,860,acc)
    ctext(d,cx,cy-280,"Llamada entrante",F(FB,40),GR); ctext(d,cx,cy-200,"\"Depto. de fraude\"",F(FBL,50),WH)
    r=70+8*math.sin(t*8); d.ellipse([cx-r,cy-40-r,cx+r,cy-40+r],fill=acc)
    if lt>0.8:
        a=min(1.05,back((lt-0.8)/0.4)); d.rounded_rectangle([cx-240*a,cy+90,cx+240*a,cy+300],30,fill=WH,outline=INK,width=5)
        for j,l in enumerate(["Tu cuenta está en","peligro. Actúa YA."]): ctext(d,cx,cy+150+j*60,l,F(FB,38*a),INK)
def bk_cuenta(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    d.rounded_rectangle([110,650,450,950],30,fill=CARD2,outline=acc,width=6); ctext(d,280,730,"Tu cuenta",F(FB,40),WH); ctext(d,280,840,"$"+str(max(0,5000-int(5000*ease((lt-0.4)/1.4)))),F(FBL,56),acc)
    d.rounded_rectangle([630,650,970,950],30,fill=(60,20,20),outline=RED,width=6); ctext(d,800,710,"\"Cuenta",F(FB,40),WH); ctext(d,800,760,"segura\"",F(FB,40),WH); ctext(d,800,860,"$"+str(int(5000*ease((lt-0.4)/1.4))),F(FBL,56),RED)
    for k in range(4):
        a=((lt*1.2+k*0.25)%1)
        if 0.4<lt<1.9: coin(d,lerp(450,630,a),800-80*math.sin(a*math.pi),36,"$",YEL)
    if lt>1.9: stamp(d,540,1150,"ES DEL ESTAFADOR",(lt-1.9)/0.3,RED,56)
def bk_regla(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); x,y=540,900
    d.rounded_rectangle([x-420,y-260,x+420,y+260],40,fill=CARD2,outline=acc,width=8)
    ctext(d,x,y-150,"Ningún banco te pide",F(FBL,58),WH); ctext(d,x,y-70,"mover tu dinero",F(FBL,58),acc); ctext(d,x,y+10,"\"para protegerlo\"",F(FBL,58),acc)
    if lt>0.9: check(d,x,y+150,60)
    if lt>1.6: stamp(d,x,y+420,"CUELGA Y LLAMA TÚ",(lt-1.6)/0.3,acc,48)
SCENES.update({"bk_hook":bk_hook,"bk_llamada":bk_llamada,"bk_cuenta":bk_cuenta,"bk_regla":bk_regla,"bk_cta":cta_bubbles(["SÍ","NO"])})
# ---------- Falsa policía / gobierno ----------
def badge(d,cx,cy,s):
    pts=[(cx+math.cos(math.radians(-90+k*36))*(150 if k%2==0 else 95)*s,cy+math.sin(math.radians(-90+k*36))*(150 if k%2==0 else 95)*s) for k in range(10)]
    d.polygon(pts,fill=YEL,outline=INK); d.ellipse([cx-55*s,cy-55*s,cx+55*s,cy+55*s],fill=(220,170,20),outline=INK,width=5)
def po_hook(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); badge(d,540,900,1.6+0.05*math.sin(t*6))
    if lt>0.3: stamp(d,540,900,"FALSO",(lt-0.3)/0.3,RED,90)
    if lt>1.0:
        a=min(1.05,back((lt-1.0)/0.4)); d.rounded_rectangle([540-330*a,1180,540+330*a,1320],30,fill=(60,20,20),outline=RED,width=6); ctext(d,540,1250,"61,000 denuncias al FBI",F(FBL,44*a),(255,220,220))
def po_amenaza(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,520,860,RED)
    ctext(d,cx,cy-280,"Llamada entrante",F(FB,40),GR); ctext(d,cx,cy-200,"\"Policía\"",F(FBL,56),WH)
    for k,txt in enumerate(["Orden de arresto","Faltaste a jurado","Paga YA o vas preso"]):
        a=ease((lt-0.3-k*0.6)/0.4)
        if a>0: d.rounded_rectangle([cx-230,cy-90+k*130,cx+230,cy+10+k*130],24,fill=(60,20,20),outline=RED,width=4); ctext(d,cx,cy-40+k*130,txt,F(FB,36),(255,220,220))
def po_pago(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,txt in enumerate(["Tarjetas de regalo","Criptomonedas","Un mensajero recoge el dinero","\"No le cuentes a nadie\""]):
        a=ease((lt-0.2-k*0.5)/0.4)
        if a<=0: continue
        y=lerp(1500,680+k*170,a); d.rounded_rectangle([110,y-70,970,y+70],30,fill=(60,20,20),outline=RED,width=5)
        flag(d,180,y+30,0.75); d.text((250,y),txt,font=F(FB,40),fill=(255,220,220),anchor="lm")
def po_regla(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); x,y=540,900
    d.rounded_rectangle([x-420,y-260,x+420,y+260],40,fill=CARD2,outline=acc,width=8)
    ctext(d,x,y-150,"La policía y el gobierno",F(FBL,54),WH); ctext(d,x,y-70,"NUNCA te cobran",F(FBL,58),acc); ctext(d,x,y+10,"por teléfono",F(FBL,58),acc)
    if lt>0.9: check(d,x,y+150,60)
    if lt>1.6: stamp(d,x,y+420,"CUELGA Y VERIFICA",(lt-1.6)/0.3,acc,48)
SCENES.update({"po_hook":po_hook,"po_amenaza":po_amenaza,"po_pago":po_pago,"po_regla":po_regla,"po_cta":cta_bubbles(["SÍ","NO"])})
# ---------- SMS de 2a persona (gancho en el fotograma 0) ----------
def sms_phone(d,lt,t,acc,lines,link,col=RED):
    cx,cy=540,1000; phone(d,cx,cy,560,900,acc)
    s=1.0+0.03*math.sin(t*8)
    d.rounded_rectangle([cx-250,cy-340,cx+250,cy-330+150+len(lines)*58],26,fill=WH)
    d.text((cx-215,cy-295),"Mensaje · ahora",font=F(FB,28),fill=GR,anchor="lm")
    for j,l in enumerate(lines): d.text((cx-225,cy-240+j*58),l,font=F(FB,40),fill=INK,anchor="lm")
    d.text((cx-225,cy-240+len(lines)*58),link,font=F(FB,34),fill=(40,90,220),anchor="lm")
    if lt>0.9:
        tx,ty=cx-80,cy-240+len(lines)*58+55; ph=(lt*1.5)%1
        d.ellipse([tx-22,ty-22,tx+22,ty+22],fill=(255,255,255,170),outline=(40,90,220),width=4)
        r=22+60*ph; d.ellipse([tx-r,ty-r,tx+r,ty+r],outline=(40,90,220,int(255*(1-ph))),width=5)
def pe_sms(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); sms_phone(d,lt,t,acc,["Peaje SIN PAGAR: $6.99.","Paga HOY o tendrás","una multa de $50."],"pago-peaje-ejemplo.xyz")
def pe_web(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); browser(d,110,620,970,1260,"pago-peaje-ejemplo.xyz",RED)
    ctext(d,540,780,"Pagar peaje: $6.99",F(FBL,58),INK)
    for k,lab in enumerate(["Número de tarjeta","Fecha · CVV","Número de licencia"]):
        a=ease((lt-0.2-k*0.3)/0.3)
        if a>0: d.rounded_rectangle([200,870+k*100,880,940+k*100],16,fill=(235,238,242),outline=GR,width=3); d.text((230,905+k*100),lab,font=F(FB,32),fill=GR,anchor="lm")
    if lt>1.4: stamp(d,540,1400,"ROBAN TUS DATOS",(lt-1.4)/0.3,RED,54)
def alertas(d,lt,items):
    for k,(org,txt) in enumerate(items):
        a=back((lt-0.2-k*0.5)/0.4)
        if a<=0.02: continue
        s=min(a,1.05); y=760+k*300
        d.rounded_rectangle([540-400*s,y-120*s,540+400*s,y+120*s],30,fill=(60,20,20),outline=RED,width=6)
        ctext(d,540,y-45*s,org,F(FBL,72*s),WH); ctext(d,540,y+45*s,txt,F(FB,38*s),(255,220,220))
def pe_alerta(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); alertas(d,lt,[("FTC","\"Probablemente es una estafa\""),("FBI","Alerta por mensajes de peaje falsos")])
def pe_accion(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,950; phone(d,cx,cy,520,820,acc)
    ctext(d,cx,cy-240,"Mensaje",F(FB,40),GR)
    a=ease((lt-0.3)/0.6); d.rounded_rectangle([cx-220,cy-180,cx+220-400*a,cy-40],20,fill=(255,255,255,int(255*(1-a))))
    ctext(d,cx,cy-110,"BORRADO" if a>0.9 else "",F(FBL,48),acc)
    ctext(d,cx,cy+80,"Revisa en la página",F(FB,40),WH); ctext(d,cx,cy+140,"OFICIAL de tu peaje",F(FBL,44),acc)
    if lt>1.0: stamp(d,cx,cy+330,"NO TOQUES EL LINK",(lt-1.0)/0.3,acc,46)
SCENES.update({"pe_sms":pe_sms,"pe_web":pe_web,"pe_alerta":pe_alerta,"pe_accion":pe_accion})
def ca_sms(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); sms_phone(d,lt,t,acc,["Ayuda a un niño a tener","regalo esta Navidad.","Dona aquí:"],"donar-ejemplo.xyz")
def ca_senales(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,txt in enumerate(["Nombre parecido a uno famoso","Pide tarjeta de regalo o cripto","Pide transferencia o efectivo"]):
        a=ease((lt-0.2-k*0.5)/0.4)
        if a<=0: continue
        y=lerp(1500,740+k*190,a); d.rounded_rectangle([110,y-75,970,y+75],30,fill=(60,20,20),outline=RED,width=5)
        flag(d,180,y+30,0.8); d.text((260,y),txt,font=F(FB,40),fill=(255,220,220),anchor="lm")
def ca_alerta(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); alertas(d,lt,[("FBI","Alerta: estafas de caridad"),("1 dic 2026","en esta temporada de fiestas")])
def ca_accion(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); browser(d,110,640,970,1140,"escribe tú la página",(30,140,80))
    ctext(d,540,800,"Dona solo a quien",F(FBL,56),INK); ctext(d,540,880,"YA CONOCES",F(FBL,70),(30,140,80)); check(d,540,1010,55)
    if lt>1.0: stamp(d,540,1330,"PAGA CON TARJETA O CHEQUE",(lt-1.0)/0.3,acc,42)
SCENES.update({"ca_sms":ca_sms,"ca_senales":ca_senales,"ca_alerta":ca_alerta,"ca_accion":ca_accion})
# ---- semana 6: paquete falso (pk) y trabajo falso (tj) ----
def pk_sms(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); sms_phone(d,lt,t,acc,["Tu PAQUETE no se pudo","entregar. Actualiza tu","dirección aquí:"],"paquete-ejemplo.xyz")
def pk_web(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); browser(d,110,620,970,1260,"paquete-ejemplo.xyz",RED)
    ctext(d,540,780,"Cargo de entrega: $1.99",F(FBL,54),INK)
    for k,lab in enumerate(["Dirección","Número de tarjeta","Fecha · CVV"]):
        a=ease((lt-0.2-k*0.3)/0.3)
        if a>0: d.rounded_rectangle([200,870+k*100,880,940+k*100],16,fill=(235,238,242),outline=GR,width=3); d.text((230,905+k*100),lab,font=F(FB,32),fill=GR,anchor="lm")
    if lt>1.4: stamp(d,540,1400,"ROBAN TU TARJETA",(lt-1.4)/0.3,RED,54)
def pk_alerta(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); alertas(d,lt,[("CORREO DE EE. UU.","\"No te mandamos links\""),("FTC","Estafa de texto muy común")])
def pk_accion(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,950; phone(d,cx,cy,520,820,acc)
    ctext(d,cx,cy-240,"Mensaje",F(FB,40),GR)
    a=ease((lt-0.3)/0.6); d.rounded_rectangle([cx-220,cy-180,cx+220-400*a,cy-40],20,fill=(255,255,255,int(255*(1-a))))
    ctext(d,cx,cy-110,"BORRADO" if a>0.9 else "",F(FBL,48),acc)
    ctext(d,cx,cy+80,"Busca tu rastreo en",F(FB,40),WH); ctext(d,cx,cy+140,"la página OFICIAL",F(FBL,44),acc)
    if lt>1.0: stamp(d,cx,cy+330,"NO TOQUES EL LINK",(lt-1.0)/0.3,acc,46)
SCENES.update({"pk_sms":pk_sms,"pk_web":pk_web,"pk_alerta":pk_alerta,"pk_accion":pk_accion})
def tj_sms(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); sms_phone(d,lt,t,acc,["Hola, vimos tu perfil.","Gana $300 al día desde","casa. Escríbenos:"],"trabajo-casa-ejemplo.xyz")
def tj_tareas(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,980; phone(d,cx,cy,560,880,acc)
    ctext(d,cx,cy-330,"Tus tareas de hoy",F(FBL,44),WH)
    for k in range(3):
        a=ease((lt-0.2-k*0.35)/0.3)
        if a<=0: continue
        y=cy-200+k*130; d.rounded_rectangle([cx-230,y-50,cx+230,y+50],20,fill=WH)
        d.text((cx-200,y),f"Dar 5 estrellas #{k+1}",font=F(FB,34),fill=INK,anchor="lm"); check(d,cx+180,y,26)
    if lt>1.3:
        a=back((lt-1.3)/0.4); ctext(d,cx,cy+290,"+$10 pagados",F(FBL,int(64*min(a,1.05))),acc)
        ctext(d,cx,cy+370,"(para que confíes)",F(FB,36),WH)
def tj_deposito(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,950; phone(d,cx,cy,560,860,acc)
    ctext(d,cx,cy-300,"Para cobrar tus $900",F(FB,42),WH); ctext(d,cx,cy-230,"primero deposita:",F(FB,42),WH)
    a=back((lt-0.3)/0.4); ctext(d,cx,cy-80,"$500",F(FBL,int(150*min(max(a,0.01),1.05))),RED)
    if lt>1.2: stamp(d,cx,cy+200,"¡ES ESTAFA!",(lt-1.2)/0.3,RED,56)
def tj_accion(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); alertas(d,lt,[("FTC","\"Nunca pagues para que te paguen\""),("TU ACCIÓN","Bloquea y borra el mensaje")])
SCENES.update({"tj_sms":tj_sms,"tj_tareas":tj_tareas,"tj_deposito":tj_deposito,"tj_accion":tj_accion})
# ---- semana 7: emergencia familiar con voz clonada (fe) y "número equivocado" (wn) ----
def fe_llamada(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,540,880,acc)
    ctext(d,cx,cy-300,"Llamada entrante",F(FB,40),GR); ctext(d,cx,cy-225,"Tu NIETO",F(FBL,64),WH)
    r=70+8*math.sin(t*8); d.ellipse([cx-r,cy-60-r,cx+r,cy-60+r],fill=acc)
    for k in range(3):
        ph=(t*1.2+k/3)%1; rr=80+90*ph; d.ellipse([cx-rr,cy-60-rr,cx+rr,cy-60+rr],outline=acc+(int(200*(1-ph)),),width=5)
    d.rounded_rectangle([cx-250,cy+90,cx+250,cy+330],30,fill=WH,outline=INK,width=5)
    for j,l in enumerate(["\"¡Abuela, estoy en","problemas! No le","digas a nadie.\""]): ctext(d,cx,cy+145+j*68,l,F(FBL,40),INK)
def fe_voz(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx=540
    ctext(d,cx,760,"Un audio corto",F(FB,52),WH); ctext(d,cx,830,"de internet...",F(FB,52),WH)
    for k in range(24):
        h=40+60*abs(math.sin(t*6+k*0.7)); x=170+k*31; d.rounded_rectangle([x,1000-h,x+18,1000+h],8,fill=acc if k%2 else (120,200,255))
    if lt>0.8: a=back((lt-0.8)/0.4); ctext(d,cx,1210,"= SU VOZ COPIADA",F(FBL,int(64*min(a,1.05))),RED)
    if lt>1.4: stamp(d,cx,1390,"CON INTELIGENCIA ARTIFICIAL",(lt-1.4)/0.3,RED,40)
def fe_alerta(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); alertas(d,lt,[("FTC","\"No confíes en la voz\""),("SEÑAL DE ESTAFA","Te piden que sea secreto")])
def fe_accion(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,950; phone(d,cx,cy,520,820,acc)
    a=ease((lt-0.2)/0.5); r=70; d.ellipse([cx-r,cy-200-r,cx+r,cy-200+r],fill=RED if a<0.9 else acc)
    ctext(d,cx,cy-200,"COLGAR" if a<0.9 else "LLAMAR",F(FBL,34),WH)
    ctext(d,cx,cy+0,"Llámalo TÚ",F(FBL,60),WH); ctext(d,cx,cy+80,"al número que",F(FB,40),WH); ctext(d,cx,cy+135,"ya conoces",F(FBL,44),acc)
    if lt>1.0: stamp(d,cx,cy+320,"CUELGA PRIMERO",(lt-1.0)/0.3,acc,46)
SCENES.update({"fe_llamada":fe_llamada,"fe_voz":fe_voz,"fe_alerta":fe_alerta,"fe_accion":fe_accion})
def wn_sms(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); sms_phone(d,lt,t,acc,["Hola, ¿eres Ana?","¿Cuándo nos","vemos?"],"Responder")
def wn_chat(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,580,900,acc)
    msgs=[(1,"Perdón, número equivocado"),(0,"¡Qué amable eres!"),(0,"¿Seamos amigos?"),(0,"Yo gano mucho invirtiendo")]
    for k,(me,txt) in enumerate(msgs):
        a=ease((lt-0.1-k*0.45)/0.3)
        if a<=0: continue
        y=cy-300+k*140; w=F(FB,32).getlength(txt)+50
        x0=cx+250-w if me else cx-250
        d.rounded_rectangle([x0,y,x0+w,y+90],26,fill=(acc if me else WH)+(int(255*a),))
        d.text((x0+25,y+45),txt,font=F(FB,32),fill=INK,anchor="lm")
def wn_inversion(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); browser(d,110,620,970,1260,"inversion-ejemplo.xyz",RED)
    ctext(d,540,760,"Tu ganancia: +300%",F(FBL,54),(30,140,80))
    pts=[(200+k*68,1120-int(300*ease((lt-0.2)/1.0)*(k/9)**2)-12*math.sin(k)) for k in range(10)]
    d.line(pts,fill=(30,140,80),width=10)
    if lt>1.3: stamp(d,540,1400,"PÁGINA FALSA",(lt-1.3)/0.3,RED,56)
def wn_accion(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); alertas(d,lt,[("FTC","\"No es grosero ignorarlo\""),("TU ACCIÓN","No contestes: bloquea y borra")])
SCENES.update({"wn_sms":wn_sms,"wn_chat":wn_chat,"wn_inversion":wn_inversion,"wn_accion":wn_accion})
# ---- semana 9: "Mamá, perdí mi teléfono" (mh) ----
def mh_sms(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,580,900,acc)
    ctext(d,cx,cy-360,"Número nuevo",F(FB,36),GR); ctext(d,cx,cy-310,"+1 (555) 010-ejemplo",F(FB,30),GR)
    msgs=["Mamá, perdí mi teléfono","Este es mi número nuevo","Necesito $800 URGENTE","Te lo devuelvo mañana"]
    for k,txt in enumerate(msgs):
        a=ease((lt-0.1-k*0.5)/0.3) if lt<3 else 1
        if a<=0: continue
        y=cy-240+k*130; fo=F(FB,34); w=fo.getlength(txt)+50
        d.rounded_rectangle([cx-250,y,cx-250+w,y+92],26,fill=(WH if k!=2 else (255,225,225))+(int(255*a),))
        d.text((cx-225,y+46),txt,font=fo,fill=RED if k==2 else INK,anchor="lm")
def mh_pago(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,560,880,acc)
    ctext(d,cx,cy-320,"App de pagos",F(FB,38),GR)
    ctext(d,cx,cy-200,"Enviar a: número nuevo",F(FB,34),WH)
    a=min(1,lt/1.2); ctext(d,cx,cy-60,f"${int(800*ease(a))}",F(FBL,150),acc)
    pulse=1+0.05*math.sin(t*10)
    d.rounded_rectangle([cx-200*pulse,cy+120,cx+200*pulse,cy+230],40,fill=acc); ctext(d,cx,cy+175,"ENVIAR",F(FBL,48),INK)
    if lt>1.6:
        k=back((lt-1.6)/0.4); r=int(110*min(k,1.05)); d.ellipse([cx-r,cy+330-r,cx+r,cy+330+r],fill=(241,196,15),outline=INK,width=6)
        ctext(d,cx,cy+330,"ESPERA",F(FBL,int(40*min(k,1.05))),INK)
def mh_llamada(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,540,880,acc)
    ctext(d,cx,cy-300,"Llamando a",F(FB,40),GR); ctext(d,cx,cy-225,"Mi hija",F(FBL,64),WH)
    ctext(d,cx,cy-160,"(el número de siempre)",F(FB,32),GR)
    r=70+8*math.sin(t*8); d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=acc)
    for k in range(3):
        ph=(t*1.2+k/3)%1; rr=80+90*ph; d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],outline=acc+(int(200*(1-ph)),),width=5)
    if lt>1.2:
        a=ease((lt-1.2)/0.4); d.rounded_rectangle([cx-250,cy+150,cx+250,cy+330],30,fill=(255,255,255,int(255*a)),outline=INK,width=5)
        for j,l in enumerate(["\"¡Mamá, mi teléfono","está aquí!\""]): ctext(d,cx,cy+205+j*62,l,F(FBL,40),INK)
    if lt>2.4: stamp(d,cx,cy+460,"ERA ESTAFA",(lt-2.4)/0.3,RED,56)
def mh_regla(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); alertas(d,lt,[("FTC","\"Llama tú al número que conoces\""),("SEÑAL DE ESTAFA","Número nuevo + dinero urgente")])
SCENES.update({"mh_sms":mh_sms,"mh_pago":mh_pago,"mh_llamada":mh_llamada,"mh_regla":mh_regla})

# ---- semana 10: «Mami, este es mi nuevo número» (nn), guion de Dorian ----
def nn_sms(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,600,900,acc)
    ctext(d,cx,cy-360,"Número desconocido",F(FB,36),GR); ctext(d,cx,cy-310,"+1 (555) 010-ejemplo",F(FB,30),GR)
    msgs=["Mami, soy yo","Perdí mi teléfono","Este es mi nuevo número","Necesito ayuda...","...pero no le digas a nadie"]
    for k,txt in enumerate(msgs):
        a=ease((lt-0.1-k*0.55)/0.3)
        if a<=0: continue
        y=cy-250+k*118; fo=F(FB,34); w=fo.getlength(txt)+50
        bad=k==4
        d.rounded_rectangle([cx-260,y,cx-260+w,y+88],26,fill=((255,225,225) if bad else WH)+(int(255*a),))
        d.text((cx-235,y+44),txt,font=fo,fill=RED if bad else INK,anchor="lm")
def nn_urgencia(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,900
    r=170; d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=WH,outline=RED,width=12)
    for k in range(12):
        a=k*math.pi/6; d.line([(cx+150*math.cos(a),cy+150*math.sin(a)),(cx+130*math.cos(a),cy+130*math.sin(a))],fill=INK,width=6)
    a=t*4; d.line([(cx,cy),(cx+120*math.sin(a),cy-120*math.cos(a))],fill=RED,width=10); d.ellipse([cx-14,cy-14,cx+14,cy+14],fill=INK)
    if lt>0.5:
        k=back((lt-0.5)/0.4); s=min(k,1.05)
        d.rounded_rectangle([cx-360*s,cy+230,cx+360*s,cy+330],30,fill=WH); ctext(d,cx,cy+280,"Mándame $900 por la app YA",F(FBL,int(40*s)),INK)
    for k,txt in enumerate(["PRISA","SECRETO","DINERO RÁPIDO"]):
        if lt>1.0+k*0.5: stamp(d,cx,cy+420+k*110,txt,(lt-1.0-k*0.5)/0.3,RED,48)
def nn_llamada(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA"); cx,cy=540,1000; phone(d,cx,cy,560,900,acc)
    a=ease((lt-0.2)/0.5)
    if lt<1.3:
        ctext(d,cx,cy-280,"Número nuevo",F(FBL,52),WH); r=70; d.ellipse([cx-r,cy-60-r,cx+r,cy-60+r],fill=RED); ctext(d,cx,cy-60,"COLGAR",F(FBL,30),WH)
        if lt>0.7: strike(d,cx-200,cy-280,cx+200,(lt-0.7)/0.4)
    else:
        ctext(d,cx,cy-300,"Llamando a",F(FB,40),GR); ctext(d,cx,cy-225,"Mi hijo",F(FBL,64),WH); ctext(d,cx,cy-160,"(contacto guardado)",F(FB,32),GR)
        r=70+8*math.sin(t*8); d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=acc)
        for k in range(3):
            ph=(t*1.2+k/3)%1; rr=80+90*ph; d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],outline=acc+(int(200*(1-ph)),),width=5)
        if lt>2.0: stamp(d,cx,cy+300,"NO ENVÍES NADA",(lt-2.0)/0.3,acc,50)
def nn_cierre(im,lt,t,acc):
    d=ImageDraw.Draw(im,"RGBA")
    items=["Suscríbete","Dale like","Comparte","Comenta"]
    for k,txt in enumerate(items):
        a=back((lt-1.5-k*0.45)/0.35)
        if a<=0.02: continue
        s=min(a,1.05); y=820+k*150
        d.rounded_rectangle([540-300*s,y-55*s,540+300*s,y+55*s],40,fill=acc if k==3 else CARD2,outline=acc,width=5)
        ctext(d,540,y,txt,F(FBL,int(54*s)),INK if k==3 else WH)
SCENES.update({"nn_sms":nn_sms,"nn_urgencia":nn_urgencia,"nn_llamada":nn_llamada,"nn_cierre":nn_cierre})
