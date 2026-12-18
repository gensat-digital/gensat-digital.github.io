# Ayudas compartidas de la tanda Animal del día #9-#13.
import sys; sys.path.insert(0,"/home/user/canal-sabias")
from sabias_lib import *
GOLD=(255,214,60)
def fit(d,txt,x,y,size,fill=(255,255,255),maxw=980):
    while size>30 and d.textlength(txt,font=F(size))+size//4>maxw: size-=4
    label(d,txt,x,y,size,fill=fill)
def pop_in(t,t0,dur=0.4,cap=1.1): return min(cap,back((t-t0)/dur)) if t>t0 else 0
def hook(d,t,l1,l2,c2=GOLD,y1=330,y2=480,s1=130,s2=100):
    a=1.0+0.05*math.sin(t*8); fit(d,l1,540,y1,int(s1*a)); fit(d,l2,540,y2,int(s2*a),fill=c2)
def fact(d,t,t0,txt,y=1440,size=66,fill=GOLD):
    if t>t0-0.3:
        a=pop_in(t,t0-0.3); fit(d,txt,540,y,int(size*a),fill=fill)
def bubble(d,x,y,r,glow=False):
    if glow: d.ellipse([x-r*1.8,y-r*1.8,x+r*1.8,y+r*1.8],fill=(255,240,150,70))
    d.ellipse([x-r,y-r,x+r,y+r],fill=(220,245,255,90),outline=(255,255,255,230),width=max(2,int(r/6)))
    d.ellipse([x-r*0.5,y-r*0.6,x-r*0.15,y-r*0.25],fill=(255,255,255,220))
def arrow(d,x0,y0,x1,y1,col,w=14):
    d.line([(x0,y0),(x1,y1)],fill=OUT,width=w+10); d.line([(x0,y0),(x1,y1)],fill=col,width=w)
    ang=math.atan2(y1-y0,x1-x0); hl=w*3
    pts=[(x1+hl*0.6*math.cos(ang),y1+hl*0.6*math.sin(ang)),(x1+hl*math.cos(ang+2.5),y1+hl*math.sin(ang+2.5)),(x1+hl*math.cos(ang-2.5),y1+hl*math.sin(ang-2.5))]
    d.polygon(pts,fill=col,outline=OUT,width=5)
def blobs(d,pts,col,ow=8):
    for x,y,r in pts: d.ellipse([x-r-ow,y-r-ow,x+r+ow,y+r+ow],fill=OUT)
    for x,y,r in pts: d.ellipse([x-r,y-r,x+r,y+r],fill=col)
def end_card(bg,num,t,tl,q=("¿Qué animal quieres","para el próximo video?")):
    im=bg.copy(); d=ImageDraw.Draw(im,"RGBA")
    label(d,f"Animal del día {num}",540,170,44); c=tl.n-1; cta(d,t,tl,c)
    a=pop_in(t,tl.wt("animal",c)-0.3,0.4,1.0)
    if a>0:
        d.rounded_rectangle([70,1000,1010,1330],60,fill=(40,30,80,150))
        fit(d,q[0],540,1100,int(80*a)); fit(d,q[1],540,1220,int(80*a),fill=GOLD)
    return im,d
def run(tl,draw,fx,out,bg=None,num="",q=None,cta_last=None):
    os.makedirs("frames",exist_ok=True); N=int(tl.TOTAL*FPS)
    if cta_last is None: cta_last=tl.n>4
    c=tl.n-1
    if cta_last: fx=fx+[(tl.SC[c][0]-0.2,"whoosh",0.4)]+[(tl.wt(k,c),"pop",0.5) for k in ("suscr","like","comparte","comenta")]
    for n in range(N):
        t=n/FPS; i,lt=tl.at(t); im,d=(end_card(bg,num,t,tl,q) if q else end_card(bg,num,t,tl)) if (cta_last and i>=c) else draw(t,i,lt); subs(d,t,tl)
        finish(im,t,i,lt).convert("RGB").save(f"frames/{n:05d}.jpg",quality=92)
    build_audio_video(tl,fx,out); print("ok",out,round(tl.TOTAL,1))
