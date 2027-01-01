"""Third style: painted, hand-drawn film look (from the user's example, 1 January 2027). Muted cold colours, mist, paper grain, thin ink lines,
real human proportions, ONE strong accent colour, wide shots against close-ups of face and hands, no text until the end. Import after stick.py."""
from stick import *
import cairocffi as C, numpy as np, cv2
LN='15171D'; on12=lambda u:math.floor(u*12)/12       # people move on twos like drawn film: use on12(u) for figures, u for the camera
_cache={}
def once(key,f):
    if key not in _cache: _cache[key]=f()
    return _cache[key]
def fbm(w,h,seed,base=4,oct_=5,sx=1.0):
    r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32); amp=1
    for o in range(oct_): n=base*2**o; a+=amp*cv2.resize(r.random((max(2,int(n*h/w)+2),max(2,int(n/sx)+2)),np.float32),(w,h),interpolation=cv2.INTER_CUBIC); amp*=.55
    a-=a.min(); return a/a.max()
def surf(rgb,alpha=None):
    h,w=rgb.shape[:2]; o=np.zeros((h,w,4),np.uint8); al=np.ones((h,w),np.float32) if alpha is None else np.clip(alpha,0,1)
    for i in range(3): o[...,i]=np.clip(rgb[...,2-i]*al,0,1)*255
    o[...,3]=al*255; return C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_ARGB32,w,h)
def put(c,s,x,y,z=1,a=1): c.save(); c.translate(x,y); c.scale(z,z); c.set_source_surface(s,0,0); c.get_source().set_filter(C.FILTER_BILINEAR); c.paint_with_alpha(a); c.restore()
def psky(c,t,lo,hi,seed=1,sp=6,y0=-200,contrast=1.0):
    """painted cloudy sky; lo / hi = dark and light colour"""
    def mk():
        a=fbm(700,800,seed,3,6,1.6); a=np.clip((a-.5)*contrast+.5,0,1); g=np.linspace(-.16,.24,800,dtype=np.float32)[:,None]; a=np.clip(a*.95+g,0,1)[...,None]; d=fbm(700,800,seed+9,60,2)[...,None]; return surf(np.array(hx(lo))*(1-a)+np.array(hx(hi))*a+(d-.5)*.045)
    s=once(('sky',lo,hi,seed,contrast),mk); put(c,s,-360-sp*(t%60),y0-60,2.75)
def mist(c,t,y,h=520,col='E8EEF0',a=.7,seed=3,sp=26):
    def mk(): n=fbm(900,300,seed,4,5,2.2); e=np.clip(np.sin(np.linspace(0,np.pi,300,dtype=np.float32)),0,1)[:,None]**1.3; ex=np.minimum(1,np.minimum(np.arange(900),899-np.arange(900))/140.)[None,:].astype(np.float32); return surf(np.ones((300,900,3),np.float32)*np.array(hx(col),np.float32),np.clip((n-.28)*1.7,0,1)*e*ex)
    s=once(('mist',col,seed),mk); z=h/300; w=900*z*1.5
    for i in(0,1): x=-400+((t*sp+i*w*.78)%(w*1.56))-w*.5; c.save(); c.translate(x,y); c.scale(1.5,1); put(c,s,0,0,z,a); c.restore()
def grain(c,t,a=.10):
    def mk(): r=np.random.default_rng(5); n=cv2.GaussianBlur(r.normal(size=(1920,1080)).astype(np.float32),(0,0),1.1); n/=n.std(); f=fbm(1080,1920,77,90,2)-.5; v=n*.35+f*1.4; return surf((v>0)[...,None].astype(np.float32)*np.ones(3,np.float32),np.clip(np.abs(v),0,1)*.55)
    c.save(); c.identity_matrix(); put(c,once('grain',mk),0,0,1,a); c.restore()
def grade(c,col,a): c.save(); c.identity_matrix(); tint(c,col,a); c.restore()
def _blade(c,x,y,h,w,b): c.move_to(x-w,y); c.curve_to(x-w*.4+b*.3,y-h*.5,x+b*.7,y-h*.8,x+b,y-h); c.curve_to(x+b*.5+w*.5,y-h*.6,x+w*.7,y-h*.3,x+w,y); c.close_path()
def meadow(c,key,top,col,t=0,x0=-400,x1=1500,depth=700,n=5200,hgt=30,snow_=0):
    """grass ground below the curve top(x); thousands of painted blades, kept as a picture"""
    def mk():
        s=C.ImageSurface(C.FORMAT_ARGB32,x1-x0,2600); k=C.Context(s); k.translate(-x0,0); k.move_to(x0,top(x0)); [k.line_to(x,top(x)) for x in range(x0,x1+20,18)]; k.line_to(x1,2600); k.line_to(x0,2600); k.close_path(); p=C.LinearGradient(0,top(540)-60,0,top(540)+depth); A=mix(col,'FFFFFF',.18+.3*snow_); p.add_color_stop_rgb(0,*hx(A)); p.add_color_stop_rgb(1,*hx(mix(col,'12161C',.45-.25*snow_))); k.set_source(p); k.fill()
        r=random.Random(hash(key)%999)
        for i in range(n):
            q=(i/n)**1.25; x=r.uniform(x0,x1); y=top(x)+q*depth+r.uniform(-4,10); z=.45+1.25*q; cc=mix(mix(col,'FFFFFF',.35*r.random()+.25*snow_*r.random()),'12161C',r.random()*.62*(1-.5*snow_)); _blade(k,x,y,hgt*z*r.uniform(.5,1.3),1.5*z,r.uniform(-4,15)*z); fill(k,cc,.85)
        return s
    put(c,once(('meadow',key),mk),x0,0)
def tufts(c,t,top,col,n=70,seed=5,x0=-100,x1=1180,dy=0,hgt=48):
    r=random.Random(seed)
    for i in range(n): x=r.uniform(x0,x1); y=top(x)+dy+r.uniform(0,26); [(_blade(c,x+j*5,y,hgt*r.uniform(.5,1.2),2.4,10+9*math.sin(t*2.6+x*.01+j)+j*4),fill(c,mix(col,'12161C',r.random()*.6))) for j in range(3)]
