from stick import *; import sys
L=lambda a,b,k:a+(b-a)*k
S=.75; X0,CW,RH,TOP=330,88,95,GY-570
def lv(n): return X0-44+CW*n, GY-RH*max(0,min(6,n))
def back_(c,t,m):
    if m=='storm':
        sky(c,'4E6278','A3B4BF'); [cloud(c,(x+t*30)%1300-100,y,z,'8493A2') for x,y,z in((100,300,1.7),(520,220,2),(980,330,1.7),(320,440,1.3),(800,470,1.3))]; hills(c,'8FAE92'); land(c,'6E9468','8FAE92','',t); grass(c,'547A50',t,0)
    else:
        sky(c,*(('6EC3EA','E4F5EC') if m=='day' else ('F0A868','FCE8C4') if m=='dusk' else ('86CDEB','FFF1D6'))); sun(c,210 if m=='clear' else 300,330,82,t); cloud(c,(t*14+500)%1300-100,330,1); cloud(c,(t*9+900)%1300-100,520,.7); hills(c); land(c,'8CC261','A9D27E',''); grass(c,'5E9A42',t)
def cliff(c,t,tr=1):
    if tr: tree(c,1010,TOP+4,.4,t)
    c.move_to(772,TOP); c.line_to(1700,TOP); c.line_to(1700,GY+30); c.curve_to(1200,GY+46,900,GY+40,752,GY+14); c.line_to(764,GY-150); c.line_to(752,GY-260); c.line_to(772,GY-420); c.close_path(); out(c,'C08A5E',8)
    r=random.Random(6)
    for i in range(22): x,y=r.randint(800,1600),r.randint(TOP+80,GY-20); c.move_to(x,y); c.line_to(x+r.randint(30,80),y+r.randint(-8,8)); c.line_to(x+r.randint(70,110),y+r.randint(14,34)); c.set_source_rgba(.35,.2,.12,.38); c.set_line_width(6); c.stroke()
    c.move_to(752,TOP+6)
    for i in range(16): x=752+i*62; c.curve_to(x+8,TOP+44+8*(i%2),x+50,TOP+44+8*(i%3),x+62,TOP+16)
    c.line_to(1744,TOP-16); c.line_to(766,TOP-16); c.curve_to(746,TOP-14,744,TOP,752,TOP+6); c.close_path(); out(c,'7DBB55',7)
ORD=[(i,j) for i in range(1,6) for j in range(i)]
def steps(c,n,u=9,first=0,gap=.2):
    """n stones; stones from `first` on drop in one after another, gap seconds apart"""
    for q,(i,j) in enumerate(ORD[:n]):
        z=9 if q<first else u-(q-first)*gap
        if z<0: continue
        block(c,X0+CW*(i-.5),GY+4-RH*j-150*(1-bounce(z,.45)),CW,RH,q)
def stand(c,who,x,y,face=1,**k): fig(c,who,x,y,k.pop('s',S),face,**k)
def climb(c,who,q,t,**k):
    """walk up the stairs, q = body level 0..6"""
    n=int(math.floor(q)); e=q-n; e2=ez(e); a=lv(n+1); b0,b1=lv(n),lv(n+2); mx=L(b0[0],b1[0],e2); my=L(b0[1],b1[1],ez(e*1.35))-26*math.sin(math.pi*e)
    bx=L((lv(n)[0]+lv(n+1)[0])/2,(lv(n+1)[0]+lv(n+2)[0])/2,e); by=L(lv(n)[1],lv(n+1)[1],e2); f=lambda p:((p[0]-bx)/S,(p[1]-by)/S); A,B=f(a),f((mx,my)); 
    if n%2: A,B=B,A
    fig(c,who,bx,by,S,1,198,A,B,t=t,**k); return bx,by
