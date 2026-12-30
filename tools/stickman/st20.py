from stick import *; from stick import _env
S=.92
def backpos(x,y,size,hip=205,lean=0): w=L(70,235,size)*.5+30; px,py=-w,-172; return x+S*(px*math.cos(lean)-py*math.sin(lean)),y-S*hip+S*(px*math.sin(lean)+py*math.cos(lean))
def kai(c,x,y,u,size,face=1,mood='smile',lean=0,hip=205,**k): pack(c,x,y,S,size,face,hip,lean,u); fig(c,'kai',x,y,S,face,hip,lean=lean,mood=mood,t=u,**k); straps(c,x,y,S,face,hip,lean)
def fly(c,q,a,b,w,h=330,s=.8):
    """word turns to stone and lands in the bag"""
    if 0<q<1: x=L(a[0],b[0],q); y=L(a[1],b[1],q)-h*4*q*(1-q); wstone(c,x,y,L(s,s*.62,q),w,-6.28*ein(q,1)*.5+.1)
def d1(c,u,d):
    c.save(); zm(c,L(1.1,1.2,ez(u/d)),540,1680); shake(c,u-3.72,7); sx=L(0,330,cl(u/1.5)); dunes(c,u,.05,sx); x,w=go(60,390,u,1.5,S); hit=u>3.72; dp=26*math.exp(-3*(u-3.72))*abs(math.cos(9*(u-3.72))) if hit else 0; sz=L(.0,.2,ez((u-3.7)/.2))
    X=815; fig(c,'rik',X,GY+20,S,-1,lh=(-60,70),rh=(L(60,150,ez((u-.9)/.25)*(1-ez((u-3.6)/.4))),L(100,30+8*math.sin(u*14),ez((u-.9)/.25)*(1-ez((u-3.6)/.4)))),lean=-.1*(u>1),tilt=-.1*(1+.4*math.sin(u*10))*(u>1),mood='laugh',t=u,look=.3)
    kai(c,x,GY,u,sz,1,'smile' if u<1.7 else 'shock' if u<2.5 else 'sad',.05*(1-ez((u-1.4)/.3))+.1*ez((u-3.7)/.2),205-dp,look=.4,lh=(-50,110),rh=(60,110),**w)
    fly(c,(u-2.85)/.87,(700,820),backpos(390,GY-40,.1),'SLOW'); c.restore()
    bubble(c,'You are too SLOW!',620,770,(u-.95) if u<2.85 else 0,130,72); pill(c,'Every mean word...',ez((u-2.7)*4),180,84)
def d2(c,u,d):
    c.save(); zm(c,1.14,540,1660); [shake(c,u-q,8) for q in(2.02,3.32)]; dunes(c,u+5,.35,600); sz=.2+.2*ez((u-2.0)/.15)+.25*ez((u-3.3)/.15); dp=sum(30*math.exp(-3*(u-q))*abs(math.cos(9*(u-q))) for q in(2.02,3.32) if u>q)
    ln=.1+.1*ez((u-2)/.2)+.14*ez((u-3.3)/.2)
    fig(c,'tess',760,GY-20,S,-1,rh=(L(60,140,ez((u-.3)/.2)),L(110,20,ez((u-.3)/.2))),lh=(-60,70),mood='angry' if u<1.6 else 'laugh',t=u,look=.3); fig(c,'bob',925,GY+30,S,-1,rh=(L(60,140,ez((u-1.6)/.2)),L(110,0,ez((u-1.6)/.2))),lh=(-60,80),mood='smile' if u<1.5 else 'angry' if u<2.9 else 'laugh',t=u,look=.3)
    kai(c,370,GY,u,sz,1,'sad' if u<2 else 'shame',ln,200-dp-14*ez((u-3.3)/.2),look=.3,lf=(-50,0),rf=(44,0),lh=(-30,120),rh=(50,124))
    fly(c,(u-1.2)/.82,(700,830),backpos(370,GY-60,.3),'WEAK'); fly(c,(u-2.5)/.82,(860,830),backpos(370,GY-90,.5),'FAIL'); c.restore()
    bubble(c,'You are WEAK!',520,780,(u-.3) if u<1.2 else 0,190,72); bubble(c,'You will FAIL!',640,780,(u-1.6) if u<2.5 else 0,190,72); pill(c,'...he carried with him.',ez((u-2.9)*4),180,80)