def rockface(c,key,pts,col,seed=2):
    """cliff wall: closed outline pts, painted stone with cracks"""
    def mk():
        xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; X,Yy=min(xs)-10,min(ys)-10; w,h=int(max(xs)-X+20),int(max(ys)-Yy+20); s=C.ImageSurface(C.FORMAT_ARGB32,w,h); k=C.Context(s); k.translate(-X,-Yy); k.move_to(*pts[0]); [k.line_to(*p) for p in pts[1:]]; k.close_path(); k.clip()
        f=fbm(max(8,w//3),max(8,h//3),seed,7,5,.8)[...,None]; A,B=np.array(hx(mix(col,'0C1016',.55))),np.array(hx(mix(col,'FFFFFF',.22))); k.save(); k.translate(X,Yy); put(k,surf(A*(1-f)+B*f),0,0,3.1); k.restore(); r=random.Random(seed)
        for i in range(int(w*h/5200)):
            x,y=r.uniform(X,X+w),r.uniform(Yy,Yy+h); k.move_to(x,y)
            for j in range(r.randint(2,4)): x+=r.uniform(-24,24); y+=r.uniform(10,46); k.line_to(x,y)
            k.set_source_rgba(*hx('0C1016' if i%4 else 'E6ECEE'),.42 if i%4 else .2); k.set_line_width(r.uniform(1.2,4)); k.set_line_join(1); k.stroke()
        return s,X,Yy
    s,X,Yy=once(('rock',key),mk); put(c,s,X,Yy)
def shape(c,f,col,lw=3.2,sh=None,tex=0):
    """f(c) makes a closed path: flat colour, thin ink line; sh(c) = path of the shadow inside it"""
    f(c); c.set_source_rgb(*hx(col)); c.fill_preserve()
    if lw>=5 or tex:
        def mk(): v=fbm(700,700,31,5,6,1.3)-.5; n=fbm(700,700,32,70,2)-.5; v=v*1.5+n*.5; return surf((v>0)[...,None].astype(np.float32)*np.array([1,.97,.9],np.float32),np.clip(np.abs(v),0,1)*.55)
        x0,y0,x1,y1=c.path_extents(); c.save(); c.clip(); z=max(x1-x0,y1-y0,200)/690; put(c,once('wash',mk),x0,y0,z,tex or .62); c.restore(); f(c)
    if sh: c.save(); c.clip(); sh(c); fill(c,'0E1220',.30); c.restore(); f(c)
    c.set_source_rgb(*hx(LN)); c.set_line_width(lw); c.set_line_join(1); c.set_line_cap(1); c.stroke()
def line(c,pts,lw=3,col=LN,a=1): c.move_to(*pts[0]); (c.curve_to(*pts[1],*pts[2],*pts[3]) if len(pts)==4 else [c.line_to(*p) for p in pts[1:]]); c.set_source_rgba(*hx(col),a); c.set_line_width(lw); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def taper(c,p,ws,col,lw=3.2,shade=1):
    """limb along points p with half widths ws: sleeves, legs, fingers"""
    L_,R=[],[]
    for i,q in enumerate(p): a=p[max(0,i-1)]; b=p[min(len(p)-1,i+1)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/d,(b[0]-a[0])/d; L_.append((q[0]+nx*ws[i],q[1]+ny*ws[i])); R.append((q[0]-nx*ws[i],q[1]-ny*ws[i]))
    P_=L_+R[::-1]
    def f(c): c.new_path(); n=len(P_); c.move_to((P_[-1][0]+P_[0][0])/2,(P_[-1][1]+P_[0][1])/2); [c.curve_to(*_q(P_[i-1] if i else P_[-1],P_[i],P_[(i+1)%n])) for i in range(n)]; c.close_path()
    def _q(a,b,d): m=((b[0]+d[0])/2,(b[1]+d[1])/2); s=((a[0]+b[0])/2,(a[1]+b[1])/2); return (s[0]+(b[0]-s[0])*.75,s[1]+(b[1]-s[1])*.75,m[0]+(b[0]-m[0])*.75,m[1]+(b[1]-m[1])*.75,*m)
    shape(c,f,col,lw,(lambda c:(c.move_to(*R[0]),[c.line_to(*q) for q in R[1:]],[c.line_to(*q) for q in p[::-1]],c.close_path())) if shade else None)
# people of this style
WHO={'aya':dict(skin='D9B49A',hair='191620',coat='93392E',legs='2C2A33',boot='3A2A24',hl=1.0),'ilo':dict(skin='C99C7E',hair='2A1D18',coat='2F4A66',legs='33302E',boot='2A2220',hl=.25)}
def lock(c,p,w,col,sh=.0):
    """one tapering lock of hair along 4 bezier points"""
    q=[]; 
    for i in range(7): z=i/6; a=(1-z)**3; b_=3*z*(1-z)**2; d=3*z*z*(1-z); e=z**3; q.append((a*p[0][0]+b_*p[1][0]+d*p[2][0]+e*p[3][0],a*p[0][1]+b_*p[1][1]+d*p[2][1]+e*p[3][1]))
    L_,R=[],[]
    for i,x in enumerate(q): a=q[max(0,i-1)]; b=q[min(6,i+1)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; ww=w*(1-i/6)**.8*(.55+.45*min(1,i/1.5)); L_.append((x[0]-(b[1]-a[1])/d*ww,x[1]+(b[0]-a[0])/d*ww)); R.append((x[0]+(b[1]-a[1])/d*ww,x[1]-(b[0]-a[0])/d*ww))
    c.move_to(*L_[0]); [c.line_to(*z) for z in L_[1:]+R[::-1]]; c.close_path(); fill(c,col)
def hair(c,k,t,wind=1,front=1,long_=1.0,grey=0):
    """blowing hair around a head of height 200 (origin = head centre, facing right)"""
    col=k['hair']; w=lambda i,a=1:a*wind*(13*math.sin(t*3.1+i*.9)+6*math.sin(t*5.3+i*1.7))
    if not front and not long_: return
    if not front:
        ln=150*long_
        def f(c):
            c.move_to(20,-104); c.curve_to(-60,-132,-118,-80,-108,0); c.curve_to(-112-40*wind,40*long_+10,-120-.7*ln*wind+w(1),40+.45*ln,-100-ln*wind+w(2),60+ln*(1-.55*wind)+w(3)); c.curve_to(-80-.5*ln*wind,70+.7*ln*(1-.5*wind),-60-.3*ln*wind+w(4),60+.9*ln*(1-.5*wind),-46-.2*ln*wind+w(5),70+ln*(1-.5*wind)); c.curve_to(-20,90,-16,60,-6,20); c.close_path()
        shape(c,f,col); 
        for i in range(7): a=i/6; line(c,[(-70+40*a,-60+20*a),(-110+30*a,10),(-120-.5*ln*wind+40*a+w(i),30+.5*ln),(-96-ln*wind*(.95-.5*a)+w(i+2),62+ln*(1-.55*wind)+14*math.sin(i*2)+w(i))],2.2,mix(col,'8A90A8',.28),.8)
        for i in range(5): line(c,[(-104,-10+14*i),(-140-20*wind,0+14*i+w(i)),(-150-.6*ln*wind,20+.4*ln+w(i+1)),(-130-1.15*ln*wind+10*i+w(i+3),40+.7*ln+20*i*(1-wind)+w(i))],2.6)
    else:
        def f(c): c.move_to(66,-52); c.curve_to(74,-100,30,-124,-20,-118); c.curve_to(-84,-116,-116,-64,-104,0); c.curve_to(-100,26,-84,40,-62,44); c.curve_to(-50,26,-44,6,-40,-14); c.curve_to(-30,-8,-20,-20,-16,-40); c.curve_to(0,-30+w(1,.3),14,-46,20,-62); c.curve_to(30,-46+w(2,.3),46,-44+w(2,.4),56,-34+w(3,.5)); c.curve_to(54,-48,58,-50,66,-52); c.close_path()
        shape(c,f,col)
        for i in range(8): a=i/7; line(c,[(44-70*a,-104+4*a),(20-80*a,-96+20*a),(-10-76*a,-70+40*a),(6-70*a+w(i,.25),-52+62*a)],2,mix(col,'8A90A8',.28),.75)
        for i,(x,y,x1,y1,x2,y2,x3,y3,ww) in enumerate(((30,-104,64,-100,74,-70,66,-36,15),(14,-100,48,-92,54,-62,44,-30,15),(-6,-92,24,-84,32,-54,20,-20,14),(-24,-80,0,-70,8,-40,-4,-6,13),(36,-108,76,-112,90,-84,84,-58,8),(0,-112,-20,-136,-50,-142,-84,-132,13),(-40,-104,-72,-122,-100,-118,-128,-96,14),(-70,-84,-106,-92,-128,-74,-146,-46,14),(-84,-50,-118,-46,-134,-22,-142,10,14),(-80,-14,-106,0,-114,24,-116,54,13),(-58,10,-74,30,-72,50,-80,78,12),(-30,-10,-38,14,-32,34,-40,60,9),(20,-116,30,-134,18,-148,-6,-152,8))): d=w(i,.5)*(.5 if x3>0 else 1)-(10*wind if x3<0 else 0); [lock(c,[(x+j*5,y+j*4),(x1+d*.2+j*7,y1+j*8),(x+.82*(x2-x)+d*.6+j*9,y+.82*(y2-y)+d*.1+j*9),(x+.78*(x3-x)+d+j*10,y+.78*(y3-y)+d*.25+j*(8 if x3<0 else -6))],ww*(.62-.16*j),col if (i+j)%3 else mix(col,'5A6078',.14)) for j in(0,1)]
        for i,(x,y,dx,dy) in enumerate(((60,-60,26,34),(40,-96,30,10),(30,-60,20,46),(0,-116,-30,-16),(-50,-108,-44,-4))): line(c,[(x,y),(x+dx*.4,y+dy*.2),(x+dx*.9+w(i,.5)*.4,y+dy*.6),(x+dx*.9+w(i,.6)-10*wind,y+dy)],2.8)
def head(c,who,x,y,s,t,f=1,eye=1,look=(0,0),brow=0,mouth=0,tilt=0,wind=1,tear=0,blush=0,cheek=0,hood=None,long_=None,smile=0):
    """profile head, 200 units high at s=1; eye 1 open .. 0 closed; brow >0 sad, <0 firm; smile 0..1; tear 0..1"""
    k=WHO[who]; c.save(); c.translate(x,y); c.scale(f*s,s); c.rotate(tilt); ll=k['hl'] if long_ is None else long_; hair(c,k,t,wind,0,ll)
    shape(c,lambda c:(c.move_to(-44,40),c.curve_to(-40,100,-50,140,-64,178),c.line_to(44,178),c.curve_to(30,150,26,120,30,96),c.close_path()),k['skin'],3.2,lambda c:(c.move_to(-70,60),c.curve_to(0,112,30,112,60,96),c.line_to(36,190),c.line_to(-80,190),c.close_path()))
    m=mouth
    def fp(c):
        c.move_to(20,-92); c.curve_to(58,-88,73,-60,72,-32); c.curve_to(71,-18,66,-10,67,-3); c.curve_to(70,8,79,16,85,21); c.curve_to(89,27,82,32,74,33); c.curve_to(73,38,76,42,77,45); c.curve_to(78,49,74,51,72-2*m,52); c.curve_to(76-3*m,54+7*m,77-m,58+9*m,73,62+9*m); c.curve_to(69,66+9*m,68,69+9*m,69,74+9*m); c.curve_to(70,87+9*m,58,97+8*m,42,98+7*m); c.curve_to(16,97,-14,84,-34,54); c.curve_to(-60,10,-50,-70,20,-92); c.close_path()
    shape(c,fp,k['skin'],3.4,lambda c:(c.move_to(-60,-20),c.curve_to(-20,40,10,86,70,92),c.line_to(60,130),c.line_to(-80,90),c.close_path()))
    if cheek: glow(c,40,36,34,'D0604E',.30*cheek)
    line(c,[(74,33),(69,34),(65,32),(66,28)],2); 
    if m>.05: c.move_to(74,51); c.curve_to(66,52,61,54-4*smile,58,55-5*smile); c.curve_to(62,58+8*m,69,59+9*m,75,57+8*m); c.close_path(); fill(c,'5A3C38')
    line(c,[(75,52),(69,53),(63,53-2*smile),(57,52-7*smile)],2.5); smile>.3 and line(c,[(53,42),(50,46),(50,50),(52,53)],1.6,LN,.45*smile)
    # large, clear eye
    e=max(.04,eye*(0.04 if (t*.27+s)%1>.975 else 1)); X,Yy=45+4*look[0],3+3*look[1]
    def el(c): c.move_to(19,6); c.curve_to(26,2-26*e,48,0-27*e,62,-2-10*e); c.curve_to(65,6,64,6+8*e,59,7+11*e); c.curve_to(46,7+15*e,30,7+10*e,19,6); c.close_path()
    c.save(); el(c); c.set_source_rgb(.94,.95,.94); c.fill_preserve(); c.clip(); ell(c,X+4,Yy,13.5,19); fill(c,'4E7480' if who=='aya' else '5A4434'); ell(c,X+4,Yy+6,10,11); fill(c,'8FB4B8' if who=='aya' else '8A6A50',.55); ell(c,X+6,Yy,6.5,11); fill(c,'0C0E14'); ell(c,X+1,Yy-7,4.2,5); fill(c,'FFFFFF'); ell(c,X+9,Yy+8,2.2,2.6); fill(c,'FFFFFF',.8); c.rectangle(12,-34,62,22+6*(1-e)); fill(c,'0E1220',.20); c.restore()
    line(c,[(16,7),(26,2-26*e),(48,0-27*e),(64,-3-10*e)],5); line(c,[(34,7+10*e),(44,7+13*e),(53,7+13*e),(59,8+10*e)],1.6,LN,.6); line(c,[(25,-8-18*e),(36,-14-19*e),(48,-16-18*e),(58,-14-13*e)],1.5,LN,.4)
    line(c,[(18,-42+9*brow),(32,-52+2*brow),(48,-52-6*brow),(66,-44-13*brow)],4.8,mix(k['hair'],'000000',.2))
    if tear>0: z=ez(tear); line(c,[(40,20),(38,32),(36,46),(38,22+56*z)],3.2,'DDF0F6',.8); ell(c,38,24+56*z,4.4,6.4); fill(c,'F2FBFF',.95)
    shape(c,lambda c:(c.move_to(-22,-12),c.curve_to(-46,-30,-54,4,-38,22),c.curve_to(-30,36,-20,30,-20,20),c.close_path()),k['skin'],2.8); line(c,[(-28,-8),(-42,-10),(-42,8),(-30,14)],1.8,LN,.6)
    k.get('beard') and beard_(c,k)
    hair(c,k,t,wind,1,ll); c.restore()
def _hand(c,x,y,a,skin,s=1,grip=0):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); shape(c,lambda c:(c.move_to(-4,-7),c.curve_to(6,-9,12,-8,20-6*grip,-5),c.curve_to(25-8*grip,-2,24-8*grip,3,18-4*grip,5),c.curve_to(10,9,2,8,-4,7),c.close_path()),skin,2); line(c,[(6,2),(10,7),(14,9),(17-4*grip,10)],3.4,skin); line(c,[(8,-3),(19-5*grip,-2)],1,LN,.6); line(c,[(8,1),(18-5*grip,2)],1,LN,.6); c.restore()
def human(c,who,x,y,s,t,f=1,lf=(-10,0),rf=(12,0),lh=(-14,128),rh=(18,128),lean=0,hip=205,eye=1,look=(0,0),brow=0,mouth=0,smile=0,tilt=0,wind=1,bag=0,hold=None,coatlen=92,back=0,hunch=0,shadow=1,tear=0,armback=1):
    """full figure, 430 units high, x,y = ground between the feet; feet from there, hands from the shoulder"""
    k=WHO[who]; c.save(); c.translate(x,y); 
    if shadow: ell(c,6,3,62*s,8*s); fill(c,'0A0E16',.28)
    c.scale(f*s,s); hp=(0,-hip); sh=(hp[0]+138*math.sin(lean),hp[1]-138*math.cos(lean)); w=lambda i:wind*(5*math.sin(t*3+i)+3*math.sin(t*5.1+i*2)); dk=mix(k['coat'],'0E1220',.35)
    def leg(p,q):
        e,b=ik((hp[0]+q,hp[1]),p,102,100,-1); taper(c,[(hp[0]+q,hp[1]-8),e,(b[0],b[1]-16)],[19,14,10],k['legs'] if q>0 else mix(k['legs'],'0E1220',.35),2.4); shape(c,lambda c:(c.move_to(b[0]-12,b[1]-34),c.line_to(b[0]+11,b[1]-34),c.curve_to(b[0]+11,b[1]-16,b[0]+20,b[1]-13,b[0]+32,b[1]-8),c.curve_to(b[0]+36,b[1]-2,b[0]+34,b[1],b[0]+30,b[1]),c.line_to(b[0]-13,b[1]),c.close_path()),k['boot'],2.4)
    def arm(h,col,a0=0):
        p=(sh[0]-2+a0,sh[1]+16); e,q=ik(p,(p[0]+h[0],p[1]+h[1]),70,66,1); an=math.atan2(q[1]-e[1],q[0]-e[0]); _hand(c,q[0]-4*math.cos(an),q[1]-4*math.sin(an),an,k['skin'],1,.5 if hold and not a0 else 0) ; taper(c,[p,e,(q[0]-6*math.cos(an),q[1]-6*math.sin(an))],[17,13,11],col,2.4); return q
    armback and arm(lh,dk,-4); leg(lf,-4); leg(rf,4)
    def coat(c):
        c.move_to(sh[0]-22,sh[1]+4); c.curve_to(sh[0]-34,sh[1]+50,hp[0]-26,hp[1]-20,hp[0]-34-20*wind+w(1),hp[1]+coatlen*.6); c.line_to(hp[0]-44-34*wind+w(2)*1.6,hp[1]+coatlen+w(3)); c.curve_to(hp[0]-20-16*wind,hp[1]+coatlen+10,hp[0]+4,hp[1]+coatlen+2,hp[0]+28-6*wind+w(4)*.6,hp[1]+coatlen+6); c.curve_to(hp[0]+28,hp[1]+20,hp[0]+24,hp[1]-20,sh[0]+24,sh[1]+40); c.curve_to(sh[0]+24,sh[1]+14,sh[0]+18,sh[1]+2,sh[0]+10,sh[1]-6); c.line_to(sh[0]-12,sh[1]-8); c.close_path()
    shape(c,coat,k['coat'],2.8,lambda c:(c.move_to(sh[0]-60,sh[1]-20),c.line_to(sh[0]-8,sh[1]),c.curve_to(hp[0]-6,hp[1]-60,hp[0]-16,hp[1],hp[0]-8,hp[1]+coatlen+20),c.line_to(hp[0]-130,hp[1]+coatlen+30),c.close_path())); line(c,[(sh[0]+16,sh[1]+14),(hp[0]+18,hp[1]-50),(hp[0]+12,hp[1]),(hp[0]+16,hp[1]+coatlen)],1.6,LN,.7); [line(c,[(hp[0]-12-14*i,hp[1]+6),(hp[0]-16-15*i-8*wind+w(i),hp[1]+coatlen*.8)],1.4,LN,.5) for i in(0,1)]; line(c,[(hp[0]-26,hp[1]-20),(hp[0]+22,hp[1]-18)],4,mix(k['coat'],'0E1220',.5))
    if bag: line(c,[(sh[0]-10,sh[1]),(hp[0]+10,hp[1]-60),(hp[0]-4,hp[1]-10),(hp[0]-10,hp[1]+4)],5,'5A4A3A'); shape(c,lambda c:rr(c,hp[0]-40,hp[1]-6,48,42,6),'7A6248',2.4); [line(c,[(hp[0]-32+10*i,hp[1]-6),(hp[0]-28+10*i,hp[1]-16)],5,'F2F0E8') for i in range(3)]
    head(c,who,sh[0]+16*math.sin(lean)+4,sh[1]-50+hunch,.36,t,1,eye,look,brow,mouth,tilt+lean*.5,wind,tear,smile=smile)
    shape(c,lambda c:(c.move_to(sh[0]-20,sh[1]-12),c.curve_to(sh[0]-6,sh[1]-20,sh[0]+8,sh[1]-18,sh[0]+15,sh[1]-10),c.curve_to(sh[0]+18,sh[1]+2,sh[0]-2,sh[1]+12,sh[0]-20,sh[1]+4),c.close_path()),mix(k['coat'],'FFFFFF',.10),2.4)
    if hold: p=(sh[0]-2,sh[1]+16); _,q=ik(p,(p[0]+rh[0],p[1]+rh[1]),70,66,1); c.save(); c.translate(*q); hold(c); c.restore()
    arm(rh,k['coat']); c.restore()
def plane(c,x,y,s=1,a=0,col='F4F4EE',roll=0,lw=2.2):
    """paper plane flying to the right, 100 units long"""
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); h=30*math.cos(roll); q=lw/max(.25,s)*.8
    shape(c,lambda c:(c.move_to(54,0),c.line_to(-48,-10-h*.55),c.line_to(-30,2),c.close_path()),mix(col,'3A4658',.30),q); shape(c,lambda c:(c.move_to(54,0),c.line_to(-30,2),c.line_to(-34,22),c.close_path()),mix(col,'3A4658',.16),q); shape(c,lambda c:(c.move_to(54,0),c.line_to(-52,8+h),c.line_to(-30,2),c.close_path()),col,q); c.restore()
def bighand(c,x,y,a,skin,cuff,s=1,f=1,curl=0,thumb=0,pinch=0):
    """close-up hand reaching along +x; curl 0 flat .. 1 closed; cuff = sleeve colour"""
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s*f); c.save()
    taper(c,[(-1150,70),(-330,20),(-150,4)],[120,104,86],cuff,5); taper(c,[(-176,2),(-120,0),(-60,0)],[52,50,56],skin,4.5)
    F_=[((58,-44),(128,-58),(184,-60),(232,-54),25),((66,-16),(146,-20),(208,-16),(264,-6),26),((62,14),(138,18),(196,24),(244,34),25),((48,40),(108,52),(152,62),(188,74),21)]
    def fin(p): 
        o=[]; 
        for i,q in enumerate(p[:4]): z=curl*(i/3)**1.2; o.append((q[0]-z*(86+20*i),q[1]+z*(70+18*i)))
        return o
    for p in F_[::-1]: taper(c,fin(p),[p[4],p[4]*.92,p[4]*.84,p[4]*.58],skin,4.2,1)
    shape(c,lambda c:(c.move_to(-76,-54),c.curve_to(-20,-74,40,-72,74,-62),c.curve_to(92,-20,90,30,66,58),c.curve_to(20,74,-40,66,-76,52),c.curve_to(-90,10,-90,-20,-76,-54),c.close_path()),skin,.1); line(c,[(-76,-54),(-20,-74),(40,-72),(70,-66)],4.2); line(c,[(-76,52),(-40,68),(20,74),(54,60)],4.2)
    for p in F_: q=fin(p); line(c,[(q[1][0]-3,q[1][1]-12),(q[1][0]+3,q[1][1]+10)],2,LN,.45); line(c,[(q[2][0]-3,q[2][1]-9),(q[2][0]+2,q[2][1]+8)],1.8,LN,.4)
    ty=-1 if pinch else 1; taper(c,[(-40,30*ty),(20,78*ty-20*thumb),(86,92*ty-46*thumb),(134,86*ty-60*thumb)],[34,28,24,15],skin,4.2); line(c,[(-52,8),(-20,30),(10,40),(30,34)],2,LN,.4); line(c,[(0,-30),(-16,-6),(-30,10),(-44,36)],2,LN,.3)
    c.restore(); c.restore()
def endtext(c,u,l1,l2,y=250):
    """quiet ending for this style: light letters with a soft shadow, no box"""
    sz=84
    while max(spr(q,sz,'FFFFFF',800,True)[1] for q in(l1,l2))>960: sz-=2
    for q,s,z,cc,d in((l1,sz,0,'F7F5EC',0),(l2,sz,120,'F2C46A',.8)):
        a=ez((u-d)/.8); a>0 and (text(c,q,s,543,y+z+4,'0C1018',.55*a,800,ltr=True),text(c,q,s,540,y+z,cc,a,800,ltr=True))
    a=ez((u-1.7)/.7); a>0 and (line(c,[(450,y+300),(630,y+300)],3,'F7F5EC',.6*a),text(c,'Life Lens',52,540,y+300,'F7F5EC',a,700,ltr=True))
# ---- pets in the painted style: dog in every pose, close-up faces, places for a longer story
WHO.update(tom=dict(skin='D2A788',hair='4A3A30',coat='46586A',legs='2E2C30',boot='33261F',hl=0,beard='4A3A30'),tomo=dict(skin='D2A788',hair='A9A49E',coat='46586A',legs='2E2C30',boot='33261F',hl=0,beard='B9B4AC'),hilda=dict(skin='DDB79C',hair='8A8078',coat='5E4A52',legs='2E2C30',boot='33261F',hl=.5),rolf=dict(skin='C99C7E',hair='2A2420',coat='4E5A48',legs='2E2C30',boot='33261F',hl=0,beard='2A2420'))
DOG=dict(body='9A6B42',dark='6E4A30',chest='E6DCCB',collar='E0A92E')
def dhead(c,x,y,s,t,a=0,ear=0,mood='calm',grey=0,mouth=0,col=None):
    """dog head from the side, 75 units long; a = head angle, ear 0 hanging .. 1 back in the wind, mood calm | happy | sad | sleep"""
    K=col or DOG; lw=2.4 if s<2.4 else 5/s*1.0; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); mz=mix(K['chest'],'D9D9DC',grey)
    if mouth>.05: shape(c,lambda c:(c.move_to(6,10),c.line_to(40,12+10*mouth),c.curve_to(34,22+10*mouth,14,24+4*mouth,0,18),c.close_path()),'7A3A3A',lw); shape(c,lambda c:(c.move_to(20,14),c.curve_to(34,14+6*mouth,40,18+16*mouth,34,24+16*mouth),c.curve_to(28,26+10*mouth,22,20+6*mouth,16,18),c.close_path()),'D9838A',lw*.7)
    shape(c,lambda c:(c.move_to(-24,-4),c.curve_to(-24,-28,4,-34,16,-22),c.curve_to(22,-16,24,-10,32,-9),c.curve_to(44,-9,52,-6,53,0),c.curve_to(54,8,48,12,38,13),c.curve_to(22,17,8,20,-8,22),c.curve_to(-20,18,-24,8,-24,-4),c.close_path()),K['body'],lw)
    c.save(); c.move_to(18,0); c.curve_to(26,-8,42,-9,52,-5); c.curve_to(56,6,48,12,38,13); c.curve_to(28,16,16,18,8,18); c.curve_to(8,8,12,4,18,0); c.close_path(); fill(c,mz); c.restore(); grey>.3 and (ell(c,10,-13,12,6),fill(c,mz,.7*grey))
    line(c,[(50,10),(40,13),(28,13),(20,9)],lw*.8); ell(c,50,-2,6,5); fill(c,'17141A'); ell(c,48.5,-4,1.6,1.1); fill(c,'FFFFFF',.7)
    if mood=='sleep': line(c,[(8,-8),(12,-4),(18,-4),(21,-8)],lw*.9)
    elif mood=='happy': line(c,[(8,-7),(11,-13),(18,-13),(21,-8)],lw*.9)
    else: ell(c,15,-9,5,6); fill(c,'17120F'); ell(c,16.8,-11.4,1.8,2); fill(c,'FFFFFF'); mood=='sad' and (line(c,[(7,-17),(12,-22),(17,-22),(22,-20)],lw*.9),line(c,[(10,-2),(14,0),(19,0),(21,-3)],lw*.6,LN,.6))
    w=4*math.sin(t*3.2); shape(c,lambda c:(c.move_to(-4,-25),c.curve_to(-22-10*ear,-28,-34-16*ear,-10+w*.3-10*ear,-30-26*ear,12-16*ear+w),c.curve_to(-26-20*ear,24-20*ear+w,-12-8*ear,18-12*ear,-7,2),c.curve_to(-4,-8,0,-16,-4,-25),c.close_path()),K['dark'],lw); c.restore()
