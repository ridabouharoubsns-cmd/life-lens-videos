from stick import *
S=1.0; G=GY-10
def rotfig(c,x,y,a,f): c.save(); c.translate(x,y); c.rotate(a); f(c); c.restore()
def d1(c,u,d):
    c.save(); zm(c,L(1.0,1.08,ez(u/1.4)),540,1400); sh=u-1.55; shake(c,sh,9); pitch(c,u,(7,5) if u<1.7 else (7,6),'71:00',shk=max(0,sh))
    k=cl((u-.55)/1.0); 
    # dives to the left, the ball goes to the right
    v=u-1.0; q=cl(v/.55)
    if v<0: fig(c,'toto',540+18*math.sin(u*7),G,S,1,hip=165,lf=(-70,0),rf=(70,0),lh=(-104,20),rh=(108,16),mood='calm' if u<.5 else 'shock',look=-1.4,t=u,lean=-.05)
    else: h=190*math.sin(math.pi*q)*(q<1); rotfig(c,L(540,640,eout(v,.55)),G-60*(q<1)-h+10,-1.35*eout(v,.45),lambda c:fig(c,'toto',0,60,S,-1,hip=200,lf=(-40,-10),rf=(30,0),lh=(60,-120),rh=(110,-120),mood='shock' if v<1.4 else 'sad',t=u,look=.3))
    if q>=1 or v>.5: splash(c,300,G+20,v-.5,1.3,.9,30,'7A5232')
    if u>.55: bx=L(330,800,k); by=L(1900,1120,k)-170*math.sin(math.pi*k); bd=ez(cl((u-1.6)/.7)); football(c,bx-10*bd,by+390*bounce(u-1.6,.9)*(u>1.6),L(120,40,k),u*9*(k<1)+9)
    c.restore(); pill(c,'GOAL... again.',back(u-1.75,.3),180,100) if u>1.75 else None
def d2(c,u,d):
    c.save(); zm(c,L(1.12,1.24,ez((u-1)/2.5)),540,1560); pitch(c,u+5,(7,6),'72:00'); p=14*abs(math.sin(u*8))
    fig(c,'kofi',820,G-6,S,-1,lh=(-60,90),rh=(L(60,120,ez(u/.3)),-30-p*(u<2.4)),mood='angry' if u<2.3 else 'laugh',t=u,look=.6); fig(c,'jad',250,G+4,S,1,lh=(-70,80),rh=(118,-24-p),lean=.12,mood='angry' if u<2.6 else 'laugh',t=u+1,look=.6); fig(c,'lin',985,G+40,S,-1,lh=(-50,100),rh=(56,40),mood='laugh',t=u+2,look=.5)
    sit=u>0; fig(c,'toto',540,G+50,S,1,hip=62,lf=(-80,0),rf=(120,0),lh=(-70,136),rh=(60,138),lean=-.06+.12*ez((u-1.6)/.6),tilt=.22*ez((u-1.6)/.6),mood='shock' if u<.9 else 'shame',t=u,look=.2); mudspots(c,540,G+30,.92,4,10); c.restore()
    bubble(c,'AGAIN, Toto?!',360,720,(u-.3) if u<2.2 else 0,-60,86); bubble(c,'Can you even SEE?',620,720,u-2.5,100,80)
def ballv(c,x,y,r,a=0): football(c,x,y,r,a)
def d3(c,u,d):
    r=26; k=ein(u-1.0,2.6)
    def sc(c):
        c.save(); pitch(c,u+10,(7,6),'73:00',goal=0); fig(c,'zed',540,1560,.62,1,lh=(-60,40),rh=(70,60),lf=(-50,0),rf=(L(-20,90,ez((u-.7)/.3)),-60*ez((u-.7)/.3)*(1-ez((u-1.1)/.4))),mood='laugh',t=u); 
        for q in(-1,0,1): football(c,540+q*(110+190*k)+30*math.sin(u*3+q),L(1560,1050,k)-120*math.sin(math.pi*min(1,k*1.2))+40*q*math.sin(u*4),L(26,190,k),u*3+q)
        c.restore()
    blurred(c,sc,r); 
    # hands of the keeper reaching out, not knowing which ball is real
    for q in(-1,1): x=540+q*(330-60*math.sin(u*5+q))+60*math.sin(u*2.3); y=1650+50*math.sin(u*4+q*2); c.move_to(540+q*430,2000); c.curve_to(540+q*420,1850,x+q*40,y+140,x,y+40); stroke(c,INK,60); ell(c,x,y,76,72); out(c,'FFFFFF',9); [(ell(c,x-54+36*i,y-70-8*(i in(1,2)),24,40),out(c,'FFFFFF',8)) for i in range(4)]; ell(c,x-q*70,y+4,36,24); out(c,'FFFFFF',8); rr(c,x-60,y+44,120,38,14); out(c,'E2574C',8)
    pill(c,'What Toto sees:',ez(u*4),180,96); bubble(c,'Which one?!',540,560,(u-1.7),0,100)
