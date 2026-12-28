from engine import *; import random
INK='241A1E'
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1e-3,math.hypot(dx,dy)); m=l1+l2-.5
    if d>m: b=(a[0]+dx/d*m,a[1]+dy/d*m); d=m; dx,dy=b[0]-a[0],b[1]-a[1]
    k=max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))); t=math.atan2(dy,dx)+bend*math.acos(k); return (a[0]+l1*math.cos(t),a[1]+l1*math.sin(t)),b
def limb(c,a,b,bend,w=19,L=88,shoe=None,hand=None):
    e,b=ik(a,b,L,L,bend); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*hx(INK)); c.set_line_width(w); c.move_to(*a); c.line_to(*e); c.line_to(*b); c.stroke(); c.set_source_rgba(1,.9,.85,.2); c.set_line_width(w*.26); c.move_to(a[0]-w*.2,a[1]); c.line_to(e[0]-w*.2,e[1]); c.line_to(b[0]-w*.2,b[1]); c.stroke()
    if hand: ell(c,b[0],b[1],16,16); fill(c,INK)
    if shoe: ell(c,b[0]+15,b[1]-4,34,17); fill(c,INK); ell(c,b[0]+15,b[1]-6,28,12); fill(c,shoe)
    return b
def out(c,col,w=8):
    c.set_source_rgb(*hx(col)); c.fill_preserve(); x0,y0,x1,y1=c.path_extents(); p=C.LinearGradient(x0,y0,x0+(x1-x0)*.9,y1)
    p.add_color_stop_rgba(0,1,1,1,.30); p.add_color_stop_rgba(.42,1,1,1,0); p.add_color_stop_rgba(.58,.16,.05,.22,0); p.add_color_stop_rgba(1,.16,.05,.22,.34); c.set_source(p); c.fill_preserve()
    c.set_line_join(1); c.set_source_rgb(*hx(INK)); c.set_line_width(w); c.stroke()