def dog_(c,x,y,s=1,f=1,pose='stand',p=0,t=0,head=(0,0),ha=0,mood='calm',wag=1,grey=0,ear=0,mouth=0,col=None,shadow=1,tone=0):
    """dog from the side, shoulder 100 units high; pose stand | walk | run | sit | lie | pull; p = phase (radians) for walk and run; y = ground; tone 0..1 darkens for the night"""
    K=dict(col or DOG); 
    if tone: K={a:mix(b,'1A2440',tone) for a,b in K.items()}
    c.save(); c.translate(x,y); 
    if shadow: ell(c,0,2,(92 if pose!='sit' else 62)*s,9*s); fill(c,'0A0E16',.28)
    c.scale(f*s,s); H_,S_=(-48,-82),(40,-84); nk=(70,-124); g=lambda q,a,h:(a*math.sin(p+q),-max(0,h*math.cos(p+q)))
    if pose in('stand','walk'): A,h=(0,0) if pose=='stand' else (24,15); fl,fr,bl,br=[(x0+g(q,A,h)[0],g(q,A,h)[1]) for x0,q in((38,0),(48,math.pi),(-54,math.pi),(-44,0))]; b=2*math.sin(p*2) if A else 1.2*math.sin(t*2.2); H_=(-48,-82+b); S_=(40,-84-b); nk=(70,-122-b)
    elif pose=='run': k=math.sin(p); H_=(-46+6*k,-80-10*abs(math.cos(p))+8*k); S_=(44-4*k,-84-10*abs(math.cos(p))-10*k); nk=(84,-112-10*abs(math.cos(p))-10*k); fl=(56+54*k,-14-16*max(0,-k)); fr=(44+44*math.sin(p-.5),-10-20*max(0,-math.sin(p-.5))); bl=(-50-56*k,-8-14*max(0,-k)); br=(-40-46*math.sin(p-.45),-8-16*max(0,-math.sin(p-.45)))
    elif pose=='sit': H_,S_,nk=(-34,-34),(20,-92),(40,-134+1.5*math.sin(t*2.2)); fl,fr,bl,br=(26,0),(36,0),(-8,0),(2,0)
    elif pose=='lie': H_,S_,nk=(-56,-26),(26,-28),(62,-42+1.5*math.sin(t*1.6)); fl,fr,bl,br=(72,-4),(84,-2),(-30,-2),(-18,0)
    elif pose=='pull': H_,S_,nk=(-50,-66),(28,-58),(58,-62); fl,fr,bl,br=(70,0),(82,0),(-84,0),(-70,0)
    nk=(nk[0]+head[0],nk[1]+head[1]); D2=mix(K['body'],'14161E',.32); lw=2.4 if s<2.6 else 2
    def fore(P,c1,dx=0):
        a=(S_[0]-2+dx,S_[1]+14); 
        if pose=='lie': taper(c,[a,(a[0]+18,-8),(P[0]-8,P[1]-3)],[13,8,6],c1,lw)
        else: e,b=ik(a,(P[0],P[1]-7),40,42,1); taper(c,[a,e,b],[13,8.5,6.5],c1,lw)
        shape(c,lambda c:(c.move_to(P[0]-9,P[1]-9),c.curve_to(P[0]+4,P[1]-13,P[0]+17,P[1]-8,P[0]+17,P[1]),c.line_to(P[0]-9,P[1]),c.close_path()),K['chest'],lw*.9)
    def hindl(P,c1,dx=0):
        a=(H_[0]+dx,H_[1]+4)
        if pose in('sit','lie'): taper(c,[a,(H_[0]+24+dx,-34 if pose=='sit' else -22),(H_[0]+14+dx,-9)],[21,18,11],c1,lw); taper(c,[(H_[0]+8+dx,-7),(P[0]-6,-6)],[7,6],c1,lw)
        else: kn=(L(a[0],P[0],.35)+15,L(a[1],P[1],.42)); hk=(L(a[0],P[0],.72)-8,L(a[1],P[1],.70)); taper(c,[a,kn,hk,(P[0]-2,P[1]-6)],[20,13,7,6],c1,lw)
        shape(c,lambda c:(c.move_to(P[0]-9,P[1]-9),c.curve_to(P[0]+4,P[1]-12,P[0]+15,P[1]-8,P[0]+15,P[1]),c.line_to(P[0]-9,P[1]),c.close_path()),K['chest'],lw*.9)
    hindl(bl,D2,-4); fore(fl,D2,-6)
    w=math.sin(t*(11 if mood=='happy' else 5))*wag*(16 if mood=='happy' else 7); T=(H_[0]-16,H_[1]-10); tl=[T,(T[0]-26,T[1]-12+w*.3),(T[0]-46,T[1]-36+w)] if pose not in('lie','run') else [T,(T[0]-34,T[1]+6),(T[0]-64,T[1]+12+w*.4)] if pose=='lie' else [T,(T[0]-34,T[1]-10),(T[0]-66,T[1]-14+w)]
    taper(c,tl,[9,8,3],K['body'],lw); M=((H_[0]+S_[0])/2,(H_[1]+S_[1])/2+3); taper(c,[(H_[0]-14,H_[1]),(H_[0]+6,H_[1]),M,(S_[0]-4,S_[1]+2),(S_[0]+14,S_[1]-2)],[17,25,24,30,20],K['body'],lw)
    c.save(); ell(c,S_[0]+12,S_[1]+14,13,17); fill(c,K['chest'],.95); c.restore(); hindl(br,K['body']); fore(fr,K['body'])
    taper(c,[(S_[0]+4,S_[1]-4),((S_[0]+nk[0])/2+2,(S_[1]+nk[1])/2),(nk[0]-6,nk[1]+4)],[25,20,17],K['body'],lw); m=((S_[0]*.42+nk[0]*.58),(S_[1]*.42+nk[1]*.58)); an=math.atan2(nk[1]-S_[1],nk[0]-S_[0]); c.save(); c.translate(*m); c.rotate(an+math.pi/2); rr(c,-20,-5,40,10,4); c.set_source_rgb(*hx(K['collar'])); c.fill_preserve(); c.set_source_rgb(*hx(LN)); c.set_line_width(2); c.stroke(); ell(c,16,7,5,5); fill(c,'F2D27A'); c.restore()
    dhead(c,nk[0],nk[1],1.0,t,ha,ear,mood,grey,mouth,K); c.restore()
