import cairocffi as C, numpy as np, cv2, math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W,H,F,T=1080,1920,30,27.0
CX,CY,R=540,960,345
cream=(250,241,222); amber=(255,190,92)
def font(s,w=800):
    f=ImageFont.truetype('fonts/Cairo.ttf',s,layout_engine=ImageFont.Layout.RAQM)
    ax=f.get_variation_axes(); f.set_variation_by_axes([w if a['maximum']>100 else 0 for a in ax]); return f
cache={}
def spr(t,s,col=cream,w=800,rtl=True):
    k=(t,s,col,w,rtl)
    if k not in cache:
        f=font(s,w); kw=dict(direction='rtl' if rtl else 'ltr',language='ar' if rtl else 'en')
        b=f.getbbox(t,**kw); im=Image.new('L',(b[2]-b[0]+20,int(s*2.2)))
        ImageDraw.Draw(im).text((10-b[0],int(s*.1)),t,255,font=f,**kw)
        a=np.asarray(im).astype(np.uint16); o=np.zeros(a.shape+(4,),np.uint8)
        for i,c in enumerate(col[::-1]): o[...,i]=a*c//255
        o[...,3]=a; o=np.ascontiguousarray(o)
        cache[k]=(C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_ARGB32,o.shape[1],o.shape[0]),o.shape[1])
    return cache[k]
def text(c,t,s,y,a=1,**k):
    if a<=0:return
    p,w=spr(t,s,**k); assert w<1000,(t,w)
    c.set_source_surface(p,round(540-w/2),y); c.paint_with_alpha(min(1,a))