def d3(c,u,d):
    c.save(); zm(c,1.08,540,1500); dunes(c,u+9,L(1.2,1.9,u/d),900+u*30,0); c.save(); c.translate(540,1560); c.rotate(-.24); c.translate(-540,-GY+0); p=C.LinearGradient(0,GY-10,0,GY+420); p.add_color_stop_rgb(0,*hx('F6CF8C')); p.add_color_stop_rgb(1,*hx('CC8848')); c.rectangle(-700,GY-26,2600,1900); c.set_source(p); c.fill(); sandlines(c,u*40,'D9A05A',GY+50)
    st=cl(u/3.0); X=L(300,520,st)-70*eout(u-3.15,.6); fal=ez((u-3.05)/.35); [(ell(c,X-60-i*62-(0 if u<3 else 0),GY+8+8*(i%2),20,6),fill(c,'B97A40',.7)) for i in range(9)]
    tr=3*math.sin(u*34)*(u<3); step=u*3.1; k=1-fal; lf=(L(-60,60*math.sin(step)-10,k),-max(0,22*math.cos(step))*k); rf=(L(70,-60*math.sin(step)+20,k),-max(0,-22*math.cos(step))*k)
    kai(c,X+tr*.6,GY+4,u,L(.82,.95,st),1,'hot' if u<3.1 else 'shame',L(.42+.05*math.sin(u*3.1),.62,fal)-.0,L(178+7*math.sin(u*6.2),92,fal),lf=lf,rf=rf,lh=(30,L(130,150,fal)),rh=(L(80,96,fal),L(110,130,fal)),tilt=.1*fal,look=.2); puff(c,X+30,GY+6,u-3.3,8,'EBC48A'); c.restore(); c.restore()
    bubble(c,'So... heavy...',600,690,(u-.8) if u<2.9 else 0,40,78); pill(c,'It grew every day.',ez((u-.1)*4)*(1-ez((u-3.9)*4)),180,84)
WS=(('SLOW',500,GY+34,.78,-.08),('WEAK',650,GY+46,.82,.1),('FAIL',572,GY-34,.8,.02))
def d4(c,u,d):
    c.save(); zm(c,L(1.05,1.14,ez((u-2)/2)),500,1640); dunes(c,u+14,1.3,1500); x,w=go(1600,1160,u,1.7,S); camel(c,x+90,GY-40,.9,-1,u,(1600-x) if u<1.7 else 0,'look'); X,v=go(1230,845,u,1.6,S)
    op=ez((u-2.7)/.4); 
    fig(c,'yusuf',X,GY+10,S,-1,lh=(-50,100),rh=(L(60,120,ez((u-1.7)/.3)*(1-ez((u-3.2)/.3))),L(110,40,ez((u-1.7)/.3)*(1-ez((u-3.2)/.3)))),mood='kind' if u<3.3 else 'shock',tilt=.06,t=u,look=.3,**(v if u<1.6 else {}))
    # kai sits, the bag in front of him opens
    if op<=0: pack(c,300,GY,S,.95,1,120,.0,u)
    fig(c,'kai',310,GY,S,1,96,(80,0),(120,0),(-60,96),(L(70,130,op),L(80,60,op)),L(.2,.0,ez((u-1)/.6)),0,'shame' if u<1.4 else 'sad',u,.4)
    for i,(wd,a,b,s,r) in enumerate(WS):
        q=(u-2.75-i*.22)/.5
        if q>0: k=eout(q,1); wstone(c,L(330,a,k),L(GY-150,b,bounce(q,1.25)),s*L(.6,1,k),wd,r-2*(1-k))
    if op>0: c.save(); c.translate(150,GY+10); c.rotate(-.1); rr(c,-90,-190,190,200,44); out(c,'C2703A',9); rr(c,-70,-90,130,74,16); out(c,'A85A30',7); rr(c,-96,-200,200,66,30); out(c,'D98A4E',8); c.restore()
    c.restore(); bubble(c,'What is in the bag?',620,790,(u-1.7) if u<3.0 else 0,140,68); bubble(c,'Words they said to me.',430,800,u-3.5,-120,66)