def dogface(c,x,y,s,t,mood='sad',tilt=0,wetness=0,grey=0,look=(0,0),pup=1,breath=0):
    """close-up of the dog looking at us, about 300 units wide; pup 1 = puppy, big eyes"""
    K=DOG; c.save(); c.translate(x,y+3*math.sin(t*2)); c.rotate(tilt); c.scale(s,s); mz=mix(K['chest'],'D9D9DC',grey); e=.06 if (t*.3)%1>.965 else 1
    for q in(-1,1): w=5*math.sin(t*2.4+q); shape(c,lambda c:(c.move_to(q*70,-104),c.curve_to(q*128,-120,q*172,-50,q*164+w,40),c.curve_to(q*160+w,92,q*118+w,98,q*104,40),c.curve_to(q*100,-10,q*92,-50,q*70,-104),c.close_path()),K['dark'],5)
    shape(c,lambda c:(c.move_to(0,-132),c.curve_to(86,-132,124,-74,118,-4),c.curve_to(114,56,74,108,0,110),c.curve_to(-74,108,-114,56,-118,-4),c.curve_to(-124,-74,-86,-132,0,-132),c.close_path()),K['body'],5.5)
    c.save(); c.move_to(0,-128); c.curve_to(22,-90,20,-40,44,-4); c.curve_to(84,20,70,98,0,106); c.curve_to(-70,98,-84,20,-44,-4); c.curve_to(-20,-40,-22,-90,0,-128); c.close_path(); fill(c,mz,.96); c.restore()
    R=27 if pup else 20
    for q in(-1,1):
        X,Yy=q*56,-22
        if mood=='happy' or e<.5: line(c,[(X-22,Yy+4),(X-10,Yy-16),(X+10,Yy-16),(X+22,Yy+4)],6)
        else: ell(c,X,Yy,R,R*1.06); fill(c,'17120F'); ell(c,X+4*look[0],Yy+4*look[1]+5,R*.72,R*.70); fill(c,'5A3A22',.9); ell(c,X+5*look[0],Yy+4*look[1],R*.5,R*.55); fill(c,'0A0808'); ell(c,X+7,Yy-9,8,9); fill(c,'FFFFFF'); ell(c,X-8,Yy+10,3.6,4); fill(c,'FFFFFF',.85)
        if mood=='sad': line(c,[(X-q*20,Yy-42),(X-q*4,Yy-44),(X+q*14,Yy-38),(X+q*26,Yy-28)],6,K['dark']); wetness and (ell(c,X+2,Yy+R-2,R*.7,4),fill(c,'DDF0F6',.7))
    shape(c,lambda c:(c.move_to(-26,26),c.curve_to(-20,16,20,16,26,26),c.curve_to(24,42,10,50,0,52),c.curve_to(-10,50,-24,42,-26,26),c.close_path()),'1B161B',2); ell(c,-8,26,8,4); fill(c,'FFFFFF',.5); line(c,[(0,52),(0,62)],4.5)
    if mood=='happy': shape(c,lambda c:(c.move_to(-16,70),c.curve_to(-14,104,14,104,16,70),c.close_path()),'D9838A',4); 
    line(c,[(-36,62),(-26,76),(-8,74),(0,62)],4.5); line(c,[(36,62),(26,76),(8,74),(0,62)],4.5); c.restore()