def d4(c,u,d):
    c.save(); zm(c,L(1.04,1.12,ez((u-2.6)/1.4)),560,1560); pitch(c,u+15,(7,6),'80:00',goal=0); mop_(c,430,G+30,1.12)
    x,w=go(150,215,u-.0,.5,S); wv_=26*math.sin(u*9)*(u<2.6); fig(c,'toto',205,G+20,S,1,lh=(-50,100),rh=(L(60,104,ez((u-.3)/.3)),L(110,-46,ez((u-.3)/.3))+wv_),mood='smile' if u<2.7 else 'kind',t=u,look=.7,lean=.07); mudspots(c,205,G-10,.8,4,6)
    k=ez((u-3.9)/.5); fig(c,'rima' if u<4.1 else 'rimab',780,G+16,S,-1,lh=(-46,110),rh=(L(L(56,78,ez((u-1.6)/.3)),70,k),L(L(110,-2,ez((u-1.6)/.3)),-66 if u<4.1 else 40,k)),mood='smile' if u<1.3 else 'shock' if u<3.0 else 'kind',t=u,look=.6,hold=(lambda c:specs(c,.95)) if u>4.1 else None)
    bulb(c,800,900,u-3.0); c.restore(); bubble(c,'Hello, coach!',370,700,(u-.45) if u<2.6 else 0,-130,90); bubble(c,'That... is a mop.',660,740,(u-1.75) if u<3.0 else 0,120,76); bubble(c,'He cannot SEE!',560,680,(u-3.35),130,86)
def d5(c,u,d):
    pt=ez((u-.3)/.7); on=u>1.05; r=22*(1-ez((u-1.3)/.6)) if on else 22
    c.save(); zm(c,L(1.55,1.7,ez(u/2)),520,1290); blurred(c,lambda c:pitch(c,u+20,(7,6),'86:00',goal=0),r); fall(c,u,('6DBE4F','B6E78E'),9,120,13)
    fig(c,'rimab',800,G+16,S,-1,lh=(-46,110),rh=(L(96,150,pt),L(40,-60,pt)) if u<1.4 else (70,70),mood='kind' if u<2 else 'laugh',t=u,look=.5,hold=(lambda c:specs(c,.95)) if not on else None,lean=.1*pt*(u<1.4))
    fig(c,'totog' if on else 'toto',390,G+20,S,1,lh=(-50,100) if u<2.0 else (-106,-20),rh=(56,110) if u<2.0 else (110,-30+10*math.sin(u*6)),mood='sad' if u<.6 else 'calm' if u<1.4 else 'shock' if u<2.5 else 'laugh',t=u if u>1.4 else 0,look=.4+(.5*math.sin(u*3) if u>1.9 else 0)); mudspots(c,390,G-10,.8,4,6)
    if 1.3<u<2.2: [(c.save(),c.translate(410,1165),c.rotate(i*math.pi/4+u),c.move_to(0,-130-60*(u-1.3)),c.line_to(0,-165-90*(u-1.3)),stroke(c,'FFF3B8',10*(1-(u-1.3)/.9)+1),c.restore()) for i in range(8)]
    c.restore(); bubble(c,'Leaves have EDGES?!',520,560,(u-2.2),-60,84)
