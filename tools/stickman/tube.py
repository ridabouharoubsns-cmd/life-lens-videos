"""Cinematic full-bodied figures: thick single-colour bodies, big emotions, strong light. Import after stick.py."""
from stick import *
def mix(a,b,k): A,B=hx(a),hx(b); return ''.join('%02X'%round(255*(x+(y-x)*k)) for x,y in zip(A,B))
def _curve(c,p):
    c.new_path(); c.move_to(*p[0])
    if len(p)==3: m=p[1]; c.curve_to(p[0][0]+(m[0]-p[0][0])*.86,p[0][1]+(m[1]-p[0][1])*.86,p[2][0]+(m[0]-p[2][0])*.86,p[2][1]+(m[1]-p[2][1])*.86,*p[2])
    else: [c.line_to(*q) for q in p[1:]]
def tube(c,p,w,col,rim=None,lx=-1,ow=9):
    c.set_line_cap(1); c.set_line_join(1)
    if rim: _curve(c,p); c.set_source_rgba(*hx(rim),.5); c.set_line_width(w+ow*2+10); c.stroke()
    _curve(c,p); c.set_source_rgb(*hx(INK)); c.set_line_width(w+ow*2); c.stroke()
    _curve(c,p); c.set_source_rgb(*hx(col)); c.set_line_width(w); c.stroke()
    c.save(); c.translate(-lx*w*.19,w*.06); _curve(c,p); c.set_source_rgba(*hx(mix(col,'1C1440',.55)),.55); c.set_line_width(w*.5); c.stroke(); c.restore()
    c.save(); c.translate(lx*w*.23,-w*.05); _curve(c,p); c.set_source_rgba(1,1,1,.42); c.set_line_width(w*.17); c.stroke(); c.restore()
CAST={'sol':dict(col='F6C445',top='sprout'),'rubi':dict(col='D9566B',top='glasses'),'moss':dict(col='3FA594',top='bun'),'pip':dict(col='F29CC0',top='tail',size=.66,scarf='E23F3F'),'kobo':dict(col='E07F3A',top='flat',size=1.05)}
TOPB,TOPM,TOPF={},{},{}  # hair and hats of new people: behind the head, under the face, over the face; f(c,k,t,wind,ice)
def hand(c,x,y,a,col,rim=None,open_=1,s=1):
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s)
    f=[(-.62,30),(-.2,37),(.22,37),(.62,31)] if open_ else [(-.4,20),(0,24),(.4,20)]
    for an,l in f+[(1.65,25)]: c.move_to(0,0); c.line_to(l*math.cos(an),l*math.sin(an)); c.set_line_cap(1); c.set_source_rgb(*hx(INK)); c.set_line_width(23); c.stroke()
    ell(c,3,0,21,21); fill(c,INK)
    for an,l in f+[(1.65,25)]: c.move_to(0,0); c.line_to(l*math.cos(an),l*math.sin(an)); c.set_source_rgb(*hx(col)); c.set_line_width(12); c.stroke()
    ell(c,3,0,15,15); fill(c,col); c.restore()
def face(c,mood,t,look=(0,0),r=62,cold=0):
    k=r/62; c.scale(k,k); X,Y=16+look[0]*13,-2+look[1]*9; ink=hx(INK)
    def ar(x,y,w,h,lw=6): c.move_to(x-w,y); c.curve_to(x-w*.4,y+h,x+w*.4,y+h,x+w,y); c.set_source_rgb(*ink); c.set_line_cap(1); c.set_line_width(lw); c.stroke()
    def br(q,o,i): c.move_to(X+q*22-q*-13,Y+o); c.line_to(X+q*22-q*13,Y+i); c.set_source_rgb(*ink); c.set_line_width(6); c.set_line_cap(1); c.stroke()
    bl=(t*.31)%1>.96
    def eyes(h=17,pl=0):
        for q in(-1,1):
            if bl: ar(X+q*22,Y,11,6); continue
            ell(c,X+q*22,Y,15,h); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(4.5); c.stroke(); ell(c,X+q*22+look[0]*5,Y+look[1]*6+pl,6.5,8); fill(c,INK); ell(c,X+q*22+look[0]*5+2,Y+look[1]*6-3+pl,2.4,2.4); fill(c,'FFFFFF')
    if mood=='strain':
        for q in(-1,1): c.move_to(X+q*30,Y-10); c.line_to(X+q*13,Y); c.line_to(X+q*30,Y+9); c.set_source_rgb(*ink); c.set_line_width(6); c.stroke()
        rr(c,X-17,Y+22,34,18,6); out(c,'FFFFFF',5); [(c.move_to(X-8+i*8,Y+22),c.line_to(X-8+i*8,Y+40),c.set_line_width(3),c.stroke()) for i in range(3)]
    elif mood in('peace','tender','sleep'):
        for q in(-1,1): ar(X+q*22,Y-2,11,9 if mood!='tender' else -9)
        ar(X,Y+24,13,11 if mood!='sleep' else 2)
    elif mood in('worry','sad','cry'):
        eyes(16,2); br(-1,-22,-33); br(1,-22,-33); ar(X,Y+34,12,-10)
        if mood=='cry':
            for q in(-1,1):
                z=(t*.9+q*.25)%1; ell(c,X+q*26,Y+17+34*z,5,8); fill(c,'8FD8FF',1-z*.5); c.move_to(X+q*26,Y+14); c.line_to(X+q*26,Y+17+34*z); c.set_source_rgba(.56,.85,1,.5); c.set_line_width(5); c.stroke()
    elif mood=='sing': [ar(X+q*22,Y,11,-12) for q in(-1,1)]; o=.6+.4*abs(math.sin(t*4.2)); ell(c,X,Y+31,11+3*o,8+11*o); out(c,'8E2430',5)
    elif mood=='talk': eyes(17); o=.5+.5*math.sin(t*15)*math.sin(t*4.1); c.move_to(X-17,Y+22); c.curve_to(X-14,Y+30+22*o,X+14,Y+30+22*o,X+17,Y+22); c.close_path(); out(c,'8E2430',5)
    elif mood=='shock': eyes(21); br(-1,-34,-36); br(1,-34,-36); ell(c,X,Y+34,9,13); out(c,'7A2038',5)
    elif mood=='joy': [ar(X+q*22,Y+2,12,-15) for q in(-1,1)]; c.move_to(X-20,Y+18); c.curve_to(X-16,Y+48,X+16,Y+48,X+20,Y+18); c.close_path(); out(c,'8E2430',5)
    elif mood=='brave': eyes(14); br(-1,-26,-18); br(1,-26,-18); ar(X,Y+26,13,4)
    else: eyes(); ar(X,Y+24,14,12)