P={'nabil':dict(top='E8A33D',hat='fez',shoe='C2452D',skin='F9E2BE'),'zaki':dict(top='8A5BB5',hat='straw',shoe='2F8F83',skin='E9BD8E')}
def fig(c,who,x,y,s=1,face=1,hip=205,lf=(-34,0),rf=(34,0),lh=(-50,120),rh=(50,120),lean=0,tilt=0,mood='smile',t=0,look=0,hold=None):
    """x,y = ground point; feet from ground point; hands from the shoulder"""
    k=P[who]; br=math.sin(t*2.6+len(who)); hip+=2.5*br; lh=(lh[0],lh[1]+3*br); rh=(rh[0],rh[1]+3*br); tilt+=.025*math.sin(t*1.7+len(who)); c.save(); c.translate(x,y); c.save(); c.scale(s,s); [(ell(c,10,5,130-14*i,19-3*i),fill(c,'1A1030',.075)) for i in range(4)]; c.restore(); c.scale(s*face,s)
    hp=(0,-hip); sh=(hp[0]+165*math.sin(lean),hp[1]-165*math.cos(lean)); bd=-1
    limb(c,(hp[0]-8,hp[1]),lf,bd,20,112,k['shoe'])
    A=lambda h:(sh[0]+h[0],sh[1]+22+h[1])
    b1=limb(c,A((-6,0)),A(lh),1,18,86,None,1)
    limb(c,(hp[0]+8,hp[1]),rf,bd,20,112,k['shoe'])
    c.save(); c.translate(*hp); c.rotate(lean); c.move_to(-46,14); c.curve_to(-50,-70,-44,-140,-26,-172); c.line_to(26,-172); c.curve_to(44,-140,50,-70,46,14); c.close_path(); out(c,k['top'])
    c.set_source_rgba(*hx('FFF3D6'),.85); c.set_line_width(6)
    if who=='nabil': c.move_to(0,-165); c.line_to(0,8); c.stroke()
    else:
        for q in(-120,-80,-40): c.move_to(-44,q); c.line_to(44,q); c.stroke()
    c.restore()
    c.save(); c.translate(sh[0]+14*math.sin(lean),sh[1]-88); c.rotate(tilt+lean*.5); ell(c,0,0,92,86); out(c,k['skin'],9); ell(c,-34,-30,30,20); fill(c,'FFFFFF',.35)
    lx=16+look*20
    def eye(q,h=17): ell(c,lx+q*30,-8,10,h); fill(c,INK); ell(c,lx+q*30+3,-13,3.5,4); fill(c,'FFFFFF')
    def arc(x,y,w,h,lw=7): c.move_to(x-w,y); c.curve_to(x-w*.4,y+h,x+w*.4,y+h,x+w,y); c.set_source_rgb(*hx(INK)); c.set_line_cap(1); c.set_line_width(lw); c.stroke()
    def brow(q,a,b): c.move_to(lx+q*30-15,a if q<0 else b); c.line_to(lx+q*30+15,b if q<0 else a); c.set_source_rgb(*hx(INK)); c.set_line_width(7); c.stroke()
    bl=(t*.37+len(who)*.2)%1>.95
    if mood in('smile','calm','sad','shame','kind'):
        for q in(-1,1):
            if bl or mood=='calm': arc(lx+q*30,-6,12,9)
            else: eye(q,17 if mood!='shame' else 11)
        if mood in('smile','kind','calm'): arc(lx,28,24,20)
        else: arc(lx,42,18,-14); [brow(q,-34,-46) for q in(-1,1)]
        if mood=='kind': [ (ell(c,lx+q*52,20,14,8),fill(c,'EE7F6A',.5)) for q in(-1,1)]
    elif mood=='laugh':
        for q in(-1,1): arc(lx+q*30,-4,14,-16)
        o=.75+.25*math.sin(t*22); c.move_to(lx-34,20); c.curve_to(lx-30,20+58*o,lx+30,20+58*o,lx+34,20); c.close_path(); out(c,'8E2430',6); ell(c,lx,20+34*o,15,8); fill(c,'F08A7A')
    elif mood=='hot':
        for q in(-1,1): ell(c,lx+q*30,-6,12,8); fill(c,INK); brow(q,-26,-38)
        ell(c,lx,34,20,15); out(c,'8E2430',6); rr(c,lx-10,36,20,32+4*math.sin(t*8),10); out(c,'F08A7A',5)
        for i in range(4):
            z=(t*.8+i*.27)%1; ell(c,-74+i*48,-40+100*z,7,11); fill(c,'63BDEB',1-z*.6)
    if k['hat']=='fez': c.move_to(-46,-66); c.line_to(-34,-134); c.line_to(34,-134); c.line_to(46,-66); c.curve_to(20,-80,-20,-80,-46,-66); out(c,'C2452D',8); c.move_to(0,-134); c.line_to(-30-6*math.sin(t*4),-120); c.line_to(-40-9*math.sin(t*4),-88); c.set_source_rgb(*hx(INK)); c.set_line_width(5); c.stroke()
    else: ell(c,0,-60,122,22); out(c,'EBCB7A',8); c.move_to(-54,-64); c.curve_to(-50,-142,50,-142,54,-64); c.close_path(); out(c,'EBCB7A',8); c.move_to(-54,-74); c.line_to(54,-74); c.set_source_rgb(*hx('2F8F83')); c.set_line_width(13); c.stroke()
    c.restore()
    h2=A(rh); 
    if hold: e,h3=ik(A((6,0)),h2,86,86,1); c.save(); c.translate(*h3); hold(c); c.restore()
    limb(c,A((6,0)),h2,1,18,86,None,1); c.restore()
def can(pour=0):
    def f(c):
        c.rotate(.55*pour); rr(c,-10,-6,92,70,10); out(c,'4C8FB8',7); c.move_to(80,30); c.line_to(138,-14); c.set_source_rgb(*hx(INK)); c.set_line_width(20); c.stroke(); c.move_to(80,30); c.line_to(138,-14); c.set_source_rgb(*hx('4C8FB8')); c.set_line_width(9); c.stroke()
    return f
def glass(c): rr(c,-15,-46,34,46,6); out(c,'E3F2D0',6); c.rectangle(-9,-30,22,24); fill(c,'B7862E'); ell(c,2,-36,12,6); fill(c,'4E9A4A')
def pot(c): c.move_to(-34,-8); c.line_to(34,-8); c.line_to(24,46); c.line_to(-24,46); c.close_path(); out(c,'C8693B',7); sprout(c,0,-8,.8)
def drops(c,x,y,t,n=12):
    for i in range(n): z=(t*2.2+i/n)%1; ell(c,x+22*z+9*math.sin(i*7),y+150*z,5,10); fill(c,'63BDEB',.95)