stone=lambda w=CW,h=RH,i=0:(lambda c:block(c,-8,34,w/S,h/S,i))
def b1(c,u,d):
    z=L(1.5,1.0,ez((u-2.3)/1.8)); c.translate(60,1700); c.scale(z,z); c.translate(-60,-1700); sh=u-1.75; shake(c,sh,12) if sh>0 else 0
    back_(c,u,'day'); cliff(c,u); k=cl(u/1.45); x=L(130,240,k); w=walk(u,7) if u<1.45 else dict(lf=(-40,0),rf=(40,0))
    dn=ez((u-1.45)/.22)*(1-ez((u-2.05)/.5)); 
    if sh>-.08: block(c,X0+44,GY+4-30*(1-bounce(max(0,sh+.08),.3)),CW,RH,0); puff(c,X0+44,GY,sh)
    up=ez((u-2.6)/.5)
    fig(c,'nabil',x,GY,S,1,L(188,140,dn)+4*math.sin(u*14)*(u<1.45),lh=(L(88,120,dn),L(70,110,dn)) if u<2.05 else (-50,120),rh=(L(110,125,dn),L(74,112,dn)) if u<2.05 else (L(60,-0,0),L(110,-20,ez((u-2.1)/.3)*(1-up)) ) if u<2.6 else (55,110),lean=L(-.1,.45,dn),tilt=-.05-.3*up,mood='hot' if u<2.1 else 'smile',t=u,look=.6*up,hold=stone() if sh<=-.08 else None,**w)
def b2(c,u,d):
    z=1.32; c.translate(520,1700); c.scale(z,z); c.translate(-520,-1700); back_(c,u+5,'day'); cliff(c,u+5,0); steps(c,1)
    fig(c,'nabil',215,GY,S,1,200,(-36,0),(36,0),mood='smile' if u<2.4 else 'sad',t=u,tilt=.12*ez((u-2.4)/.4))
    x=L(900,585,eout(u,1.3)); w=walk(u) if u<1.1 else {}; pt=ez((u-1.3)/.3)*(1-ez((u-2.1)/.3)); lh=u>2.1; b=9*math.sin(u*22)*lh
    fig(c,'zaki',x,GY+b*.5,S,1 if 1.2<u<2.1 else -1,205,rh=(L(L(45,85,pt),140,lh),L(L(110,-85,pt),40+b,lh)),lh=(L(-50,40,lh),110-40*lh),lean=-.1*lh,tilt=-.16*pt-.12*lh,mood='laugh' if lh else 'smile',t=u,look=.5*pt,**w)
    bubble(c,'One stone? Ha!',560,985,u-2.2,30,56)
def seat(c,x,y): rr(c,x-95,y-72,190,76,14); out(c,'8A5A38',7); rr(c,x-95,y-72,190,22,10); out(c,'E2574C',6)
def lounge(c,u,mood,arm=(62,0)): seat(c,190,1800); fig(c,'zaki',180,1800,.88,1,88,(120,0),(160,0),(-60,70),arm,-.18,-.08,mood,u,.3,glass)
SEG=[(1,3),(3,10),(10,15)]
def b3(c,u,d):
    D=d/3; n=min(2,int(u/D)); v=u-n*D; a,b=SEG[n]; m=('day','dusk','day')[n]; back_(c,u*2.4+n*5,m); cliff(c,u); gap=(D-.75)/(b-a); steps(c,b,v-.35,a,gap)
    q=min(b-1,a+max(0,int((v-.2)/gap))); col=ORD[q][0]-1; col0=ORD[max(0,q-1)][0]-1; f=(v-.2)/gap%1 if v>.2 else 0; f=1 if q==b-1 and v>.35+(b-a)*gap else f
    s=ez(f/.5) if col!=col0 and v>.2 else 1; p,p0=lv(col),lv(col0); x=L(p0[0],p[0],s)-6; y=L(p0[1],p[1],s)-50*math.sin(math.pi*s)*(col!=col0)
    r=math.sin(math.pi*cl(f)); done=v>.4+(b-a)*gap
    fig(c,'nabil',x,y,S,1,200-14*r,(-24,0),(22,0),lh=(L(70,95,r),L(70,10,r)) if not done else (-50,110),rh=(L(86,112,r),L(72,8,r)) if not done else (55,110),lean=.06+.1*r,mood='smile',t=u)
    [puff(c,X0+CW*(i-.5),GY-RH*j,v-.52-(k*gap)) for k,(i,j) in enumerate(ORD[a:b])]
    lounge(c,u,'laugh' if n!=1 else 'calm')
    dark=1-ez(v/.3) if n else 0; dark=max(dark,ez((v-D+.25)/.25) if n<2 else 0)
    if dark>0: c.set_source_rgba(.05,.07,.25,.55*dark); c.paint()
    c.identity_matrix(); pill(c,('Day 1','Day 15','Day 30')[n],ez(v*6))