cl=lambda x:max(0,min(1,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def win(t,a,b,f=.45): return ez((t-a)/f)*(1-ez((t-b+f)/f))
def grad(a,b):
    y=np.linspace(0,1,H)[:,None,None]; g=np.array(a)*(1-y)+np.array(b)*y
    g=np.broadcast_to(g,(H,W,3))+np.random.default_rng(1).uniform(-.6,.6,(H,W,1))
    return np.dstack([g[...,::-1].clip(0,255),np.full((H,W),255)]).astype(np.uint8)
night=grad((13,22,44),(28,54,74)); dawn=grad((22,48,74),(150,84,62)); cold=grad((18,20,28),(48,52,60))
rnd=random.Random(5); segs=[]
def br(x,y,a,l,w,d,par):
    x2,y2=x+l*math.cos(a),y-l*math.sin(a); segs.append((x,y,x2,y2,w,d,rnd.random(),rnd.random()))
    if d<8:
        for s in (-1,1): br(x2,y2,a+s*rnd.uniform(.25,.52),l*rnd.uniform(.74,.86),w*.68,d+1,0)
br(0,0,math.pi/2,118,25,0,0)
def tree(c,g,leaf,dry):
    base=CY+215
    c.save(); c.translate(CX,base); s=.16+.84*g; c.scale(s,s); c.set_line_cap(1)
    dep=1+g*8
    for x,y,x2,y2,w,d,r,q in segs:
        k=cl(dep-d)
        if k<=0: continue
        c.set_source_rgb(.36+.1*dry,.25+.12*dry,.19+.2*dry); c.set_line_width(max(1.5,w*(.5+.5*g)))
        c.move_to(x,y); c.line_to(x+(x2-x)*k,y+(y2-y)*k); c.stroke()
    for x,y,x2,y2,w,d,r,q in segs:
        k=cl(dep-d)
        if k<=0 or d<min(5,int(dep)-1) or q>leaf: continue
        z=(8+9*r)*k*(1+1.3*(1-g))
        c.set_source_rgba(*[(.38,.68,.42),(.55,.78,.42),(.98,.74,.36)][int(r*2.99)],.92)
        c.save(); c.translate(x+(x2-x)*k,y+(y2-y)*k); c.rotate(r*6.3); c.scale(1,.6); c.arc(0,0,z,0,6.3); c.restore(); c.fill()
    c.restore()
S=[0,4.3,12.8,17,21.6,T]
def state(t):
    if t<S[1]: d,m,g,leaf,dry=0,1,0,1,0
    elif t<S[3]:
        d=365*cl((t-S[1]-.4)/7.4); m=1.01**d; g=((m-1)/36.79)**.55; leaf,dry=1,0
    elif t<S[4]:
        d=365*ez((t-S[3]-.5)/2.8); m=.99**d; g=1-.12*d/365; leaf=1-d/365; dry=d/365
    else: d,m=0,1; dry=1-ez((t-S[4])/1.3); g=1-.12*dry; leaf=1-dry
    return int(d),m,g,leaf,dry
def frame(t):
    d,m,g,leaf,dry=state(t)
    b=cv2.addWeighted(night,1-g,dawn,g,0)
    if dry>0: b=cv2.addWeighted(b,1-dry,cold,dry,0)
    b=np.ascontiguousarray(b); sf=C.ImageSurface.create_for_data(memoryview(b).cast('B'),C.FORMAT_ARGB32,W,H); c=C.Context(sf)
    # lens
    c.save(); c.arc(CX,CY,R,0,6.3); c.clip()
    p=C.LinearGradient(0,CY-R,0,CY+R); mix=lambda a,b:[a[i]*(1-g)+b[i]*g for i in range(3)]
    for o,a,e in((0,(.10,.18,.32),(.30,.52,.66)),(1,(.24,.40,.50),(1,.78,.52))):
        q=mix(a,e); q=[v*(1-dry)+(.42 if o else .28)*dry for v in q]; p.add_color_stop_rgb(o,*q)
    c.set_source(p); c.paint()
    c.set_source_rgba(1,.88,.6,.85*(1-dry)); c.arc(CX+150,CY+230-330*g,48,0,6.3); c.fill()
    c.set_source_rgb(.17+.08*dry,.15+.09*dry,.15+.1*dry); c.move_to(CX-R,CY+225); c.curve_to(CX-120,CY+195,CX+120,CY+195,CX+R,CY+225); c.line_to(CX+R,CY+R); c.line_to(CX-R,CY+R); c.fill()
    if t>=1.2:
        pop=max(.01,ez((t-1.2)/.8))
        if t<S[1]:
            c.save(); c.translate(CX,CY+215); c.scale(pop,pop); c.translate(-CX,-CY-215); tree(c,0,1,0); c.restore()
        else: tree(c,g,leaf,dry)
    c.restore()
    c.set_line_width(12); c.set_source_rgba(.98,.94,.87,.28); c.arc(CX,CY,R+14,0,6.3); c.stroke()
    pr=0
    if S[1]<t: pr=d/365 if t<S[4] else 1
    if pr>0:
        c.set_source_rgb(*([v/255 for v in amber] if dry<.02 or t>S[4] else (.72,.74,.78))); c.set_line_cap(1); c.arc(CX,CY,R+14,-math.pi/2,-math.pi/2+2*math.pi*pr); c.stroke()
    a=1-ez((t-S[1]+.4)/.4) if t<S[1] else 0
    text(c,'ماذا لو تحسّنت',92,250,a); text(c,'1% فقط كل يوم؟',112,385,a,col=amber)
    a=win(t,S[1],S[2]); text(c,'خطوة صغيرة…',92,250,a); text(c,'تتكرّر كل يوم',92,385,a)
    a=win(t,S[2],S[3]); text(c,'بعد سنة واحدة',92,250,a); text(c,'لن تكون الشخص نفسه',80,390,a,col=amber)
    a=win(t,S[3],S[4]); text(c,'وإن تراجعت',92,250,a); text(c,'1% كل يوم؟',104,385,a,col=(190,198,210))
    a=ez((t-S[4])/.45); text(c,'لا تنتظر القفزة الكبيرة',82,255,a)
    text(c,'ابدأ بخطوة صغيرة اليوم',82,390,ez((t-S[4]-1)/.5),col=amber)
    if S[1]<=t<S[4]:
        a=win(t,S[1],S[3]) if t<S[3] else win(t,S[3],S[4]); col=amber if t<S[3] else (190,198,210)
        text(c,f'×{m:.2f}' if m<1 else f'×{m:.1f}',118,1300,a,col=col,rtl=False)
        if S[2]<t<S[3]: text(c,'1.01³⁶⁵ ≈ 37.8',52,1500,win(t,S[2],S[3]),w=600,rtl=False)
        elif t<S[2]: text(c,f'اليوم {d}',52,1500,win(t,S[1],S[2]),w=600)
        else:
            text(c,'0.99³⁶⁵ ≈ 0.03',52,1500,a,w=600,rtl=False)
    text(c,'Life Lens',84,1360,ez((t-S[4]-1.8)/.6),rtl=False)
    sf.flush(); return cv2.cvtColor(b,cv2.COLOR_BGRA2RGB)
if sys.argv[1]=='test':
    fs=[frame(x) for x in(3,8.5,11,15,20,25.5)]
    Image.fromarray(np.hstack([cv2.resize(f,(540,960),interpolation=3) for f in fs[:3]])).save('a.png')
    Image.fromarray(np.hstack([cv2.resize(f,(540,960),interpolation=3) for f in fs[3:]])).save('b.png')
else:
    sr=44100;n=int(T*sr);tt=np.arange(n)/sr;au=np.zeros(n)
    ch=[(220,261.6,329.6),(174.6,220,261.6),(130.8,196,329.6),(196,246.9,293.7)]
    for i in range(9):
        q=ch[i%4] if i<8 else ch[2]; st=i*3; x=tt-st; e=np.clip(x/1,0,1)*np.clip((4-x)/1,0,1)
        for f in q: au+=e*.05*(np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*f*1.003*tt)+.15*np.sin(4*np.pi*f*tt))
        for j in range(6):
            s=int((st+j*.5)*sr); 
            if s>=n: continue
            y=np.arange(min(n-s,int(1.6*sr)))/sr; f=q[(j*2)%3]*2
            au[s:s+len(y)]+=.09*np.minimum(y/.006,1)*np.exp(-3.5*y)*(np.sin(2*np.pi*f*y)+.25*np.sin(4*np.pi*f*y))
    au*=np.clip(tt/.5,0,1)*np.clip((T-tt)/1.8,0,1); au*=.6/abs(au).max()
    import wave; w=wave.open('m.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((au*32767).astype('<i2').tobytes()); w.close()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -i m.wav -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(T*F)): p.stdin.write(frame(i/F).tobytes())
    p.stdin.close(); assert p.wait()==0
    import os; os.rename('tmp.mp4','life-lens-01.mp4')