def d6(c,u,d):
    # penalty: run up, slow ball, leap, save
    kick=1.35; T0=1.9; v=u-kick; k=cl(v/T0); k=k*.75+.25*ez(k); hit=v-T0; c.save(); zm(c,L(1.0,1.16,ez(v/1.7))*(1-.05*ez((hit)/.4)),620,1300); shake(c,hit,14); pitch(c,u+25,(7,6),'89:59',shk=0)
    lx=min(1,max(0,(v-.95)/.95)); e=eout(max(0,v-.95),.95)
    if v<.95: cr=ez((v-.5)/.4)*(v>0); fig(c,'totog',540+12*math.sin(u*9)*(v<.3),G,S,1,hip=170-42*cr,lf=(-70,0),rf=(70,0),lh=(-104,20+40*cr),rh=(108,16+40*cr),mood='smile' if u<.5 else 'calm' if u<.7 else 'smile',t=u,look=.2 if v<0 else .8)
    elif hit<.55: a=1.08*e; rotfig(c,L(540,368,e),L(G,G-188,e)+40*ez(hit/.5)*(hit>0),a,lambda c:fig(c,'totog',0,0,S,1,hip=205,lf=(-30,20*e),rf=(20,-60*e),lh=(L(-60,-84,e),L(20,-150,e)),rh=(L(80,100,e),L(20,-140,e)),mood='shock' if hit<0 else 'laugh',t=u,look=.6))
    else: q=hit-.55; j=abs(math.sin(q*6))*40; fig(c,'totog',690,G+20-j,S,1,lh=(-34,-150),rh=(46,-150),mood='laugh',t=u,look=.2); football(c,696,G-545-j,52,.4)
    if v>0 and hit<.55:
        sx,sy=250,1800; hx1,hy=868,1108; bx=L(sx,hx1,k); by=L(sy,hy,k)-120*math.sin(math.pi*k); 
        if hit>0: bx=hx1-8*hit; by=hy+60*hit
        [football(c,L(sx,hx1,max(0,k-.03*i)),L(sy,hy,max(0,k-.03*i))-120*math.sin(math.pi*max(0,k-.03*i)),L(105,48,k),0) for i in()]; [(ell(c,L(sx,hx1,max(0,k-.05*i)),L(sy,hy,max(0,k-.05*i))-120*math.sin(math.pi*max(0,k-.05*i)),L(90,40,k)*(1-.14*i),L(90,40,k)*(1-.14*i)),fill(c,'FFFFFF',.22)) for i in(4,3,2,1) if hit<0]; football(c,bx,by,L(105,50,k),v*4)
        if 0<hit<.45: [(c.save(),c.translate(hx1,hy),c.rotate(i*math.pi/5),c.move_to(0,-80-260*hit),c.line_to(0,-120-330*hit),stroke(c,'FFE27A',16*(1-hit/.45)+1),c.restore()) for i in range(10)]
    if v<.55:
        x,w=go(-120,150,u-.25,kick-.25,1.5) if u<kick else (150,{}); kk=ez((u-kick+.12)/.12)*(1-ez((u-kick-.12)/.25)); fig(c,'zed',x-500*ein(max(0,v-.1),.45),GY+330,1.5,1,lean=.12-.2*kk,lh=(-90,40),rh=(90,60),mood='angry',t=u,look=.5,**(w if w and u<kick-.12 else dict(lf=(-30,0),rf=(L(30,120,kk),-70*kk)))); v<0 and football(c,250,1800,105,0)
    c.restore(); pill(c,'Last second. Last shot.',ez((u-.1)*4)*(1-ez((v-.1)*4)),180,82); hit>.05 and pill(c,'SAVED!',back(hit-.05,.3),180,150)
def d7(c,u,d):
    c.save(); zm(c,L(1.12,1.0,ez(u/2)),540,1580); pitch(c,u+32,(7,6),'FULL TIME'); b=22*abs(math.sin(u*5.2)); fall(c,u*1.3,('E2574C','F5C83A','3F8FC9','F7A8C0','6CC25F'),40,240,13)
    fig(c,'totog',545,G-250-b,.92,1,hip=62,lf=(-46,16),rf=(70,18),lh=(-104,-70+14*math.sin(u*9)),rh=(108,-76-14*math.sin(u*9)),mood='laugh',t=u,look=.1)
    fig(c,'jad',400,G+30-b*.5,S,1,lh=(20,-90-b*.3),rh=(110,-96-b*.3),mood='laugh',t=u,look=.3); fig(c,'kofi',695,G+30-b*.5,S,-1,lh=(20,-90-b*.3),rh=(110,-96-b*.3),mood='laugh',t=u+1,look=.3)
    fig(c,'lin',140,G+60-b,S,1,lh=(-100,-60),rh=(104,-70),mood='laugh',t=u+2); fig(c,'rimab',935,G+60-b*.7,S,-1,lh=(-90,-40),rh=(100,-64+14*math.sin(u*9)),mood='laugh',t=u+3); c.restore()
    bubble(c,'Sorry, Toto!',300,640,(u-.3) if u<1.75 else 0,60,86); u>1.8 and moral(c,u-1.8,'Look for the reason','before you blame.')