def man(c,who,x,y,s=1,f=1,hip=150,lean=0,lf=(-26,0),rf=(26,0),lh=(-24,120),rh=(24,120),mood='smile',t=0,look=(0,0),tilt=0,rim=None,ice=0,back=0,ha=(1.5,1.5),op=1,wind=0,shadow=1,scarf=None,hold=None,hold2=None,body=None):
    """x,y ground; feet from ground, hands from the shoulder; ice 0..1 frosts the body; wind bends hair and scarf"""
    k=CAST[who]; s*=k.get('size',1); col=mix(k['col'],'8CCBF5',min(1,1.02*ice)); L,A,W=88,72,46; c.save(); c.translate(x,y)
    if shadow: [(ell(c,6,6,(105-14*i)*s,(17-3*i)*s),fill(c,'0A0A20',.09)) for i in range(4)]
    c.scale(s*f,s); b=math.sin(t*2.4+len(who))*(1-ice); hp=(0,-hip+2*b); sh=(hp[0]+150*math.sin(lean),hp[1]-150*math.cos(lean))
    def leg(q,ft):
        e,q2=ik((hp[0]+q,hp[1]),ft,L,L,-1); tube(c,[(hp[0]+q,hp[1]),e,(q2[0],q2[1]-14)],36,col,rim); c.move_to(q2[0]-10,q2[1]-12); c.line_to(q2[0]+22,q2[1]-10)
        for w,cc in((42,INK),(26,col)): c.move_to(q2[0]-6,q2[1]-13); c.line_to(q2[0]+20,q2[1]-11); c.set_source_rgb(*hx(cc)); c.set_line_width(w-6); c.set_line_cap(1); c.stroke()
    def arm(h,a):
        p=(sh[0],sh[1]+22); e,q=ik(p,(p[0]+h[0],p[1]+h[1]),A,A,1); tube(c,[p,e,q],28,col,rim); fn=hold2 if h is lh else hold; fn and (c.save(),c.translate(*q),fn(c),c.restore()); hand(c,q[0],q[1],a,col,rim,op)
    leg(-9,lf); arm(lh,ha[0]); 
    if back: arm(rh,ha[1])
    leg(9,rf); tube(c,[(hp[0],hp[1]-4),((hp[0]+sh[0])/2-6,(hp[1]+sh[1])/2),(sh[0],sh[1]+8)],W,col,rim)
    if body: c.save(); c.translate(*hp); c.rotate(lean); body(c); c.restore()
    c.save(); c.translate(sh[0]+18*math.sin(lean),sh[1]-52); c.rotate(tilt+lean*.45); r=64; k['top'] in TOPB and TOPB[k['top']](c,k,t,wind,ice)
    if k['top']=='tail': q=16*math.sin(t*5)*(1+wind); c.move_to(-46,-24); c.curve_to(-92-30*wind,-60+q*.4,-128-46*wind,-20+q,-112-50*wind,34+q-50*wind); c.curve_to(-96-20*wind,14+q,-74,10,-46,10); c.close_path(); out(c,mix('A8486F','D8F0FF',.6*ice),8)
    if k['top']=='bun': ell(c,-20,-74,27,25); out(c,mix('E9E9F2','D8F0FF',.6*ice),8)
    if rim: ell(c,0,0,r+13,r+13); fill(c,rim,.5)
    ell(c,0,0,r+4,r+4); fill(c,INK); p=C.RadialGradient(-22,-26,6,0,0,r); p.add_color_stop_rgb(0,*hx(mix(col,'FFFFFF',.55))); p.add_color_stop_rgb(.45,*hx(col)); p.add_color_stop_rgb(1,*hx(mix(col,'1C1440',.34))); ell(c,0,0,r-4,r-4); c.set_source(p); c.fill()
    if k['top']=='sprout':
        q=.22*math.sin(t*4)-.9*wind; c.save(); c.translate(-4,-r+2); c.rotate(q); c.move_to(0,6); c.curve_to(2,-14,-4,-26,0,-44); stroke(c,INK,15); c.move_to(0,6); c.curve_to(2,-14,-4,-26,0,-44); stroke(c,mix('5FA545','A5D8F7',.85*ice),7)
        for z in(-1,1): c.save(); c.translate(0,-42); c.rotate(z*.55-.1); ell(c,z*21,-5,23,12); out(c,mix('7CCB57','A5D8F7',.85*ice),6); c.restore()
        c.restore()
    if k['top']=='flat': c.move_to(-60,-24); c.curve_to(-66,-84,56,-92,66,-34); c.line_to(96,-28); c.curve_to(60,-16,-20,-20,-60,-24); c.close_path(); out(c,'4A5578',8)
    k['top'] in TOPM and TOPM[k['top']](c,k,t,wind,ice)
    c.save(); face(c,mood,t,look); c.restore(); k['top'] in TOPF and TOPF[k['top']](c,k,t,wind,ice)
    if k['top']=='glasses': X=16+look[0]*13; [(ell(c,X+q*22,-2,21,21),stroke(c,INK,5)) for q in(-1,1)]
    if ice>.05:
        for i in range(7): a=math.pi*(1.05+.15*i); h=(16+13*((i*7)%3))*ice; c.move_to(r*math.cos(a)-7,r*math.sin(a)); c.line_to((r+h)*math.cos(a+.1),(r+h)*math.sin(a+.1)); c.line_to(r*math.cos(a)+7,r*math.sin(a)); c.close_path(); fill(c,'F4FCFF',.95)
        for i in range(4): q=-30+i*20; h=(14+9*(i%2))*ice; c.move_to(q-6,r-10); c.line_to(q,r-8+h); c.line_to(q+6,r-10); c.close_path(); fill(c,'E6F7FF',.95)
    c.restore(); sc=scarf or k.get('scarf')
    if sc and sc!='none':
        tube(c,[(sh[0]-26,sh[1]+2),(sh[0],sh[1]+12),(sh[0]+28,sh[1])],20,sc,None,ow=6); q=math.sin(t*7)*(8+10*wind); tube(c,[(sh[0]-20,sh[1]+8),(sh[0]-56-40*wind,sh[1]+40-44*wind+q),(sh[0]-70-96*wind,sh[1]+84-94*wind-q)],18,sc,None,ow=6)
    if not back: arm(rh,ha[1])
    c.restore()
def stride(t,v=5,a=44): return dict(lf=(a*math.sin(t*v),-max(0,24*math.cos(t*v))),rf=(-a*math.sin(t*v),-max(0,-24*math.cos(t*v))))

# ---- added 1 January 2027: more people, light in the dark, voice
def _fz(k,h,ice): return mix(k.get(h,'3A2620'),'BFE3F8',.75*min(1,ice))
def _puffs(c,k,t,w,i): [(ell(c,74*math.cos(a)-6-14*w,-26+66*math.sin(a),31,30),out(c,_fz(k,'hair',i),8)) for a in[math.pi*(.86+.235*j) for j in range(6)]]
def _puffm(c,k,t,w,i): [(ell(c,-52+25*j,-50-11*math.sin(j*math.pi/4),20,18),fill(c,_fz(k,'hair',i))) for j in range(5)]
def _helmet(c,k,t,w,i):
    c.move_to(-62,-22); c.curve_to(-66,-104,66,-104,64,-24); c.close_path(); out(c,_fz(k,'hat',i),8); rr(c,-74,-34,152,20,10); out(c,_fz(k,'hat',i),7); ell(c,34,-58,17,17); out(c,'FFF6C8' if k.get('lit',1) else '6B6F7C',7)