def flash(c,z):
    if 0<z<.5: c.set_source_rgba(1,1,1,.75*math.exp(-9*z)); c.paint()
def bolt(c,z,x):
    if 0<z<.28: c.move_to(x,380); [c.line_to(x+a,380+b) for a,b in((-50,170),(5,165),(-60,400),(60,120),(10,125),(50,0))]; c.close_path(); out(c,'FFF2A8',6)
def b4(c,u,d):
    z=L(1.25,1.45,ez(u/d)); c.translate(230,1800); c.scale(z,z); c.translate(-140,-1800); back_(c,u,'storm'); bolt(c,u-1.05,520); cliff(c,u); steps(c,15); up=u-1.55
    wy=L(1890,1590,ez((u-.7)/(d-.7)))
    if up<0: 
        seat(c,190,1800); fig(c,'zaki',180,1800,.88,1,88,(120,0),(160,0),(-60,70),(62,0),-.18,-.08,'calm' if u<1.15 else 'shock',u,.3 if u<1.15 else -.3,glass)
    else:
        seat(c,190,1800); h,hp=jump(up,.7,70); g=ez(up/.25); fig(c,'zaki',L(180,330,g),1800-h,.88,1,L(88,200,g)+hp*.6,(L(120,-40,g),0),(L(160,40,g),0),(L(-60,-105,g),L(70,-40+14*math.sin(u*18),g)),(L(62,105,g),L(0,-40-14*math.sin(u*18),g)),mood='shock',t=u,look=.5*math.sin(u*5)*g)
        gx=230+60*up; ell(c,0,0,.1,.1); c.new_path(); c.save(); c.translate(gx,1800-120*up+330*up*up); c.rotate(up*6); glass(c) if up<.75 else 0; c.restore()
    water(c,wy,u,.8); rain(c,u); flash(c,u-1.05)
def b5(c,u,d):
    back_(c,u+5,'storm'); cliff(c,u); steps(c,15); t0,t1=1.0,4.9; wy=L(1500,1235,ez(u/(d-.8))); q=5.0*cl((u-t0)/(t1-t0)); pull=ez((u-t1)/.7)
    bk=ez((u-t1+.15)/.45); nx=L(L(880,925,ez((u-3.6)/.5)),1003,bk); wv=math.sin(u*9)
    # reaching hand
    near=ez((u-t1+.9)/.5)
    fig(c,'nabil',nx,TOP,S,-1,L(L(200,120,near),195,pull),(-50,0),(46,0),(-50,110),(L(L(110,112,near),105,pull),L(-90+30*wv,95,near)*(1-pull)+30*pull),L(L(.12,.38,near),0,bk),.05,'shock' if u<t1 else 'kind',u)
    if u<t0: fig(c,'zaki',L(60,lv(0)[0]+30,u/t0),GY,S,1,195,lh=(-90,-20+20*math.sin(u*9)),rh=(90,-20-20*math.sin(u*9)),mood='shock',t=u,lean=.15,**walk(u,8))
    elif u<t1: 
        r=ez((u-t1+.7)/.6); climb(c,'zaki',q,u,lean=.16,mood='shock',lh=(L(-60,-20,r),L(60+40*math.sin(u*8),90,r)),rh=(L(80,118,r),L(50-40*math.sin(u*8),-28,r)))
    else: qq=5+pull*.999; climb(c,'zaki',qq,u,lean=.16*(1-pull),mood='shock' if u<t1+.8 else 'shame',lh=(-20-30*pull,90+20*pull),rh=(118-60*pull,-28+130*pull))
    water(c,wy,u,.8); rain(c,u,90); flash(c,u-2.9)