def sprout(c,x,y,g):
    c.save(); c.translate(x,y); c.scale(g,g); c.set_source_rgb(*hx('3F7D3A')); c.set_line_cap(1); c.set_line_width(13); c.move_to(0,0); c.curve_to(6,-30,-6,-60,0,-92); c.stroke()
    for q,h in((-1,-60),(1,-80)): c.save(); c.translate(0,h); c.rotate(q*.55); ell(c,q*36,-8,36,17); out(c,'6DBE4F',6); c.restore()
    c.restore()
LEAF=dict(g=('3F8E45','4FA64E','6CC25F','B6E78E'),o=('B5562A','D9772E','EDA03C','FBD27A'))
def tree(c,x,y,g,t,dry=0,pal='g',fruit=1):
    K=LEAF[pal]; o=9/g**.5; c.save(); c.translate(x,y); c.scale(g,g); c.move_to(-74,8); c.curve_to(-26,-40,-30,-300,-46,-420); c.line_to(46,-420); c.curve_to(28,-300,20,-50,84,8); c.curve_to(40,-4,-30,-4,-74,8); c.close_path(); out(c,'8A5A38',o)
    for i in range(5): c.move_to(-18+9*i,-40-20*i); c.curve_to(-22+9*i,-120,-14+9*i,-190,-20+9*i,-260+12*i); c.set_source_rgba(.22,.12,.08,.35); c.set_line_width(5); c.stroke()
    for a,b in((-46,-560),(120,-540)): c.move_to(0,-360); c.line_to(a,b); c.set_source_rgb(*hx('8A5A38')); c.set_line_width(34); c.stroke()
    B=[(-215,-550,140),(215,-550,140),(-300,-600,95),(300,-610,95),(-125,-690,160),(130,-700,160),(0,-800,145),(0,-570,180)]
    w=lambda i:9*math.sin(t*1.5+i*.8)
    def blob(i,a,b,q,e):
        c.new_sub_path()
        for n in range(37): an=n*math.pi/18; R=(q+e)*(1+.045*math.sin(an*9+i)); (c.line_to if n else c.move_to)(a+w(i)+R*math.cos(an),b+R*math.sin(an))
        c.close_path()
    for i,(a,b,q) in enumerate(B): blob(i,a,b,q,o); fill(c,INK)
    for i,(a,b,q) in enumerate(B): blob(i,a,b,q,0); fill(c,K[0])
    for i,(a,b,q) in enumerate(B): blob(i,a-q*.10,b-q*.12,q*.84,0); fill(c,K[1])
    for i,(a,b,q) in enumerate(B): blob(i,a-q*.2,b-q*.26,q*.56,0); fill(c,K[2],.9)
    for i,(a,b,q) in enumerate(B):
        for n in range(5): an=2.6+n*.45; c.save(); c.translate(a+w(i)+q*.5*math.cos(an)-q*.12,b+q*.5*math.sin(an)-q*.2); c.rotate(an); ell(c,0,0,q*.11,q*.05); fill(c,K[3],.85); c.restore()
    if fruit:
        for i in range(11): a,b=-280+i*56,-610-120*math.sin(i*2.1); ell(c,a+w(i),b,17,17); out(c,'F58A2A',5/g**.5)
    c.restore()
def sky(c,a,b): vgrad(c,a,b,0,1500)
def sun(c,x,y,r,t,h='FFD24A',rays=1):
    c.save(); c.translate(x,y); c.rotate(t*.05)
    for i in range(9):
        c.rotate(math.pi*2/9); p=C.LinearGradient(0,0,r*9,0); p.add_color_stop_rgba(0,1,.96,.7,.17); p.add_color_stop_rgba(1,1,.96,.7,0); c.set_source(p); c.move_to(0,0); c.line_to(r*9,-r*1.1); c.line_to(r*9,r*1.1); c.close_path(); c.fill()
    c.restore()
    glow(c,x,y,r*3.4,h,.55); c.save(); c.translate(x,y); c.rotate(t*.25)
    for i in range(12*rays): c.rotate(math.pi/6); c.move_to(r*1.18,-14); c.line_to(r*1.55,0); c.line_to(r*1.18,14); c.close_path(); fill(c,h)
    c.restore(); p=C.RadialGradient(x-r*.3,y-r*.35,0,x,y,r); p.add_color_stop_rgb(0,1,.97,.72); p.add_color_stop_rgb(1,*hx(h)); ell(c,x,y,r,r); c.set_source(p); c.fill_preserve(); c.set_source_rgb(*hx('E08A2E')); c.set_line_width(8); c.stroke()