def beard_(c,k): shape(c,lambda c:(c.move_to(69,62),c.curve_to(76,70,78,98,58,112),c.curve_to(30,126,-8,104,-32,62),c.curve_to(-38,44,-36,28,-28,22),c.curve_to(-14,40,10,62,40,52),c.curve_to(50,50,58,56,69,62),c.close_path()),k['beard'],3)
def panes(c,pts,t,on=1): [(glow(c,x+w/2,y+h/2,max(w,h)*2.1,'FFC46A',.28*on),c.rectangle(x,y,w,h),fill(c,'F4CF86' if on else '2A3448'),line(c,[(x+w/2,y),(x+w/2,y+h)],3),line(c,[(x,y+h/2),(x+w,y+h/2)],3)) for x,y,w,h in pts]
def wash(c,key,x,y,w,h,lo,hi,seed=3):
    """painted wall or floor"""
    def mk(): a=np.clip(fbm(max(8,int(w/3)),max(8,int(h/3)),seed,5,6,1.2)*1.2-.1,0,1)[...,None]; return surf(np.array(hx(lo))*(1-a)+np.array(hx(hi))*a)
    put(c,once(('wash',key),mk),x,y,3.06)
def pines_(c,y,col,n=9,h=420,seed=3,sx=0,a=1):
    q=random.Random(seed)
    for i in range(n):
        x=(i*1700/n+q.uniform(-50,50)-sx)%1700-300; H_=h*q.uniform(.6,1.2); c.move_to(x,y-H_)
        for j in range(9): z=(j+1)/9; w=H_*.20*z; c.line_to(x+w*(1+.25*q.random()),y-H_+H_*z*.94+8); c.line_to(x+w*.55,y-H_+H_*z*.94)
        c.line_to(x,y)
        for j in range(8,-1,-1): z=(j+1)/9; w=H_*.20*z; c.line_to(x-w*.55,y-H_+H_*z*.94); c.line_to(x-w*(1+.25*q.random()),y-H_+H_*z*.94+8)
        c.close_path(); fill(c,col,a)