def d5(c,u,d):
    c.save(); zm(c,L(1.24,1.34,ez((u-2)/2)),560,1540); dunes(c,u+19,1.4,1500); camel(c,1230,GY-40,.9,-1,u,0,'calm'); g=ez((u-.2)/.35); rel=u>4.55
    fig(c,'yusuf',800,GY+10,S,-1,lh=(-50,100),rh=(L(80,120,g),L(150,6,g)),mood='kind',tilt=.05,t=u,look=.3,hold=(lambda c:wstone(c,30,-36,.72,'SLOW',0)) if u>.3 else None)
    fig(c,'kai',330,GY,S,1,L(96,200,ez((u-4.0)/.5)),(L(80,-34,ez((u-4.0)/.5)),0),(L(120,34,ez((u-4.0)/.5)),0),(-60,96),(L(70,60,g),90),0,0,'sad' if u<1.9 else 'shock' if u<3.9 else 'smile',u,.4)
    [wstone(c,a-20,b,s,wd,r) for wd,a,b,s,r in WS[1:]]; c.restore()
    bubble(c,'They said it ONCE.',560,700,(u-.55) if u<2.2 else 0,150,70); bubble(c,'You carry it EVERY DAY.',540,700,u-2.4,170,68)
def d6(c,u,d):
    # he throws the words down the dune
    c.save(); zm(c,1.08,540,1500); dunes(c,u+24,1.6,1700,0); c.move_to(-300,GY-10); c.line_to(470,GY-10); c.curve_to(560,GY,640,GY+120,1500,GY+330); c.line_to(1500,2600); c.line_to(-300,2600); c.close_path(); p=C.LinearGradient(0,GY-10,0,GY+400); p.add_color_stop_rgb(0,*hx('F8D592')); p.add_color_stop_rgb(1,*hx('D08E4C')); c.set_source(p); c.fill(); sl=lambda x:GY-10 if x<470 else GY-10+(x-470)*.31
    fig(c,'yusuf',130,GY+4,S,1,lh=(-50,100),rh=(60,110),mood='kind' if u<2.6 else 'laugh',t=u,look=.4)
    T=(.7,1.45,2.2); act=lambda q:max(0,1-abs(u-q)/.3)
    a=max(act(q) for q in T); pre=max(ez(2*max(0,1-abs(u-q+.36)/.28)) for q in T); up=ez((u-3.05)/.4); jh,jp=jump(u-3.35,1.0,170) if u>3.35 else (0,0)
    fig(c,'kai',380,GY+4-jh,S,1,205+jp-18*pre*(u<2.4),lf=(-46,-.25*jh),rf=(48,-.1*jh),lh=(L(L(-40,-100,pre),150,a) if u<2.6 else L(-40,-130,up),L(L(90,-140,pre),20,a) if u<2.6 else L(90,-100,up)),rh=(L(L(60,100,pre),168,a) if u<2.6 else L(60,130,up),L(L(90,-140,pre),30,a) if u<2.6 else L(90,-100,up)),lean=(.18*a-.12*pre)*(u<2.6),mood='angry' if u<.5 else 'smile' if u<2.9 else 'laugh',t=u,look=.4)
    for (wd,*_),q in zip(WS,T):
        v=u-q+.17
        if -.42<v<0: wstone(c,362,1000+90*(1-ez((v+.42)/.2)),.8*ez((v+.42)/.12),wd,-.2)
        elif v>=0:
            v=max(0,v); x=520+430*v+260*v*v; yb=sl(x)-44; y=min(yb,1130+700*v*v*1.6+40*v) if v<.65 else yb-46*abs(math.sin(v*7))*max(0,1.3-v); x<1500 and wstone(c,x,y,.8,wd,v*7); 
            puff(c,x-60,sl(x),(v-.5),5,'EBC48A')
    c.restore(); pill(c,'So he put them down.',ez((u-.2)*4)*(1-ez((u-3.0)*4)),180,80); bubble(c,'I feel so LIGHT!',560,650,u-3.75,-100,76)