def rainbow(c,a):
    for i,h in enumerate(('E8596B','F2A04A','F7DC5C','6CC069','4F9BD9','8A6CC9')): c.new_sub_path(); c.arc(330,1250,620-26*i,math.pi*1.02,math.pi*1.98); c.set_source_rgba(*hx(h),.55*a); c.set_line_width(27); c.stroke()
def b6(c,u,d):
    z=L(1.3,1.42,ez(u/d)); c.save(); c.translate(540,1250); c.scale(z*.8,z*.8); c.translate(-540,-1250); back_(c,u,'clear'); rainbow(c,ez(u/1.2)); c.restore()
    c.save(); c.translate(560,1100); c.scale(z,z); c.translate(-880,-TOP-90); cliff(c,u); steps(c,15); g=ez((u-1.5)/.5); k=u>2.9; dn=ez((u-.3)/.5)*(1-ez((u-2.2)/.5))
    fig(c,'nabil',1000,TOP,S,-1,203,(-34,0),(34,0),(-50,120),(L(50,122,g),L(120,18,g)),.05*g,0,'kind',u)
    fig(c,'zaki',820,TOP,S,1 if u>1.3 or 1 else -1,200,(-34,0),(34,0),(-45,120),(48,120) if not k else (L(48,64,ez((u-2.9)/.3)),L(120,40,ez((u-2.9)/.3))),L(.04,-.02,ez((u-2.9)/.3)),.24*dn,'shame' if not k else 'kind',u,.2)
    water(c,1200,u*.6,.85,('5FA9CC','2F6E95')); 
    if k: [heart(c,905+20*math.sin(u*3+i),TOP-430-70*((u*.8+i*.4)%1),.9,1-((u*.8+i*.4)%1)) for i in range(2)]
    c.restore()
def b7(c,u,d):
    c.save(); c.translate(0,95); back_(c,u+9,'day'); cliff(c,u); t1=2.0; q=u-3.0; steps(c,14)
    if q>-.05: block(c,X0+CW*4.5,GY+4-RH*4-30*(1-bounce(max(0,q+.05),.3)),CW,RH,14); puff(c,X0+CW*4.5,GY-RH*4,q)
    ca=dict(lh=(88,66),rh=(110,70),hold=stone(i=14)); wv=math.sin(u*10)
    if u<.5: fig(c,'zaki',L(150,lv(0)[0]+44,u/.5),GY,S,1,198,lean=-.06,t=u,**walk(u,8),**ca)
    elif u<2.3: climb(c,'zaki',3*(u-.5)/1.8,u,lean=-.03,mood='smile',**ca)
    else:
        e=ez((u-2.3)/.35); a,b,n=lv(3),lv(4),lv(5); bx=L((a[0]+b[0])/2,b[0]-6,e); by=L(a[1],b[1],e); rf_=((b[0]+16-bx)/S,(b[1]-by)/S); lf_=((L(a[0],b[0]-26,e)-bx)/S,(L(a[1],b[1],e)-by-20*math.sin(math.pi*e))/S)
        dn=ez((u-2.7)/.28)*(1-ez((u-3.2)/.4)); up=ez((u-3.4)/.4)
        k=dict(lh=(L(88,112,dn),L(66,95,dn)),rh=(L(110,125,dn),L(70,97,dn)),hold=stone(i=14)) if q<-.05 else dict(lh=(L(110,-50,up),L(95,115,up)),rh=(L(120,85,up),L(97,-88+10*wv*(u<5),up)))
        fig(c,'zaki',bx,by,S,1,L(198,140,dn),lf_,rf_,lean=.4*dn-.03,mood='kind' if q>.3 else 'smile',t=u,look=.3*up,**k)
    cl_=ez((u-3.5)/.4); fig(c,'nabil',900,TOP,S,-1,203,(-34,0),(34,0),(-50,115),(L(55,85,cl_),L(115,-60-10*wv*(u<5),cl_)),.04,.1*(1-cl_),'kind',u); butterfly(c,250,1200,u,'FFE07A')
    c.restore(); c.identity_matrix(); moral(c,u-3.5,'Small steps','still take you up')