def _beard(c,k,t,w,i): c.move_to(-54,0); c.curve_to(-60,150,74,160,82,-4); c.curve_to(72,44,44,58,18,58); c.curve_to(-10,58,-36,44,-50,8); c.close_path(); out(c,_fz(k,'hair',i),6)
def _buns(c,k,t,w,i):
    for q in(-1,1): ell(c,q*50-6,-58+3*math.sin(t*3+q),29,28); out(c,_fz(k,'hair',i),8)
def _bunsm(c,k,t,w,i): c.move_to(-60,-20); c.curve_to(-58,-78,58,-78,60,-20); c.curve_to(30,-46,-26,-50,-60,-20); out(c,_fz(k,'hair',i),6)
def _hoodb(c,k,t,w,i): ell(c,-8,-4,82,82); out(c,k.get('hat','F5C83A'),8); c.move_to(-60,-50); c.line_to(-92,-84); c.line_to(-30,-78); c.close_path(); out(c,k.get('hat','F5C83A'),7)
def _hoodm(c,k,t,w,i): c.save(); c.set_fill_rule(1); ell(c,0,0,70,70); ell(c,9,3,56,57); fill(c,k.get('hat','F5C83A')); c.restore(); ell(c,9,3,56,57); stroke(c,INK,5)
def _tuft(c,k,t,w,i):
    for a in(-.6,-.15,.3): c.save(); c.translate(-6,-58); c.rotate(a-.5*w+.06*math.sin(t*4+a)); c.move_to(-11,4); c.curve_to(-9,-24,-2,-34,4,-46); c.curve_to(10,-28,12,-10,11,4); c.close_path(); out(c,_fz(k,'hair',i),6); c.restore()
def _capt(c,k,t,w,i): c.move_to(-62,-30); c.curve_to(-78,-92,74,-98,66,-34); c.close_path(); out(c,'F4F4F0',7); rr(c,-64,-46,132,22,8); out(c,k.get('hat','2B3A5E'),7); c.move_to(20,-26); c.curve_to(60,-26,84,-18,88,-8); c.curve_to(60,-14,40,-16,16,-18); c.close_path(); out(c,k.get('hat','2B3A5E'),6)
TOPB.update(puffs=_puffs,buns=_buns,hood=_hoodb); TOPM.update(puffs=_puffm,buns=_bunsm,hood=_hoodm,tuft=_tuft)
def _both(*f): return lambda c,k,t,w,i:[g(c,k,t,w,i) for g in f]
TOPF.update(helmet=_helmet,bearded=_both(_beard),minerbeard=_both(_beard,_helmet),capt=_capt)
CAST.update(tika=dict(col='A98BF0',top='puffs',hair='4A2A6E',size=.8),bram=dict(col='6C9CC8',top='minerbeard',hair='F2EEE6',hat='F0B93A',size=1.12),odo=dict(col='E0894A',top='helmet',hat='E2574C',size=1.0),fay=dict(col='8CC45A',top='helmet',hat='F4F0E2',size=.98))
def lights(c,L_,a=.8,col='060818'):
    """darkness over everything with soft holes of light: L_ = [(x,y,r)] or (x,y,r,strength)"""
    c.push_group(); c.set_source_rgba(*hx(col),a); c.paint(); c.set_operator(C.OPERATOR_DEST_OUT)
    for q in L_:
        x,y,r=q[:3]; v=q[3] if len(q)>3 else 1
        if r<2 or v<=0: continue
        p=C.RadialGradient(x,y,0,x,y,r); p.add_color_stop_rgba(0,0,0,0,v); p.add_color_stop_rgba(.45,0,0,0,.8*v); p.add_color_stop_rgba(1,0,0,0,0); c.set_source(p); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
    c.pop_group_to_source(); c.paint()
def reach(who,x,y,s,f,rh,hip=150,lean=0): s*=CAST[who].get('size',1); return x+f*s*(150*math.sin(lean)+rh[0]),y+s*(-hip-150*math.cos(lean)+22+rh[1])   # where a hand is
def voice(m,t,f,d,v=.1,vow=0):
    """soft humming voice, no words"""
    from stick import _env
    x=_env(d); ph=2*np.pi*np.cumsum(f*(1+.008*np.sin(2*np.pi*5.2*x)*np.minimum(1,x/.4)))/SR; F1,F2=((620,1150),(420,900))[vow]
    y=sum(np.sin(n*ph)/n**.7*(np.exp(-((n*f-F1)/260)**2)+.5*np.exp(-((n*f-F2)/300)**2)+.12) for n in range(1,9)); m.add(t,v*y*np.minimum(1,x/.09)*np.minimum(1,(d-x)/.16))
def strings(m,t,f,d,v=.05):
    from stick import _env
    x=_env(d); m.add(t,v*np.minimum(1,x/min(.35,d*.4))*np.minimum(1,(d-x)/min(.4,d*.4))*sum(np.sin(2*np.pi*f*n*x*(1+.0015*o)+.05*n*np.sin(2*np.pi*5*x))/n**1.3 for n in range(1,7) for o in(-1,1))*.6)
# ---- the New Year film: old year, young year, sack of sorrows, city with a clock tower, fireworks
def _longbeard(c,k,t,w,i):
    q=5*math.sin(t*2); c.move_to(-54,2); c.curve_to(-62,70,-30+q,128,20+q,150); c.curve_to(56+q,120,88,60,82,-4); c.curve_to(74,40,46,56,18,56); c.curve_to(-10,56,-38,40,-54,2); c.close_path(); out(c,_fz(k,'hair',i),7)
    for a in(-14,12,38): c.move_to(a,74); c.curve_to(a+4,96,a+q,108,a*.5+8+q,126); c.set_source_rgba(.4,.42,.55,.5); c.set_line_width(5); c.stroke()
    [(ell(c,a,b,r,r),out(c,_fz(k,'hair',i),6)) for a,b,r in((-60,8,17),(-66,-16,18),(-54,-38,16))]; [(ell(c,a,b,r,r),fill(c,_fz(k,'hair',i))) for a,b,r in((-60,8,14),(-66,-16,15),(-54,-38,13))]; [(c.move_to(q-12,-30),c.curve_to(q-6,-39,q+6,-39,q+12,-30),stroke(c,'FFFFFF',9)) for q in(-8,40)]