def cloud(c,x,y,s,h='FFFFFF'):
    for a,b,q in((-60,14,46),(0,-6,62),(66,14,48),(10,30,56)): ell(c,x+a*s,y+b*s,q*s,q*s); fill(c,'8FB4CF',.55)
    for a,b,r in((-60,0,46),(0,-24,62),(66,0,48),(10,14,56)): ell(c,x+a*s,y+b*s,r*s,r*s); fill(c,h,.95)
def hills(c,far='A9D27E'):
    for yy,am,col,al in((1190,70,'7FA8C9',.55),(1245,48,far,.75)):
        c.move_to(-60,1500); [c.line_to(x,yy-am*math.sin(x*.0052+yy)-am*.4*math.sin(x*.013+yy*.7)) for x in range(-60,1160,24)]; c.line_to(1160,1500); c.close_path(); fill(c,col,al)
def land(c,g,far,line,t=0):
    c.move_to(-50,1330); c.curve_to(200,1220,420,1300,600,1260); c.curve_to(820,1200,980,1290,1140,1250); c.line_to(1140,2000); c.line_to(-50,2000); fill(c,far)
    p=C.LinearGradient(0,1395,0,1920); R=hx(g); p.add_color_stop_rgb(0,*[min(1,v*1.1+.03) for v in R]); p.add_color_stop_rgb(1,*[v*.74 for v in R])
    c.move_to(-60,1405); [c.line_to(x,1402+7*math.sin(x*.011)) for x in range(-60,1180,30)]; c.line_to(1160,2100); c.line_to(-60,2100); c.close_path(); c.set_source(p); c.fill()
def houses(c):
    hills(c)
    for x,w,h,col in((60,150,180,'E9C9A0'),(200,120,130,'D9A06E'),(830,170,170,'E9C9A0'),(980,140,220,'CF8A5C')):
        c.rectangle(x,1330-h,w,h+80); out(c,col,6); rr(c,x+w/2-18,1330-h+40,36,50,18); fill(c,'5A3A34')
def grass(c,col,t=0,fl=1):
    q=random.Random(3)
    for i in range(80):
        y=1425+(i/80)**1.3*480; x=q.randint(-20,1100); k=.5+(y-1425)/420; w=5*math.sin(t*1.8+x*.02)*k
        for a in(-9,0,9): c.move_to(x+a*.5*k,y); c.curve_to(x+a*.6*k,y-14*k,x+a*k+w*.5,y-22*k,x+a*1.5*k+w,y-32*k)
        c.set_source_rgb(*[v*(1.12-.3*(i%3)/2) for v in hx(col)]); c.set_line_cap(1); c.set_line_width(3+2.4*k); c.stroke()
        if fl and i%5==0:
            for b in range(5): ell(c,x+w+8*k*math.cos(b*1.257),y-40*k+8*k*math.sin(b*1.257),6*k,6*k); fill(c,('FFFFFF','FFD6E8','FFF0A6')[i%3])
            ell(c,x+w,y-40*k,4.5*k,4.5*k); fill(c,'F2A93B')
def cracks(c,a):
    r=random.Random(8); c.set_source_rgba(*hx('8A4B26'),a); c.set_line_width(6)
    for i in range(26):
        x,y=r.randint(-20,1080),r.randint(1430,1900); c.move_to(x,y)
        for j in range(3): x+=r.randint(18,70); y+=r.randint(-34,34); c.line_to(x,y)
        c.stroke()