def town(c,t):
    """narrow old street on a rainy night, lamp on the right"""
    psky(c,t,'0E1526','33435E',2,8,contrast=1.3); 
    for i,(x,w,h,cc) in enumerate(((-120,330,980,'1C2638'),(200,270,760,'222E42'),(470,300,1060,'1A2436'),(770,420,860,'202B3E'))):
        wash(c,('b',i),x,1500-h,w,h,cc,mix(cc,'6A7890',.25),i+4); c.move_to(x-16,1504-h); c.line_to(x+w*.5,1504-h-130); c.line_to(x+w+16,1504-h); c.close_path(); fill(c,mix(cc,'0A0E18',.4)); line(c,[(x,1500),(x,1500-h)],3,LN,.6)
    panes(c,((-20,760,70,110),(70,1040,70,110),(540,640,74,116),(660,900,74,116),(900,800,74,116)),t); panes(c,((280,900,66,104),(820,1060,66,104)),t,0)
    wash(c,'cob',-200,1480,1500,700,'161E2E','4A5872',8); r=random.Random(3); [(ell(c,r.uniform(-100,1180),1500+i*9,r.uniform(20,46),7+i*.16),c.set_source_rgba(*hx('0E1422'),.30),c.set_line_width(3),c.stroke()) for i in range(70)]