def _star(c,x,y,r,col,w=6,rot=0): c.new_path(); [(c.line_to if i else c.move_to)(x+(r if i%2==0 else r*.46)*math.sin(rot+i*math.pi/5),y-(r if i%2==0 else r*.46)*math.cos(rot+i*math.pi/5)) for i in range(10)]; c.close_path(); (out(c,col,w) if w else fill(c,col))
def _starlet(c,k,t,w,i): c.move_to(0,-60); c.curve_to(4,-84,-10,-90,-4,-104); stroke(c,INK,8); glow(c,-4,-116,60,'FFE680',.6); _star(c,-4,-118,24,'FFD94A',6,.15*math.sin(t*3))
TOPF.update(longbeard=_longbeard); TOPM.update(starlet=_starlet)
CAST.update(old=dict(col='C2A06A',top='longbeard',hair='F3F0EA',size=1.12),new=dict(col='58CDE8',top='starlet',size=.74))
def plate(txt,f=1,y=-46,col='7A2E4A',w=92):
    """name plate across the belly for man(body=...)"""
    def g(c): c.save(); c.rotate(-.10*f); rr(c,-w/2+4,y-22,w,46,9); out(c,col,6); c.scale(f,1); text(c,txt,34,4*f,y-37,'FFE9A8',1,900,ltr=True); c.restore()
    return g
def sack(c,x,y,s=1,rot=0,op=0,t=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); w=5*math.sin(t*3); c.move_to(-34,-196); c.curve_to(-150,-150,-190-w,10,-110,16); c.line_to(110,16); c.curve_to(190+w,10,150,-150,34,-196); c.close_path(); out(c,'6A5A86',9)
    for a,b,r in((-60,-70,-.2),(56,-40,.15)): c.save(); c.translate(a,b); c.rotate(r); rr(c,-26,-24,52,48,6); out(c,'8E7CAE',5); c.restore()
    if op: ell(c,0,-196,60,20); out(c,'2A2140',7)
    else: c.move_to(-34,-196); c.curve_to(-70,-250,-30,-262,0,-232); c.curve_to(30,-262,70,-250,34,-196); c.close_path(); out(c,'6A5A86',8); bar(c,-36,-198,36,-198,10,'F0C860')
    c.restore()
def sorrow(c,k,x,y,s=1,a=1,t=0):
    """bubble with a hard day in it: 0 broken heart, 1 tear, 2 rain cloud, 3 torn paper, 4 lonely chair"""
    c.save(); c.translate(x,y); c.rotate(.12*math.sin(t*2+k)); c.scale(s,s); c.push_group(); glow(c,0,0,120,'8FA8FF',.35); ell(c,0,0,66,66); c.set_source_rgba(.16,.18,.36,.82); c.fill_preserve(); c.set_source_rgba(.75,.82,1,.8); c.set_line_width(5); c.stroke()
    if k==0: heart(c,0,8,1.25); c.move_to(2,-14); c.line_to(-9,2); c.line_to(7,10); c.line_to(-3,30); stroke(c,'28203A',7)
    if k==1: c.move_to(0,-40); c.curve_to(8,-14,26,0,26,14); c.curve_to(26,42,-26,42,-26,14); c.curve_to(-26,0,-8,-14,0,-40); c.close_path(); out(c,'7CC8F5',5)
    if k==2: [(ell(c,p,q,r,r),fill(c,'AEB6CC')) for p,q,r in((-20,-8,17),(4,-18,22),(24,-6,16),(2,-4,20))]; [bar(c,-18+18*i,20,-22+18*i,38,4,'7CC8F5') for i in range(3)]
    if k==3: c.move_to(-26,-34); c.line_to(22,-38); c.line_to(26,2); c.line_to(10,-6); c.line_to(2,10); c.line_to(-10,0); c.line_to(-24,8); c.close_path(); out(c,'F4F0E4',5); c.move_to(-20,20); c.line_to(-8,12); c.line_to(4,24); c.line_to(18,10); c.line_to(26,18); c.line_to(24,38); c.line_to(-20,36); c.close_path(); out(c,'F4F0E4',5)
    if k==4: bar(c,-20,38,-20,-38,8,'C98A4E'); bar(c,22,38,22,2,8,'C98A4E'); bar(c,-20,2,22,2,10,'C98A4E'); bar(c,-20,-18,-6,-18,5,'C98A4E')
    ell(c,-26,-30,14,9); fill(c,'FFFFFF',.35); c.pop_group_to_source(); c.paint_with_alpha(cl(a)); c.restore()
def firework(c,x,y,u,col,s=1,n=22,seed=1):
    if u<0:
        if u>-.7: yy=y+900*(-u/.7)**1.5; [(ell(c,x,yy+i*16,6-i*.6,9),fill(c,'FFE9B0',.9-i*.1)) for i in range(8)]
        return
    if u>2: return
    k=1-math.exp(-3.4*u); a=(1-u/2)**1.3; glow(c,x,y,340*s*(.6+k*.5),col,.42*a+.3*math.exp(-9*u)); q=random.Random(seed)
    for i in range(n):
        an=i*2*math.pi/n+q.random()*.2; r=(200+70*q.random())*s
        for j in range(5): kk=1-math.exp(-3.4*max(0,u-.05*j)); ell(c,x+r*kk*math.cos(an),y+r*kk*math.sin(an)+70*u*u*s,(7.5-1.2*j)*s,(7.5-1.2*j)*s); fill(c,'FFFFFF' if j==0 and u<.6 else col,a*(1-.17*j))
        if i%2: ell(c,x+r*.55*k*math.cos(an+.1),y+r*.55*k*math.sin(an+.1)+60*u*u*s,5*s,5*s); fill(c,'FFF3C0',a)
FWC=('FFD24A','FF7FA8','7FE0FF','A8F08A','C9A0FF','FF9A5A')
def show(c,u,n=9,gap=.42,seed=4,y0=330,y1=820,s=1):
    q=random.Random(seed)
    for i in range(n): firework(c,q.randint(120,960),q.randint(y0,y1),u-i*gap,FWC[i%6],s*(.8+.5*q.random()),22,i)
def clockface(c,x,y,r,h,m,num=1):
    ell(c,x,y,r,r); out(c,'FFF3CE',max(5,r*.09)); [(c.save(),c.translate(x,y),c.rotate(i*math.pi/6),c.move_to(0,-r*.84),c.line_to(0,-r*(.66 if i%3==0 else .74)),stroke(c,INK,r*(.075 if i%3==0 else .04)),c.restore()) for i in range(12)]
    for a,l,w,cc in(((h+m/60)/12,.48,.10,INK),(m/60,.70,.065,'B3263A')): c.save(); c.translate(x,y); c.rotate(a*2*math.pi); c.move_to(0,r*.12); c.line_to(0,-r*l); stroke(c,cc,r*w); c.restore()
    ell(c,x,y,r*.08,r*.08); fill(c,INK)