walk=lambda t,v=8:dict(lf=(46*math.sin(t*v),-max(0,26*math.cos(t*v))),rf=(-46*math.sin(t*v),-max(0,-26*math.cos(t*v))))
GY=1580
# sounds
class Fx(Mix):
    def pluck(s,t,f,v=.2,d=1.1):
        n=int(SR/f); rng=np.random.default_rng(int(f)); b=rng.uniform(-1,1,n); b=np.convolve(np.r_[b,b[:3]],np.ones(4)/4,'valid')[:n]; N=int(d*SR); o=np.empty(N); 
        for i in range(0,N,n): q=min(n,N-i); o[i:i+q]=b[:q]; b=.992*.5*(b+np.roll(b,1))
        s.add(t,v*o*np.minimum(1,(N-np.arange(N))/2000))
    def noise(s,t,d,lo,hi,v,am=0):
        N=int(d*SR); z=np.fft.rfft(np.random.default_rng(int(t*50)).normal(size=N)); f=np.fft.rfftfreq(N,1/SR); z[(f<lo)|(f>hi)]=0; y=np.fft.irfft(z,N); y/=y.std()+1e-9; x=np.arange(N)/SR
        if am: y*=.6+.4*np.sin(2*np.pi*am*x)
        s.add(t,v*y*np.minimum(1,x/min(.3,d/4))*np.minimum(1,(d-x)/min(.4,d/3)))
    def step(s,t): s.noise(t,.07,120,900,.12)
    def pop(s,t,f=500,v=.25):
        x=np.arange(int(.14*SR))/SR; s.add(t,v*np.sin(2*np.pi*(f*x+f*4*x*x))*np.exp(-22*x)*np.minimum(1,x/.003))
    def laugh(s,t,n=7,f=300,v=.2):
        for i in range(n):
            x=np.arange(int(.115*SR))/SR; g=f*(1.18-.05*i)*(1-.9*x); ph=2*np.pi*np.cumsum(g)/SR; y=sum(np.sin(k*ph)*np.exp(-((k*f-850)/520)**2) for k in range(1,9)); y+=.12*np.random.default_rng(i).normal(size=len(x)); s.add(t+i*.17,v*y*np.sin(np.pi*x/.115)**.7)
    def bird(s,t):
        for i in range(3): x=np.arange(int(.09*SR))/SR; s.add(t+i*.13,.05*np.sin(2*np.pi*(2700*x+300*np.sin(2*np.pi*22*x)/22))*np.sin(np.pi*x/.09))
    def rise(s,t,d,a,b,v=.1): x=np.arange(int(d*SR))/SR; s.add(t,v*np.sin(2*np.pi*(a*x+(b-a)*x*x/(2*d)))*np.sin(np.pi*x/d))
    def chime(s,t):
        for i,f in enumerate((1047,1319,1568,2093)): x=np.arange(int(1.2*SR))/SR; s.add(t+i*.08,.07*np.sin(2*np.pi*f*x)*np.exp(-4*x))

def fall(c,t,cols,n=26,v=150,sz=13):
    q=random.Random(11)
    for i in range(n): x0,ph=q.randint(0,1080),q.random()*2000; y=(ph+t*v*(.7+q.random()*.6))%2000-40; x=(x0+60*math.sin(t*1.3+i)-t*40)%1140-30; c.save(); c.translate(x,y); c.rotate(t*2+i); c.scale(1,.35+.65*abs(math.sin(t*2.3+i))); ell(c,0,0,sz,sz*.55); fill(c,cols[i%len(cols)],.92); c.restore()
def rain(c,t,n=110):
    q=random.Random(5); c.set_line_cap(1)
    for i in range(n): x0,ph,z=q.randint(-100,1200),q.random()*2000,.5+q.random()*.7; y=(ph+t*1900*z)%2050-60; x=x0-y*.12; c.move_to(x,y); c.line_to(x-7*z,y+58*z); c.set_source_rgba(.8,.92,1,.5*z); c.set_line_width(4*z); c.stroke()
    for i in range(16): z=(t*2.4+i*.37)%1; x,y=q.randint(0,1080),q.randint(1450,1880); ell(c,x,y,30*z,8*z); c.set_source_rgba(.85,.95,1,.7*(1-z)); c.set_line_width(4); c.stroke()