def d7(c,u,d):
    c.save(); zm(c,L(1.16,1.05,ez(u/2.6)),540,1600); dunes(c,u+30,1.1,2300)
    # oasis far away
    c.save(); c.translate(850,1440); ell(c,0,16,280,34); out(c,'6FC3DE',6); ell(c,-50,10,120,8); fill(c,'FFFFFF',.5); [palm(c,a,8,z,u) for a,z in((-250,.62),(-170,.44),(170,.55),(250,.7))]; [(rr(c,a,-h,w,h+4,10),out(c,'F6E6C4',6),rr(c,a+w/2-13,-44,26,46,12),out(c,'8A5A38',4)) for a,w,h in((-70,90,120),(30,80,86))]; c.restore()
    camel(c,40,GY+30,.86,1,u,0,'calm'); fig(c,'yusuf',700,GY+80,S,-1,lh=(-50,100),rh=(L(60,130,ez((u-.6)/.3)),L(110,-60+16*math.sin(u*8),ez((u-.6)/.3))),mood='kind',t=u,look=.3)
    x,w=go(220,440,u,1.5,S); j=abs(math.sin((u-1.6)*5))*60*(u>1.6); kai(c,x,GY+80-j,u,0,1,'smile' if u<1.5 else 'laugh',0,205,look=.3,lh=(-50,100) if u<1.6 else (-126,-96),rh=(60,100) if u<1.6 else (126,-96),**(w if u<1.5 else dict(lf=(-40,-.2*j),rf=(40,0)))); butterfly(c,520,1010,u,'F28BB0'); c.restore()
    moral(c,u-2.0,'Put mean words down.','They are not yours.') if u>2.0 else None