SH=[(5,b1),(4.8,b2),(7.5,b3),(4.4,b4),(6.6,b5),(5,b6),(7.2,b7)]
def audio(T,s):
    m=Fx(T); C4,D,E_,F_,G,A,B=261.6,293.7,329.6,349.2,392,440,493.9
    maj=[(F_/2,A/2,C4),(C4,E_,G),(D/2*1,F_/2,A/2),(C4,E_,G)]; mn=[(D/2,F_/2,A/2),(A/2,C4,E_)]
    tune(m,.1,s[3],maj,.25); m.pad(s[3],s[5]+.6,[73.4,87.3,146.8],.045); tune(m,s[3]+.9,s[5]-.2,mn,.21,.15); tune(m,s[5]+.3,T-1,maj,.27,.18)
    for i in range(4): m.step(.15+i*.4)
    m.thud(1.75); m.noise(1.72,.25,200,2500,.2); m.bird(3); m.bird(s[1]+.3); m.rise(2.7,.8,300,600,.05)
    for i in range(3): m.step(s[1]+.2+i*.38)
    m.pop(s[1]+2.2,420); m.laugh(s[1]+2.25,8,290); m.laugh(s[1]+3.7,5,310,.15)
    dd=7.5/3
    for n,(a,b) in enumerate(SEG):
        gap=(dd-.75)/(b-a); t=s[2]+n*dd; m.pop(t+.08,400+90*n,.2)
        for k in range(b-a): m.noise(t+.5+k*gap,.12,150,1500,.13); m.pop(t+.5+k*gap,170+18*k,.2)
        if n!=1: m.laugh(t+.9,5,300,.1)
    m.noise(s[3],s[5]-s[3]+.6,700,7500,.05); m.noise(s[3]+.5,s[5]-s[3],120,600,.05,.5)
    for t in(s[3]+1.1,s[4]+3): m.thud(t); m.noise(t,1.6,60,500,.17)
    m.rise(s[3]+1.2,.35,350,900,.12); m.noise(s[3]+2.1,.4,500,4000,.12)
    for i in range(3): m.noise(s[4]+.1+i*.35,.25,400,3000,.08)
    for i in range(5): m.step(s[4]+1.3+i*.78); m.pop(s[4]+1.3+i*.78,260+50*i,.16)
    m.rise(s[4]+4.9,.6,300,700,.1); m.chime(s[4]+5.5); m.chime(s[5]+2.9); m.bird(s[5]+.8); m.bird(s[5]+3.8)
    for i in range(6): m.step(s[6]+.1+i*.42)
    m.thud(s[6]+3); m.noise(s[6]+2.98,.25,200,2500,.16); m.chime(s[6]+4.2); m.bird(s[6]+4.6); return m.out()
if __name__=='__main__':
    st=[0]
    for d,_ in SH: st.append(st[-1]+d)
    if sys.argv[1:2]==['test']:
        ts=[float(x) for x in sys.argv[3:]] or [0,1.5,2.3,4.4,st[1]+1.75,st[1]+3.5,st[2]+1.4,st[2]+4,st[2]+7,st[3]+.8,st[3]+1.8,st[3]+3.8,st[4]+.7,st[4]+2.5,st[4]+4.7,st[4]+6.2,st[5]+1,st[5]+4,st[6]+1.6,st[6]+3.1,st[6]+4.2,st[6]+6]
        hd(SH,None,sys.argv[2],ts); print(st)
    else: hd(SH,audio,'stick-stairs.mp4')
