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
    elif mood=='shock': eyes(21); br(-1,-34,-36); br(1,-34,-36); ell(c,X,Y+34,9,13); out(c,'7A2038',5)
    elif mood=='joy': [ar(X+q*22,Y+2,12,-15) for q in(-1,1)]; c.move_to(X-20,Y+18); c.curve_to(X-16,Y+48,X+16,Y+48,X+20,Y+18); c.close_path(); out(c,'8E2430',5)
    elif mood=='brave': eyes(14); br(-1,-26,-18); br(1,-26,-18); ar(X,Y+26,13,4)
    else: eyes(); ar(X,Y+24,14,12)
def man(c,who,x,y,s=1,f=1,hip=150,lean=0,lf=(-26,0),rf=(26,0),lh=(-24,120),rh=(24,120),mood='smile',t=0,look=(0,0),tilt=0,rim=None,ice=0,back=0,ha=(1.5,1.5),op=1,wind=0,shadow=1,scarf=None):
    """x,y ground; feet from ground, hands from the shoulder; ice 0..1 frosts the body; wind bends hair and scarf"""
    k=CAST[who]; s*=k.get('size',1); col=mix(k['col'],'8CCBF5',min(1,1.02*ice)); L,A,W=88,72,46; c.save(); c.translate(x,y)
    if shadow: [(ell(c,6,6,(105-14*i)*s,(17-3*i)*s),fill(c,'0A0A20',.09)) for i in range(4)]
    c.scale(s*f,s); b=math.sin(t*2.4+len(who))*(1-ice); hp=(0,-hip+2*b); sh=(hp[0]+150*math.sin(lean),hp[1]-150*math.cos(lean))
    def leg(q,ft):
        e,q2=ik((hp[0]+q,hp[1]),ft,L,L,-1); tube(c,[(hp[0]+q,hp[1]),e,(q2[0],q2[1]-14)],36,col,rim); c.move_to(q2[0]-10,q2[1]-12); c.line_to(q2[0]+22,q2[1]-10)
        for w,cc in((42,INK),(26,col)): c.move_to(q2[0]-6,q2[1]-13); c.line_to(q2[0]+20,q2[1]-11); c.set_source_rgb(*hx(cc)); c.set_line_width(w-6); c.set_line_cap(1); c.stroke()
    def arm(h,a):
        p=(sh[0],sh[1]+22); e,q=ik(p,(p[0]+h[0],p[1]+h[1]),A,A,1); tube(c,[p,e,q],28,col,rim); hand(c,q[0],q[1],a,col,rim,op)
    leg(-9,lf); arm(lh,ha[0]); 
    if back: arm(rh,ha[1])
    leg(9,rf); tube(c,[(hp[0],hp[1]-4),((hp[0]+sh[0])/2-6,(hp[1]+sh[1])/2),(sh[0],sh[1]+8)],W,col,rim)
    c.save(); c.translate(sh[0]+18*math.sin(lean),sh[1]-52); c.rotate(tilt+lean*.45); r=64
    if k['top']=='tail': q=16*math.sin(t*5)*(1+wind); c.move_to(-46,-24); c.curve_to(-92-30*wind,-60+q*.4,-128-46*wind,-20+q,-112-50*wind,34+q-50*wind); c.curve_to(-96-20*wind,14+q,-74,10,-46,10); c.close_path(); out(c,mix('A8486F','D8F0FF',.6*ice),8)
    if k['top']=='bun': ell(c,-20,-74,27,25); out(c,mix('E9E9F2','D8F0FF',.6*ice),8)
    if rim: ell(c,0,0,r+13,r+13); fill(c,rim,.5)
    ell(c,0,0,r+4,r+4); fill(c,INK); p=C.RadialGradient(-22,-26,6,0,0,r); p.add_color_stop_rgb(0,*hx(mix(col,'FFFFFF',.55))); p.add_color_stop_rgb(.45,*hx(col)); p.add_color_stop_rgb(1,*hx(mix(col,'1C1440',.34))); ell(c,0,0,r-4,r-4); c.set_source(p); c.fill()
    if k['top']=='sprout':
        q=.22*math.sin(t*4)-.9*wind; c.save(); c.translate(-4,-r+2); c.rotate(q); c.move_to(0,6); c.curve_to(2,-14,-4,-26,0,-44); stroke(c,INK,15); c.move_to(0,6); c.curve_to(2,-14,-4,-26,0,-44); stroke(c,mix('5FA545','A5D8F7',.85*ice),7)
        for z in(-1,1): c.save(); c.translate(0,-42); c.rotate(z*.55-.1); ell(c,z*21,-5,23,12); out(c,mix('7CCB57','A5D8F7',.85*ice),6); c.restore()
        c.restore()
    if k['top']=='flat': c.move_to(-60,-24); c.curve_to(-66,-84,56,-92,66,-34); c.line_to(96,-28); c.curve_to(60,-16,-20,-20,-60,-24); c.close_path(); out(c,'4A5578',8)
    c.save(); face(c,mood,t,look); c.restore()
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