SH=[(4.3,d1),(4.7,d2),(4.3,d3),(5.3,d4),(4.7,d5),(5.0,d6),(6.8,d7)]
def brass(m,t,f,d,v): x=_e(d); m.add(t,v*np.minimum(1,x/.025)*np.minimum(1,(d-x)/.05)*sum(np.sin(2*np.pi*f*n*x)/n**.8*np.exp(-n*f/2600) for n in range(1,9)))
def _e(d): return np.arange(int(d*SR))/SR
def tuba(m,t,f,v): brass(m,t,f,.17,v)
def kickd(m,t,v=.3): x=_e(.25); m.add(t,v*np.sin(2*np.pi*(110*x-160*x*x))*np.exp(-16*x))
def whistle(m,t,d=.5,v=.07): x=_e(d); m.add(t,v*np.sin(2*np.pi*2350*x+6*np.sin(2*np.pi*28*x))*np.minimum(1,x/.02)*np.minimum(1,(d-x)/.05))
def crowd_(m,t,d,v=.06): m.noise(t,d,300,1700,v,7); m.noise(t,d,700,2400,v*.5,11)
def audio(T,s):
    m=Fx(T); C1=[CH_('F2 C3 A3 C4 F4'),CH_('Bb1 F2 Bb3 D4 F4'),CH_('C2 G2 Bb3 C4 E4'),CH_('F2 C3 A3 C4 F4')]; b=.23
    def oom(t0,t1,v=1,drum=1):
        t=t0; i=0
        while t<t1-.1: q=C1[(i//8)%4]; tuba(m,t,q[(i//2)%2],.13*v) if i%2==0 else [m.pluck(t,f,.10*v,.4) for f in q[2:]]; drum and (kickd(m,t,.22*v) if i%2==0 else m.noise(t,.07,2500,8000,.05*v)); t+=b; i+=1
    def tun(t,q,v=.05):
        for n in q.split(): n!='-' and brass(m,t,N_(n),b*.92,v); t+=b
    m.noise(0,s[4],200,900,.012,.3); oom(.05,s[1]); tun(.05,'C5 - F5 - A5 G5 F5 D5 C5 - A4 - C5'); whistle(m,.1,.35); m.pop(.55,120,.4); m.thud(1.5); m.noise(1.5,.35,100,900,.25); crowd_(m,1.6,1.6,.05); [brass(m,2.0+i*.32,N_(n),.3+.4*(i==3),.07) for i,n in enumerate(('C5','B4','Bb4','A4'))]
    oom(s[1],s[2],.8); m.laugh(s[1]+2.5,8,300,.13); m.laugh(s[1]+2.8,8,400,.11); m.pop(s[1]+.35,240,.2); m.pop(s[1]+2.5,260,.2)
    m.pad(s[2],s[3]+.2,[110,116.5,164.8],.04); [m.pluck(s[2]+.1+i*.29,N_(n),.17) for i,n in enumerate('F4 G#4 B4 D5 F5 D5 B4 G#4 F4 G#4 B4 D5 F5 G#5'.split())]; m.rise(s[2]+1.0,2.8,160,700,.06); m.pop(s[2]+1.75,420,.2)
    oom(s[3],s[4],.6,0); tun(s[3]+.05,'F4 - A4 C5 - A4 F4 - D4 - F4 Bb4'); m.pop(s[3]+.5,480,.2); m.pop(s[3]+1.8,560,.16); m.chime(s[3]+3.0); m.pop(s[3]+3.4,620,.2)
    play(m,bell,s[4]+.1,s[4]+4.6,[CH_('F4 A4 C5 F5'),CH_('Bb4 D5 F5 Bb5')],.23,(0,1,2,3),.05,8); m.chime(s[4]+1.05); m.rise(s[4]+1.3,.6,500,1500,.06); m.laugh(s[4]+3,6,430,.13); m.pop(s[4]+2.25,520,.2)
    k=s[5]+1.35; [m.step(s[5]+.3+i*.15) for i in range(7)]; [kickd(m,s[5]+i*.3,.25) for i in range(4)]; whistle(m,s[5]+.1,.3); m.pop(k,110,.5); [(m.heart(k+.3+i*.62)) for i in range(3)]; m.rise(k,1.9,140,900,.07); m.pad(k-.2,k+2.2,[87.3,116.5,174.6],.05); m.thud(k+1.9); m.noise(k+1.9,.14,300,4000,.3); crowd_(m,k+1.95,T-k-2.8,.10)
    oom(k+2.15,T-1.0,1); tun(k+2.15,'C5 C5 F5 - A5 - C6 - Bb5 A5 G5 - E5 - C5 - F5 - A5 - C6 A5 F5 - Bb5 G5 E5 C5 F5 - - F5',.055); whistle(m,s[6]+.1,.7); m.laugh(s[6]+.5,8,380,.11); m.laugh(s[6]+1,8,260,.10); m.chime(s[6]+1.9); return m.out()
if __name__=='__main__': main(SH,audio,'stick-glasses.mp4')