def butterfly(c,x,y,t,col):
    f=abs(math.sin(t*13)); c.save(); c.translate(x+70*math.sin(t*.9),y+34*math.sin(t*1.7)); c.rotate(.25*math.sin(t))
    for q in(-1,1): c.save(); c.scale(q*(.25+.75*f),1); ell(c,17,-9,17,14); out(c,col,4); ell(c,13,11,12,10); out(c,col,4); c.restore()
    ell(c,0,0,4,15); fill(c,INK); c.restore()
def vign(c,a=.26):
    p=C.RadialGradient(540,960,620,540,960,1250); p.add_color_stop_rgba(0,.05,.02,.12,0); p.add_color_stop_rgba(1,.05,.02,.12,a); c.set_source(p); c.paint()
def hd(SH,audio,out_,only=None,fps=60,X=.32):
    st=[0]
    for d,_ in SH: st.append(st[-1]+d)
    T=st[-1]; nz=np.random.default_rng(2).integers(0,3,(H,W,1),dtype=np.uint8).repeat(3,2)
    def shot(i,u):
        b=np.zeros((H,W,4),np.uint8); sf=C.ImageSurface.create_for_data(memoryview(b).cast('B'),C.FORMAT_ARGB32,W,H); c=C.Context(sf); c.save(); SH[i][1](c,u,SH[i][0]); c.restore(); c.identity_matrix(); vign(c); sf.flush(); return cv2.cvtColor(b,cv2.COLOR_BGRA2RGB)
    def fr(t):
        i=max(j for j in range(len(SH)) if st[j]<=t+1e-6); u=t-st[i]; f=shot(i,u)
        if i and u<X: k=ez(u/X); f=cv2.addWeighted(shot(i-1,u+SH[i-1][0]),1-k,f,k,0)
        if t>T-.4: f=cv2.convertScaleAbs(f,alpha=max(0,(T-t)/.4))
        return cv2.add(f,nz)
    if only:
        im=[cv2.resize(fr(t),(432,768),interpolation=3) for t in only]; rows=[np.hstack(im[i:i+4]) for i in range(0,len(im),4)]; Image.fromarray(np.vstack(rows)).resize((1296,576*len(rows))).save(out_); return
    au=audio(T,st); w=wave.open('a.wav','wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes((au*32767).astype('<i2').tobytes()); w.close()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {fps} -i - -i a.wav -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(round(T*fps)): p.stdin.write(fr(i/fps).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename('tmp.mp4',out_)
# ---- natural motion helpers (u = seconds since the move starts, d = its length)
def ein(u,d): k=cl(u/d); return k*k*k                       # speeds up: falling, starting to run
def eout(u,d): k=1-cl(u/d); return 1-k*k*k                  # slows down: arriving, reaching
def back(u,d,s=1.7): k=cl(u/d)-1; return k*k*((s+1)*k+s)+1  # goes a little past the end, then settles
def spring(u,d,n=2.5): k=cl(u/d); return 1 if k>=1 else 1-math.exp(-5*k)*math.cos(2*math.pi*n*k)
def bounce(u,d):
    k=cl(u/d)
    for a,b in((1/2.75,0),(2/2.75,1.5),(2.5/2.75,2.25),(1.01,2.625)):
        if k<a: k-=b/2.75; return 7.5625*k*k+(0,.75,.9375,.984375)[(0,1.5,2.25,2.625).index(b)]
    return 1
def antic(u,d,a=.18): k=cl(u/d); return -a*math.sin(math.pi*k/.3) if k<.3 else back(k-.3,.7)  # small move the other way first
def jump(u,d,h):
    """returns (height above ground, hip change): crouch, leap, land heavy, recover"""
    k=cl(u/d)
    if k<.2: return 0,-55*ez(k/.2)
    if k<.75: q=(k-.2)/.55; return h*4*q*(1-q),18*math.sin(math.pi*q)
    return 0,-48*math.sin(math.pi*(k-.75)/.25)
def lag(f,u,s=.08): return f(max(0,u-s))                    # hands and head follow the body a moment later
def cam(c,u,d,z0=1,z1=1.12,x=540,y=1350): z=z0+(z1-z0)*ez(u/d); c.translate(x,y); c.scale(z,z); c.translate(-x,-y)
def shake(c,u,a=16): e=a*math.exp(-6*u) if u>=0 else 0; c.translate(e*math.sin(u*70),e*math.cos(u*55))