SH=[(5.0,d1),(4.8,d2),(5.0,d3),(5.4,d4),(5.4,d5),(5.0,d6),(6.8,d7)]
def oud(m,t,f,v): m.pluck(t,f,v,.9); m.pluck(t+.012,f*1.003,v*.5,.8)
def drum(m,t,k=0,v=.3): x=_env(.35); m.add(t,v*np.sin(2*np.pi*((92-70*x)*x if not k else 260*x))*np.exp(-(11 if not k else 30)*x)*np.minimum(1,x/.002)); k and m.noise(t,.06,1800,6000,v*.12)
def ney(m,t,f,v,d=.9): x=_env(d); vib=.012*np.sin(2*np.pi*5.2*x)*np.minimum(1,x/.4); m.add(t,v*np.minimum(1,x/.09)*np.minimum(1,(d-x)/.2)*(np.sin(2*np.pi*f*x+f*vib)+.22*np.sin(4*np.pi*f*x))); m.noise(t,d,f*1.5,f*4,v*.06)
def audio(T,s):
    m=Fx(T); A=[CH_('D3 A3 D4 Eb4 F#4'),CH_('D3 G3 Bb3 D4 G4'),CH_('C3 G3 C4 Eb4 G4'),CH_('D3 A3 D4 F#4 A4')]; B=[CH_('G3 D4 G4 B4 D5'),CH_('C4 E4 G4 C5 E5'),CH_('D4 F#4 A4 D5 F#5'),CH_('G3 D4 G4 B4 D5')]; pt=(0,2,3,4,3,2,1,2)
    def beat(a,b,st,v=1):
        t=a; i=0
        while t<b-.1: k=(0,None,1,0,None,0,1,None)[i%8]; k is not None and drum(m,t,k,.26*v); t+=st; i+=1
    play(m,oud,.1,s[2],A,.21,pt,.17,8); beat(.1,s[2],.21,.8); play(m,oud,s[2],s[2]+3.1,A,.33,pt,.17,8); beat(s[2],s[2]+3.1,.33,1.1)
    for t,f,d in((.3,'A4',.8),(1.2,'Bb4',.4),(1.6,'A4',.4),(2.0,'F#4',.9)): ney(m,t,N_(f),.05,d)
    m.pad(s[2]+3,s[5]-.2,[73.4,110,146.8],.045)
    for a,f,d in((s[3]+.2,'D5',.9),(s[3]+1.1,'C5',.5),(s[3]+1.6,'Bb4',.5),(s[3]+2.1,'A4',1.2),(s[3]+3.6,'G4',.6),(s[3]+4.2,'A4',1.1),(s[4]+.4,'D5',.7),(s[4]+1.1,'E5',.5),(s[4]+1.6,'D5',.6),(s[4]+2.4,'F#5',.8),(s[4]+3.2,'E5',.5),(s[4]+3.7,'D5',1.4)): ney(m,a,N_(f),.055,d)
    play(m,oud,s[4],s[5],[CH_('G2 D3 G3 B3'),CH_('D3 A3 D4 F#4')],.42,(0,1,2,3),.12,6); play(m,oud,s[5]+.1,T-1.2,B,.18,pt,.17,8); beat(s[5]+.1,T-1.2,.18,.9)
    for i,(f,d) in enumerate((('G5',.5),('B5',.5),('D6',.7),('C6',.35),('B5',.35),('A5',.7),('G5',1.0))): ney(m,s[6]+.2+[0,.55,1.1,1.85,2.2,2.55,3.3][i],N_(f),.045,d)
    [m.step(.05+i*.25) for i in range(6)]; m.pop(.95,260,.18); m.laugh(1.3,8,300,.17)
    for q in(3.72,s[1]+2.02,s[1]+3.32): m.rise(q-.8,.75,700,200,.07); m.thud(q); m.noise(q,.2,150,1200,.2)
    m.pop(s[1]+.3,340,.18); m.pop(s[1]+1.6,220,.18); m.laugh(s[1]+3.6,6,330,.13); m.laugh(s[1]+3.7,6,220,.13)
    [m.noise(s[2]+.1+i*.5,.35,200,1500,.09) for i in range(6)]; [m.heart(s[2]+.4+i*.9) for i in range(3)]; m.thud(s[2]+3.3); m.noise(s[2]+3.3,.5,150,1500,.16)
    [m.noise(s[3]+.05+i*.27,.14,150,700,.09) for i in range(6)]; [bell(m,s[3]+.1+i*.54,1760,.03) for i in range(4)]; m.pop(s[3]+1.7,300,.15); [m.thud(s[3]+3.05+i*.22) for i in range(3)]; m.pop(s[3]+3.5,430,.14)
    m.pop(s[4]+.55,280,.15); m.pop(s[4]+2.4,280,.15); m.chime(s[4]+4.1)
    for q in(.7,1.45,2.2): m.rise(s[5]+q-.2,.4,250,700,.1); m.thud(s[5]+q+.55); [m.noise(s[5]+q+.55+i*.3,.12,150,900,.13*(1-i*.25)) for i in range(4)]
    m.rise(s[5]+3.5,.4,300,900,.1); m.laugh(s[5]+3.8,7,330,.16); m.noise(s[5]+4.1,.2,150,900,.12); [m.step(s[6]+.1+i*.25) for i in range(6)]; m.laugh(s[6]+1.7,7,330,.13); m.chime(s[6]+2.2); [m.bird(s[6]+q) for q in(.6,3,4.4)]; return m.out()
if __name__=='__main__': main(SH,audio,'stick-backpack.mp4')