def strlamp(c,x,y): glow(c,x+60,y-820,620,'FFC66A',.5); bar(c,x,y,x,y-860,13,'232B3A'); line(c,[(x,y-850),(x,y-900),(x+50,y-900),(x+60,y-860)],13,'232B3A'); c.move_to(x+30,y-820); c.line_to(x+44,y-866); c.line_to(x+78,y-866); c.line_to(x+92,y-820); c.close_path(); fill(c,'FFE3A0'); c.move_to(x+20,y-820); c.line_to(x+100,y-820); c.line_to(x+330,y+40); c.line_to(x-250,y+40); c.close_path(); c.set_source_rgba(1,.82,.5,.10); c.fill(); ell(c,x+40,y+50,290,40); fill(c,'FFCB7A',.18)
def parapluie(c,x,y,s=1,a=0,col='E0A92E'):
    """umbrella, x,y = the hand"""
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); line(c,[(0,26),(0,-250)],6); shape(c,lambda c:(c.move_to(-190,-200),c.curve_to(-170,-330,170,-330,190,-200),c.curve_to(160,-226,120,-226,95,-202),c.curve_to(66,-226,26,-226,0,-204),c.curve_to(-26,-226,-66,-226,-95,-202),c.curve_to(-120,-226,-160,-226,-190,-200),c.close_path()),col,4,lambda c:(c.move_to(-200,-180),c.curve_to(-160,-300,-60,-310,0,-300),c.line_to(-40,-180),c.close_path()),.5); [line(c,[(0,-296),(q*40,-290),(q*88,-250),(q*95,-204)],2.4,LN,.5) for q in(-1,1)]; line(c,[(0,-298),(0,-318)],5); c.restore()