def nycity(c,t,m=56,lit=.55,k=0,h=11,tower=1):
    """New Year's city below a hill, seen at night; m = minutes on the clock, lit = share of lit windows, k = party colours 0..1"""
    sky(c,mix('0C1038','1B1450',k),mix('5A3F86','B0558C',k)); stars(c,t,80); q=random.Random(12); glow(c,540,1330,760,'FFB45A',.34+.12*k)
    for Lr,col in((0,'2C2A62'),(1,'211E4E'),(2,'171439')):
        x=-260
        while x<1360:
            w,hh=q.randint(80,150),q.randint(170,430)-Lr*50; y=1330+Lr*45; c.rectangle(x,y-hh,w,hh+300); fill(c,col); z=q.random(); 
            if z<.3: c.move_to(x,y-hh); c.line_to(x+w/2,y-hh-60); c.line_to(x+w,y-hh); c.close_path(); fill(c,col)
            for a in range(int(w//30)):
                for b in range(int(hh//44)):
                    z=q.random(); 
                    if z<lit: c.rectangle(x+9+a*30,y-hh+16+b*44,15,22); fill(c,('FFD777','FFE9B0','FFB86A')[int(z*30)%3],.92)
            x+=w+8
    if tower:
        c.rectangle(700,820,150,700); out(c,'3A3470',7); c.move_to(684,824); c.line_to(775,650); c.line_to(866,824); c.close_path(); out(c,'5A3A78',7); glow(c,775,920,190,'FFE6A0',.55); clockface(c,775,920,62,h,m); [(rr(c,745+34*(i%2),1030+80*(i//2),22,40,10),fill(c,'FFD777')) for i in range(6)]
def hill(c,t,sl=0,y=1500):
    p=C.LinearGradient(0,y-30,0,1950); p.add_color_stop_rgb(0,*hx('4A6A8E')); p.add_color_stop_rgb(1,*hx('141A3E')); f=lambda x:y+10*math.sin(x*.009)+sl*(540-x); c.move_to(-400,f(-400)); [c.line_to(x,f(x)) for x in range(-400,1600,30)]; c.line_to(1600,2900); c.line_to(-400,2900); c.close_path(); c.set_source(p); c.fill()
    q=random.Random(3)
    for i in range(70): x=q.randint(-300,1400); yy=f(x)+30+i*7; c.move_to(x,yy); c.line_to(x+5*math.sin(t*2+i),yy-22-i*.2); c.set_source_rgba(.62,.8,.95,.45); c.set_line_width(5); c.set_line_cap(1); c.stroke()
# ---- The broken wing: wild goose, autumn cliff
def _braid(c,k,t,w,i):
    q=14*math.sin(t*4.5)*(1+w)-60*w
    for j in range(5): a=j/4; ell(c,-62-26*a+q*a*1.1-30*w*a,18+34*j-22*w*j,22-2.4*j,22-1.6*j); out(c,_fz(k,'hair',i),7)
    ell(c,-88+q*1.1-30*w,172-92*w,11,11); out(c,'F5C83A',5)
def _braidm(c,k,t,w,i): c.move_to(-63,14); c.curve_to(-76,-82,58,-92,62,-22); c.curve_to(34,-46,10,-50,-14,-46); c.curve_to(-36,-40,-48,-14,-63,14); out(c,_fz(k,'hair',i),7)
TOPB['braid']=_braid; TOPM['braid']=_braidm
CAST.update(suri=dict(col='E8649C',top='braid',hair='4A2440',size=.98))
def wing(c,ln,fold=0,col='8FA6C8',s=1,w=9):
    """feathered wing from the shoulder at 0,0 pointing along +x; fold 0 open .. 1 closed"""
    n=6; L_=ln*(1-.42*fold); c.move_to(-10,-26); c.curve_to(L_*.3,-52,L_*.7,-44,L_,-14)
    for i in range(n): a=1-i/n; b=1-(i+1)/n; x0,x1=L_*a,L_*b; y0=(-14+30*(1-a)) if i==0 else 26+44*math.sin(math.pi*(1-a)); y1=26+44*math.sin(math.pi*(1-b)); c.curve_to(x0+10,y0+46*(1-.5*fold),x0-L_*.10,y1+52*(1-.4*fold),x1,y1)
    c.close_path(); out(c,col,w); 
    for i in range(1,5): a=i/5.4; c.move_to(L_*a,-22); c.curve_to(L_*a+6,4,L_*(a-.02),24,L_*(a-.05),46); c.set_source_rgba(.15,.18,.35,.35); c.set_line_width(6); c.stroke()
def goose(c,x,y,s=1,f=1,pose='sit',fl=0,mood='calm',wrap=0,scarf=None,op=0,t=0,rot=0,rim=None,col='F4EFE6',wc='8FA6C8',shadow=1,hd=0,wl=230):
    """pose sit | stand | fly; y = ground under it (fly: body centre); fl = wing angle for fly (-1..1); op 0..1 opens the wings when sitting"""
    fly_=pose=='fly'; c.save(); c.translate(x,y); 
    if shadow and not fly_: [(ell(c,0,4,(130-16*i)*s,(17-3*i)*s),fill(c,'0A0A20',.09)) for i in range(4)]
    c.scale(s*f,s); c.rotate(rot); by=0 if fly_ else -62 if pose=='sit' else -112; c.translate(0,by)
    def wg(q,far):
        c.save(); c.translate(10 if fly_ else 26,-22)
        if fly_: c.scale(-1,1); c.rotate(-.25); c.save(); c.scale(1,1); c.rotate(1.15*fl+(.22 if far else 0)); wing(c,wl*(.92 if far else 1),0,mix(wc,'3A4468',.35) if far else wc); c.restore()
        else: c.scale(-1,1); c.rotate(-.08-op*(.95+.18*math.sin(t*9)*op)); wing(c,L(170,wl,op),1-op,mix(wc,'3A4468',.35) if far else wc)
        c.restore()
    if fly_ or op>.05: wg(1,1)
    if pose=='stand': [(c.move_to(q,40),c.line_to(q+4,104),c.line_to(q+26,108),stroke(c,INK,20),c.move_to(q,40),c.line_to(q+4,104),c.line_to(q+26,108),stroke(c,'F0933A',10)) for q in(-14,20)]
    c.move_to(-86,-8); c.line_to(-150,-34); c.line_to(-140,2); c.line_to(-86,24); c.close_path(); out(c,mix(col,'8FA6C8',.4),8)
    if rim: ell(c,0,0,104,68); fill(c,rim,.45)
    ell(c,0,0,96,60); out(c,col,9)
    nx,ny=(150,-20) if fly_ else (96,-128+16*hd) ; nk=[(62,-14),(108,-24),(nx,ny)] if fly_ else [(56,-20),(108,-52+10*hd),(nx-16,ny+10)]; tube(c,nk,34,col,rim,ow=8)
    if scarf: tube(c,[(76,-46 if not fly_ else -26),(104,-34 if not fly_ else -4)],20,scarf,None,ow=6); q=math.sin(t*8)*12; tube(c,[(84,-32),(40,-10+q),(2,14-q)] if not fly_ else [(84,-6),(30,40+q),(-40,44-q)],16,scarf,None,ow=6)
    c.save(); c.translate(nx,ny); c.rotate(.28*hd); c.move_to(26,-8); c.line_to(80,6+(6 if mood in('cry','open') else 0)); c.line_to(26,20); c.close_path(); out(c,'F0933A',7); ell(c,0,0,38,35); out(c,col,8); ell(c,-14,6,15,12); fill(c,mix(col,'8FA6C8',.35))
    if mood=='sleep' or (t*.33+x*.01)%1>.96: c.move_to(2,-6); c.curve_to(7,2,17,2,22,-6); stroke(c,INK,5)
    elif mood=='happy': c.move_to(2,-2); c.curve_to(7,-12,17,-12,22,-2); stroke(c,INK,6)
    else:
        ell(c,12,-7,8,10); fill(c,INK); ell(c,15,-11,3,3); fill(c,'FFFFFF')
        if mood in('sad','cry'): c.move_to(0,-20); c.line_to(20,-28); stroke(c,INK,5)
        if mood=='angry': c.move_to(0,-28); c.line_to(22,-18); stroke(c,INK,5)
    c.restore()
    if wrap: c.save(); c.translate(24,-20); c.scale(-1,1); c.rotate(-.05); wing(c,170,.9,wc); c.restore(); tube(c,[(-46,-46),(-26,10),(-30,54)],20,scarf_c(wrap),None,ow=6); tube(c,[(6,-58),(18,0),(8,58)],20,scarf_c(wrap),None,ow=6); tube(c,[(-30,-14),(-62,20),(-58,56)],14,scarf_c(wrap),None,ow=5)
    elif wrap is None: c.save(); c.translate(20,-10); c.scale(-1,1); c.rotate(-.85); wing(c,190,.25,wc); c.restore()
    else: wg(1,0)
    c.restore()
scarf_c=lambda w:w if isinstance(w,str) else '3F7FE0'
def flock(c,x,y,s,t,n=7,f=1,col='3A3558'):
    for i in range(n):
        r=(i+1)//2; q=-1 if i%2 else 1; px=x-f*r*84*s; py=y+q*r*46*s*(.6 if q<0 else 1)+8*math.sin(t*2+i); w=math.sin(t*7-r*.7); c.save(); c.translate(px,py); c.scale(f*s,s); ell(c,0,0,26,9); fill(c,col); c.move_to(14,-3); c.line_to(44,-6); c.set_source_rgb(*hx(col)); c.set_line_width(8); c.set_line_cap(1); c.stroke()
        for z in(0,1): c.move_to(8,-2); c.curve_to(2,-20*w-8*z,-12,-46*w-8*z,-26,-52*w); c.curve_to(-20,-20*w,-14,-6,-12,2); c.close_path(); fill(c,col)
        c.restore()
CSKY=dict(gold=('E8743F','FFDFA0'),grey=('6E7FA0','D4CFD6'),storm=('1E1A48','6A6A9E'),dawn=('6A8AD8','FFD2C0'))
def cliffs(c,t,m='gold',sx=0,edge=760,leaf=1):
    """high cliff over the sea; the ground ends at x=edge"""
    snow_=m in('storm','dawn'); sky(c,*CSKY[m])
    if m=='gold': sun(c,820,980,120,t,'FFC04A')
    if m=='dawn': sun(c,840,860,96,t,'FFE07A')
    a,b=dict(gold=('D9866A','F6C48A'),grey=('6A7A98','9CA6BC'),storm=('2A2C5E','474C82'),dawn=('7FA0DC','F0C8D0'))[m]
    for i,(y0,am,col) in enumerate(((1090,190,mix(a,b,.5)),(1180,130,a))): c.move_to(-400,1500); [c.line_to(x,y0-am*abs(math.sin(x*.0045+i*2))-.3*am*math.sin(x*.013+i)) for x in range(-400,1600,24)]; c.line_to(1600,1500); c.close_path(); fill(c,col,.75)
    p=C.LinearGradient(0,1240,0,1950); p.add_color_stop_rgb(0,*hx(b)); p.add_color_stop_rgb(1,*hx(mix(a,'1E2A50',.45))); c.rectangle(-400,1250,2000,1500); c.set_source(p); c.fill()
    for i in range(16): x=(i*151+t*22)%1700-300; y=1280+i*37; c.move_to(x,y); c.curve_to(x+26,y-7,x+60,y-7,x+88,y); c.set_source_rgba(1,1,1,.35); c.set_line_width(5); c.set_line_cap(1); c.stroke()
    top,lo,gr=dict(gold=('C98A3E','7A4A34','D9A24A'),grey=('8E8A5E','5A4E52','A09A6A'),storm=('C4CEF0','4A4A7A','E6ECFF'),dawn=('F6F4FF','8A8AB8','FFFFFF'))[m]
    c.move_to(-500,1535); [c.line_to(x,1530+8*math.sin(x*.012)) for x in range(-500,int(edge)-20,30)]; c.curve_to(edge+30,1530,edge+34,1575,edge+6,1610); c.line_to(edge-30,1760); c.line_to(edge+6,1880); c.line_to(edge-50,2060); c.line_to(edge-10,2700); c.line_to(-500,2700); c.close_path(); out(c,lo,9)
    c.move_to(-500,1535); [c.line_to(x,1530+8*math.sin(x*.012)) for x in range(-500,int(edge)-20,30)]; c.curve_to(edge+30,1530,edge+34,1575,edge+6,1610); c.curve_to(edge-60,1690,edge-160,1640,edge-260,1720); c.curve_to(edge-420,1690,edge-560,1790,-500,1760); c.close_path(); fill(c,top)
    q=random.Random(4)
    for i in range(24): x,y=q.randint(-400,int(edge)-60),q.randint(1780,2100); c.move_to(x,y); c.line_to(x+q.randint(40,120),y+q.randint(-10,10)); c.set_source_rgba(0,0,0,.18); c.set_line_width(7); c.stroke()
    if not snow_:
        for i in range(46): x=q.randint(-400,int(edge)-30); y=1540+q.randint(0,90); w=10*math.sin(t*3+x*.03); c.move_to(x,y); c.curve_to(x+2,y-16,x+w*.6,y-28,x+w+6,y-40); c.set_source_rgb(*hx(gr)); c.set_line_width(6); c.set_line_cap(1); c.stroke()
    if leaf==1: tree(c,40,1540,.86,t,0,'o',0)
    if leaf==0:
        for a_,w,ln in((0,46,300),): bar(c,40,1545,60,1160,44,'6A4A44')
        for x0,y0,x1,y1,w in((58,1240,-90,1000,22),(60,1200,190,960,22),(62,1160,70,900,20),(-20,1110,-130,1060,12),(130,1070,240,1060,12),(68,1010,140,870,12),(-60,1050,-40,900,12)): bar(c,x0,y0,x1,y1,w,'6A4A44')
        if snow_: [(ell(c,x,y,w,10),fill(c,'FFFFFF')) for x,y,w in((-60,1040,40),(150,1010,40),(72,930,24),(200,1050,34))]
def gust(c,t,a=.6,n=7,y0=700,y1=1500,col='FFFFFF'):
    for i in range(n): z=(t*.75+i*.37)%1; x=-300+1700*z; y=y0+(i*211)%(y1-y0); c.move_to(x,y); c.curve_to(x+90,y-26,x+180,y+20,x+270,y-6); c.curve_to(x+330,y-26,x+330,y-70,x+296,y-66); c.set_source_rgba(*hx(col),a*math.sin(math.pi*z)); c.set_line_width(7); c.set_line_cap(1); c.stroke()
# ---- The last seat: flooded street at night, rowing boat, blanket, dawn
def _wbeard(c,k,t,w,i): c.move_to(-52,4); c.curve_to(-54,112,66,122,80,-2); c.curve_to(72,44,44,58,18,58); c.curve_to(-10,58,-36,42,-52,4); c.close_path(); out(c,_fz(k,'hair',i),6); c.move_to(-60,-28); c.curve_to(-66,-88,58,-100,66,-38); c.line_to(92,-32); c.curve_to(62,-18,-20,-22,-60,-28); c.close_path(); out(c,k.get('hat','4E5E7E'),8); c.move_to(-60,-30); c.curve_to(-20,-44,30,-48,66,-40); stroke(c,mix(k.get('hat','4E5E7E'),'000000',.3),7)
def _vest(c): rr(c,-40,-134,80,104,18); out(c,'F58A2A',7); c.rectangle(-37,-96,74,16); fill(c,'FFF3B8'); c.move_to(0,-132); c.line_to(0,-32); stroke(c,INK,5)
TOPF['oldcap']=_wbeard
CAST.update(otto=dict(col='B07CC6',top='oldcap',hair='F4F1EC',hat='3E4E78',size=1.04),nia=dict(col='7FE0B8',top='hood',hat='F5C83A',size=.70),dane=dict(col='5B8FD8',top='capt',hat='2B3A5E',size=1.0),
 maro=dict(col='E07A5A',top='tuft',hair='3A2620',size=.96),ebba=dict(col='F0B0C8',top='bun',size=.92))
FSKY=dict(night=('0A1230','2C3E6C'),dawn=('5C78C8','FFC9A0'))
def house2(c,x,y,w,h,col,roof,lit=0,chim=0,win=2):
    c.rectangle(x-w/2,y-h,w,h+500); out(c,col,9); c.move_to(x-w/2-34,y-h+6); c.line_to(x-w*.28,y-h-110); c.line_to(x+w*.28,y-h-110); c.line_to(x+w/2+34,y-h+6); c.close_path(); out(c,roof,9)
    for i in range(win): X=x-w/2+w*(i+.5)/win; lit and glow(c,X,y-h*.55,170,'FFC766',.4); rr(c,X-38,y-h*.75,76,96,8); out(c,'FFDF8C' if lit else '2A3558',8); c.move_to(X,y-h*.75); c.line_to(X,y-h*.75+96); stroke(c,INK,5)
def floodsky(c,t,m='night',k=0):
    sky(c,mix(FSKY['night'][0],FSKY['dawn'][0],k),mix(FSKY['night'][1],FSKY['dawn'][1],k))
    if k>.3: sun(c,760,1090,110*k,t,'FFD070')
    for x,y,s in((120,260,2.1),(520,190,2.4),(920,300,2.0),(330,430,1.5),(800,470,1.6)): cloud(c,x+30*math.sin(t*.2+x),y,s*(1-.25*k),mix('26335C','FFD9C4',k))
    q=random.Random(9)
    for i in range(11): x=-120+i*130; h=q.randint(130,300); col=mix('18224A','8C7FB4',k); c.rectangle(x,1240-h,118,h+300); fill(c,col); c.move_to(x-10,1240-h); c.line_to(x+59,1240-h-62); c.line_to(x+128,1240-h); c.close_path(); fill(c,mix('121A3C','75689E',k))
def flood(c,y,t,k=0,a=1,front=1):
    swell(c,y,t,12,130,1.7,0,mix('2C4A7E','6F9FD0',k),mix('0E1A3C','3E5A94',k),.6)
def rboat(c,x,y,s,rot,t,ppl=None,col='C8553A',front=None):
    """big rowing boat seen from the side; ppl(c) sit in it (their floor = 0), rim hides their legs"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.move_to(-380,-92); c.curve_to(-300,-66,300,-66,380,-96); c.line_to(330,-40); c.line_to(-330,-40); c.close_path(); out(c,'5A2E24',8); ppl and ppl(c)
    c.move_to(-392,-100); c.curve_to(-300,-60,300,-60,396,-106); c.curve_to(372,40,300,96,210,100); c.line_to(-220,100); c.curve_to(-320,92,-372,30,-392,-100); c.close_path(); out(c,col,10); c.move_to(-384,-70); c.curve_to(-300,-28,300,-28,386,-76); stroke(c,'FFE9C0',13); front and front(c); c.restore()
def oar(c,x,y,a,ln=330): c.save(); c.translate(x,y); c.rotate(a); bar(c,-90,0,ln,0,13,'C98A4E'); ell(c,ln+44,0,62,21); out(c,'C98A4E',8); c.restore()
def blanket(col='F0B45A',w=1): return lambda c:(c.move_to(-46*w,-150),c.curve_to(-20,-176,20,-176,46*w,-150),c.curve_to(76*w,-80,74*w,-20,66*w,34),c.line_to(-66*w,34),c.curve_to(-74*w,-20,-76*w,-80,-46*w,-150),c.close_path(),out(c,col,8),[(c.move_to(-60*w,q),c.line_to(60*w,q),c.set_source_rgba(1,1,1,.45),c.set_line_width(7),c.stroke()) for q in(-96,-60,-6)])
# ---- The volcano bell: village under a volcano, bell frame, lava
CAST.update(timo=dict(col='D6D94E',top='tuft',hair='5A3322',size=.76),sela=dict(col='4FB9C4',top='bun',size=.98),gorr=dict(col='E0704A',top='flat',size=1.14),lume=dict(col='B59CEB',top='tail',size=.95),fenn=dict(col='6FBF6A',top='bearded',hair='8A5A38',size=1.0))
def volcano(c,t,k=0,heat=0,er=0):
    """sky and volcano; k 0 dusk .. 1 night, heat = glow in the crater, er = eruption strength"""
    sky(c,mix(mix('7A4A8C','141238',k),'5A1A2E',.55*er),mix(mix('FFB37A','4A3A70',k),'FF7A3A',.7*er)); stars(c,t,int(70*k)) if k>.3 else None
    cx,cy=690,760; glow(c,cx,cy,620,'FF6A2A',.75*max(heat*.6,er)); q=random.Random(4)
    for i in range(12): z=(t*(.07+.10*er)+i/12)%1; r=50+170*z; x=cx-240*z*(1+.3*math.sin(i)); y=cy-20-600*z; ell(c,x+18*math.sin(t+i),y,r,r*.8); fill(c,mix(mix('9A86A8','4A4468',k),'5A2A38',.7*er),(.20+.42*max(heat,er))*(1-z))
    if er>0:
        for i in range(34): a=q.uniform(-.95,.95); v=q.uniform(520,1000); u=(t*.75+q.random())%1; x=cx+v*math.sin(a)*u*1.1; y=cy-v*math.cos(a)*u*1.5+1150*u*u; glow(c,x,y,46,'FF8A3A',.6*er*(1-u*.6)); ell(c,x,y,9+6*(i%3)*.6,9+5*(i%3)*.6); fill(c,('FFD36A','FF8A3A','FFF0B0')[i%3],er)
        for an,sc in((-.55,.5),(.55,.55),(-.3,.78),(.3,.72),(0,1)):
            c.save(); c.translate(cx,cy+10); c.rotate(an+.05*math.sin(t*7+an*9))
            for w,cc in((58,'FF6A2A'),(34,'FFB03A'),(13,'FFF0A0')): h=(330+46*math.sin(t*13+an*20))*er*sc*(.72+.28*(w/58)); w*=.6+.4*sc; c.move_to(-w*.8,0); c.curve_to(-w*1.1,-h*.35,-w*.5,-h*.7,w*.35*math.sin(t*9+an*7),-h); c.curve_to(w*.7,-h*.7,w*1.1,-h*.35,w*.8,0); c.close_path(); fill(c,cc,.93)
            c.restore()
    for off,am,col in((0,150,'6A4A80'),(300,110,'57407A')): c.move_to(-400,1500); [c.line_to(x,1290-am*abs(math.sin(x*.0042+off))) for x in range(-400,1500,25)]; c.line_to(1500,1500); c.close_path(); fill(c,mix(col,'22203F',.75*k))
    p=C.LinearGradient(300,0,1100,0); a=mix('8A5A78','2E2646',.8*k); p.add_color_stop_rgb(0,*hx(mix(a,'FFFFFF',.10))); p.add_color_stop_rgb(1,*hx(mix(a,'100A20',.4))); c.move_to(120,1520); c.curve_to(420,1300,540,980,cx-86,cy+4); c.curve_to(cx-40,cy+34,cx+40,cy+34,cx+86,cy+4); c.curve_to(840,980,960,1300,1290,1520); c.close_path(); c.set_source(p); c.fill_preserve(); stroke(c,INK,9)
    if heat>.05 or er>0:
        g=max(heat*.5,er)
        for x1,x2,x3,w,l in((670,600,640,20,1),(720,790,770,16,.85),(690,700,560,12,.65)): c.save(); c.rectangle(0,cy-20,1300,30+760*l*g); c.clip(); c.move_to(cx+(x1-cx)*.7,cy+18); c.curve_to(x1,980,x2,1100,x3,1480); c.set_line_cap(1); [(c.set_source_rgba(*hx(cc),aa),c.set_line_width(ww),c.stroke_preserve()) for cc,aa,ww in(('FF5A1E',.4,w*3),('FF7A2A',1,w*1.4),('FFD36A',1,w*.6))]; c.new_path(); c.restore()
    ell(c,cx,cy+8,84,17); fill(c,mix('3A2438','FF9A3A',max(heat,er)))
def bellframe(c,x,y,a=0,s=1):
    """wooden frame with a big bell; a = swing angle; returns the rope end (world)"""
    c.save(); c.translate(x,y); c.scale(s,s); [bar(c,q*150,0,q*118,-600,30,'8A5A3A') for q in(-1,1)]; bar(c,-160,-590,160,-590,34,'9A6642'); c.move_to(-215,-600); c.line_to(0,-730); c.line_to(215,-600); c.close_path(); out(c,'A8483C',9); bar(c,-140,-140,140,-140,18,'7A4E30')
    c.translate(0,-572); c.rotate(a); c.save(); c.rotate(-a*.6); bar(c,0,120,0,196,10,'5A3A2A'); ell(c,0,204,20,20); out(c,'6A4A2A',7); c.restore(); c.move_to(-24,14); c.curve_to(-66,24,-60,120,-98,166); c.line_to(98,166); c.curve_to(60,120,66,24,24,14); c.close_path(); out(c,'F0B93A',10); rr(c,-108,154,216,26,12); out(c,'E09A2A',8); c.move_to(-34,48); c.curve_to(-48,80,-46,110,-62,140); stroke(c,'FFF0B0',9); c.restore()
def village(c,t,k=0,heat=0,er=0,lit=1,bx=None,ba=0,quake=0):
    volcano(c,t,k,heat,er); hot=max(heat*.4,er)
    for x,w,h,cc,rc in((60,250,260,'D9A27A','A8483C'),(330,190,190,'C98A8A','7A4A6A'),(1010,250,240,'D9B07A','8A4A3A')): house2(c,x,1500,w,h,mix(mix(cc,'4A3A60',.6*k),'FF7A3A',.18*hot),mix(rc,'2E2444',.6*k),lit,0,2)
    p=C.LinearGradient(0,1480,0,1950); p.add_color_stop_rgb(0,*hx(mix(mix('D69A72','5A4872',.8*k),'FF7A3A',.35*hot))); p.add_color_stop_rgb(1,*hx(mix(mix('8A5048','241E3E',.8*k),'8A2A1E',.3*hot))); c.move_to(-400,1505); [c.line_to(x,1500+7*math.sin(x*.011)) for x in range(-400,1500,30)]; c.line_to(1500,2700); c.line_to(-400,2700); c.close_path(); c.set_source(p); c.fill_preserve(); stroke(c,INK,8)
    q=random.Random(6); [(ell(c,q.randint(-300,1400),q.randint(1540,2100),q.randint(16,46),q.randint(6,13)),fill(c,'000000',.10)) for _ in range(26)]
    if bx is not None: bellframe(c,bx,1580,ba)
def ash(c,t,n=40):
    q=random.Random(8)
    for i in range(n): x=(q.randint(0,1200)-60*t+30*math.sin(t+i))%1200-60; y=(q.randint(0,2000)+t*(70+60*q.random()))%2000-40; ell(c,x,y,4+3*(i%3),4+2*(i%3)); fill(c,('6A5A66','FFB06A')[i%5==0],.8)
