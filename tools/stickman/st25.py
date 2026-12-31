from stick import *
S=.98; G=GY+10
def card(c,x,y,s=1,txt='HUGO'): c.save(); c.translate(x,y); c.scale(s,s); c.rotate(-.06); rr(c,-62,-38,124,66,8); out(c,'FFFDF4',6); text(c,txt,40,0,-50,'B5563F',1,900,ltr=True); c.restore()
def sitf(c,w,x,y,f=1,s=S,**k): k.setdefault('lh',(30,96)); k.setdefault('rh',(96,86)); fig(c,w,x,y,s,f,hip=150,lf=(70,0),rf=(100,0),**k)
def d1(c,u,d):
    c.save(); zm(c,L(1.05,1.42,ez((u-1.3)/2.2)),L(540,760,ez((u-1.3)/2.2)),1360); wedding(c,u); b=14*abs(math.sin(u*6))
    c.save(); rr(c,856,1116,108,118,8); c.clip(); fig(c,'hugos',905,1420+30*(1-eout(u-1.5,.6)),.52,-1,mood='smile' if u<3 else 'sad',t=u,look=.4,shadow=0) if 0 else (u>1.5 and fig(c,'hugos',905,1425+70*(1-eout(u-1.5,.6)),.5,-1,mood='sad',t=u,look=.4)); c.move_to(910,1100); c.line_to(910,1250); stroke(c,INK,5); c.restore()
    for w,x,q in(('uncle',150,0),('tante',330,1)): chair(c,x-26,G-20,.95); sitf(c,w,x,G-20,1,mood='laugh' if u<1.0 else 'smile',t=u+q,look=.4+.5*(u>1),rh=(96,40+b*(1-q)))
    chair(c,860,G-20,1.0,'E2574C',-1); c.save(); c.translate(905,G-282); card(c,0,0,1.05); c.restore()
    sitf(c,'noor',470+90,G+20,1,1.0,mood='smile' if u<2.2 else 'kind',t=u,look=.8,rh=(100,20) if u>2.0 else (96,86)) if 0 else None
    ltable(c,520,G+110,640); wcake(c,520,G-98,.62); [glass_(c,x,G-98) for x in(270,370,690,790)]
    glow(c,860,G-150,300,'FFF0B0',.35*ez((u-1.2)/.5)*(u<2.6)); c.restore(); pill(c,'One chair was empty.',ez((u-.3)*4),200,90); bubble(c,'Who is it for?',470,700,(u-1.1) if u<3 else 0,-110,76)
def glass_(c,x,y): c.move_to(x-17,y-74); c.line_to(x+17,y-74); c.curve_to(x+14,y-36,x+6,y-30,x,y-30); c.curve_to(x-6,y-30,x-14,y-36,x-17,y-74); c.close_path(); out(c,'FFE0A8',5); bar(c,x,y-28,x,y-4,3,'FFFFFF'); ell(c,x,y-2,15,5); out(c,'FFFFFF',4)
def d2(c,u,d):
    c.save(); zm(c,L(1.1,1.2,ez((u-1.5)/2)),470,1480); hugohome(c,u+4); diningtable(c,800,G+10,360); wcake(c,800,G-146,.74,'FFF4E6',1); card(c,640 if 0 else 960,G-172,.0001)
    x,w=go(330,470,u-3.1,.5,S); q=u-3.6; tn=u>3.75; bow=ez((u-1.9)/.3)
    fig(c,'hugos',330 if u<3.1 else x if not tn else L(470,300,eout(q,.9)),G+10,S,1 if not tn else -1,lh=(L(-46,24,bow)*(u<3)+(-46)*(u>=3),L(110,20,bow) if u<3 else 110),rh=(L(L(104,40,bow),70,ez((u-3)/.3)),L(L(-6,20,bow),80,ez((u-3)/.3))),mood='smile' if u<1.7 else 'sad' if u<2.9 else 'smile' if u<3.6 else 'shame',t=u,look=.6,tilt=.12*(tn),hold=(lambda c:invite(c)) if u<1.85 else None,**(w if 3.1<u<3.6 else {}))
    c.restore(); pill(c,'Next door',ez(u*4)*(1-ez((u-1.5)*4)),200,90); bubble(c,'They invited... me?',420,700,(u-.35) if u<2.1 else 0,-40,76); bubble(c,'I baked a cake, but... no.',540,660,u-2.35,-120,70)
def invite(c): c.rotate(-.1); rr(c,-46,-120,120,150,8); out(c,'FFFDF4',6); heart(c,14,-70,.9); text(c,'YOU',34,14,-62,'B5563F',1,900,ltr=True); [bar(c,-10,4,38,4,2,'C9B8A8')]
def d3(c,u,d):
    hit=u-2.25; c.save(); zm(c,L(1.06,1.14,ez(u/2)),540,1500); shake(c,hit,10); wedding(c,u+8,.15)
    [(chair(c,x-26,G-30,.95),sitf(c,w,x,G-30,1,mood='smile' if hit<.05 else 'shock',t=u+x,look=.6)) for w,x in(('uncle',110),)]
    fig(c,'noor',985,G-10,S,-1,lh=(-60,90) if hit<0 else (-70,-20),rh=(70,60) if hit<0 else (60,-60),mood='laugh' if u<1.5 else 'shock',t=u,look=.5); fig(c,'elias',590,G-46,S,1,lh=(-50,110),rh=(L(60,108,ez((u-1.6)/.3)),L(100,10,ez((u-1.6)/.3))),mood='laugh' if u<1.5 else 'shock',t=u+1,look=.5) 
    rock(c,435,G+92,.36)
    # Pia runs in with the cake, trips over the ribbon of a balloon
    run=u<1.45; x=L(-150,345,cl(u/1.45)); v=u-1.45; f_=cl(v/.55)
    if run: fig(c,'pia',x,G+60,1.12,1,lh=(-30,-10),rh=(108,-30),lean=.12,mood='laugh',t=u,**gait(x*1.5,.74)); wcake(c,x+88,G-195+6*math.sin(u*20),.66)
    else:
        a=1.25*eout(v,.4); c.save(); c.translate(x+60*eout(v,.5),G+60); c.rotate(a if v<1.2 else L(a,0,ez((v-1.2)/.4))); fig(c,'pia',0,0,1.12,1,lh=(40,-120) if v<1.2 else (-46,100),rh=(100,-110) if v<1.2 else (50,100),mood='shock' if v<1.4 else 'sad',t=u); c.restore()
        if hit<0: k=cl(v/.8); c.save(); c.translate(L(x+88,800,k),L(G-195,G+30,k)-330*math.sin(math.pi*k*.92)*(1-k*.3)); c.rotate(2.7*k); wcake(c,0,60,.66); c.restore()
    if hit>0: splat(c,800,G+80,hit)
    c.restore(); bubble(c,'The cake!!',480,680,hit-.3,60,104)
def d4(c,u,d):
    # he sees it through the window, looks at his cake, and goes
    c.save(); zm(c,L(1.2,1.12,ez(u/1.5)),540,1460); hugohome(c,u+12,'shock'); k=ez((u-2.35)/.35); diningtable(c,800,G+10,360); x,w=go(430,560,u-1.9,.45,S); y_=0
    if k<=0: wcake(c,800,G-146,.74)
    out_=u>3.0; X=560+ (900*ein(u-3.0,1.3) if out_ else 0); cx=X+S*104
    fig(c,'hugos',X if u>1.9 and out_ else (x if u>1.9 else 430),G+10,S,1,lh=(-46,110) if k<=0 else (70,30),rh=(L(60,112,ez((u-2.1)/.25)),L(110,60,ez((u-2.1)/.25))) if k<=0 else (112,28),mood='shock' if u<1.3 else 'calm' if u<1.7 else 'smile' if u<2.6 else 'laugh',t=u,look=.9 if u<1.1 else .4,lean=.10*out_,**(w if 1.9<u<2.35 else gait(X-560,S) if out_ else {}))
    if k>0: wcake(c,L(800,cx+16,k),L(G-146,G-250,k)+5*math.sin(u*16)*out_,.74)
    c.restore(); bubble(c,'Oh no... their cake!',430,680,(u-.2) if u<1.5 else 0,-20,74); bubble(c,'They need me.',500,680,(u-1.65),-30,90)
def d5(c,u,d):
    c.save(); zm(c,L(1.04,1.12,ez((u-1.6)/1.5)),560,1480); wedding(c,u+16,.3); x,w=go(1330,800,u-.1,1.5,S); ar=u>1.6; splat(c,170,G+130,2)
    for w_,X,f,q in(('uncle',90,1,0),('tante',245,1,1)): j=26*abs(math.sin(u*7+q))*(u>2.4); fig(c,w_,X,G-40-j,S,f,lh=(-90,-50) if u>2.4 else (-50,110),rh=(96,-60) if u>2.4 else (60,100),mood='sad' if u<.9 else 'shock' if u<2.2 else 'laugh',t=u+q,look=.6)
    j=20*abs(math.sin(u*7))*(u>2.4); fig(c,'noor',430,G+10-j,S,1,lh=(-60,90) if u<2.5 else (-90,-40),rh=(60,100) if u<2.5 else (108,10),mood='sad' if u<.9 else 'shock' if u<2.2 else 'laugh',t=u,look=.6); fig(c,'pia',560,G+60-j,1.1,1,lh=(-50,100) if u<2.2 else (-90,-70),rh=(50,100) if u<2.2 else (96,-80),mood='sad' if u<.9 else 'shock' if u<2 else 'laugh',t=u,look=.6)
    sh=3*math.sin(u*30)*(1.6<u<2.4); fig(c,'hugos',x+sh,G+20,S,-1,lh=(70,30),rh=(112,28),mood='calm' if u<1.6 else 'shame' if u<2.4 else 'kind' if u<3 else 'laugh',t=u,look=.4,**(w if u<1.6 else {})); wcake(c,x-S*118+sh,G-240+5*math.sin(u*14)*(u<1.6),.76)
    u>2.4 and fall(c,u,('F7A8C0','FFFFFF','F5C83A','F28B70'),30,220,12); c.restore(); bubble(c,'Would... this one do?',620,640,(u-1.45) if u<2.75 else 0,150,76); bubble(c,'HUGO! You came!',470,640,u-2.85,-40,92)
def d6(c,u,d):
    c.save(); zm(c,L(1.1,1.26,ez((u-1)/2)),560,1440); wedding(c,u+22,.6); st=ez((u-.7)/.5); chair(c,650,G-6,1.0,'E2574C',1); 
    c.save(); c.translate(590,G-330); c.restore()
    fig(c,'hugos',L(560,690,st),G-6,S,1,hip=L(205,150,st),lf=(L(-34,70,st),0),rf=(L(34,100,st),0),lh=(L(-46,30,st),L(110,96,st)),rh=(L(60,86,st),L(100,L(80,-40,ez((u-2.2)/.3)*(1-ez((u-3.3)/.3))),st)),mood='smile' if u<1.4 else 'shock' if u<1.9 else 'kind',t=u,look=.3)
    if u>2.1: z=(u*.7)%1; ell(c,720,G-6-S*430+70*z,7,11); fill(c,'8FD8FF',1-z*.5)
    ltable(c,880,G+130,380); wcake(c,880,G-78,.72); card(c,740,G-94,.8)
    fig(c,'noor',330,G+40,S,1,lh=(-46,110),rh=(L(104,112,st),L(30,-10,st)),mood='kind',t=u,look=.6); fig(c,'elias',130,G+20,S,1,lh=(-46,110),rh=(70,70),mood='smile',t=u+1,look=.6); c.restore()
    bubble(c,'This chair was always yours.',540,560,u-1.3,-180,66)
def d7(c,u,d):
    c.save(); zm(c,L(1.12,1.0,ez(u/2.2)),540,1580); wedding(c,u+30,1); BT_=.5
    def dn(w,x,y,s,o,m='laugh',f=1): p=(u/BT_)*math.pi/1.5+o; q=math.sin(p); b=abs(q); fig(c,w,x+16*q,y-24*b,s,f,lh=(-110,-60+34*q),rh=(110,-60-34*q),lf=(-40,-22*max(0,q)),rf=(40,-22*max(0,-q)),lean=.09*q,tilt=-.1*q,mood=m,t=u+o)
    dn('uncle',120,G-60,.86,.4); dn('tante',945,G-60,.86,1.2,f=-1); dn('noor',350,G-10,S,0); dn('elias',545,G-20,S,1.57); dn('hugos',745,G+20,S,.6); dn('pia',560,G+130,1.12,2); fall(c,u,('F7A8C0','FFFFFF','F5C83A','F28B70'),30,150,11); [glow(c,(i*271+40*math.sin(u+i))%1080,1150+(i*97)%500,26,'FFF0A0',.7) for i in range(12)]; c.restore(); u>1.7 and moral(c,u-1.7,'Leave one chair open.','Someone is waiting.')
SH=[(4.2,d1),(5.0,d2),(4.3,d3),(4.5,d4),(4.7,d5),(4.6,d6),(6.8,d7)]
def acc(m,t,f,v,d=.3): x=_env(d); m.add(t,v*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.08)*sum(np.sin(2*np.pi*f*n*x*(1+.0025*o))/n**.9*np.exp(-n*f/3200) for n in range(1,8) for o in(-1,1))*.6)
from stick import _env
def audio(T,s):
    m=Fx(T); b=.27; W=[CH_('G2 D3 B3 D4 G4'),CH_('E2 B2 G3 B3 E4'),CH_('C3 G2 G3 C4 E4'),CH_('D3 A2 F#3 A3 D4')]
    def waltz(t0,t1,v=1):
        t=t0;i=0
        while t<t1-.2:
            q=W[(i//2)%4]; m.pluck(t,q[i%2],.30*v,1.2); [acc(m,t+j*b,f,.026*v,.2) for j in(1,2) for f in q[2:] if t+j*b<t1-.1]; t+=3*b; i+=1
    def mel(t,q,v=.055,end=99):
        for w in q.split():
            n,l=(w.split(':')+['1'])[:2]; l=float(l)
            if n!='-' and t<end: acc(m,t,N_(n),v,l*b*.96)
            t+=l*b
    waltz(.05,s[1]); mel(.05,'D5:2 B4 G4:2 B4 D5 E5 D5 B4:3 C5:2 E5 G5:2 E5'); m.noise(0,T-.3,200,1200,.010,.4); m.laugh(.2,5,220,.07); m.pop(1.95,520,.12)
    play(m,keys,s[1],s[2],[CH_('E3 G3 B3 E4'),CH_('C3 E3 G3 C4'),CH_('A2 E3 A3 C4'),CH_('B2 F#3 A3 D#4')],.31,(0,1,2,3),.10,4); m.pop(s[1]+.4,440,.14); m.pop(s[1]+2.4,240,.15); [m.step(s[1]+3.1+i*.2) for i in range(6)]; mel(s[1]+.6,'B4:3 G4:3 E4:3 F#4:3',.022)
    waltz(s[2],s[2]+1.5); mel(s[2]+.05,'G5 F#5 E5 D5 C5 B4',.05); [m.step(s[2]+.05+i*.13) for i in range(11)]; m.rise(s[2]+1.5,.75,500,1400,.09); m.thud(s[2]+2.25); m.noise(s[2]+2.25,.35,120,1500,.26); m.pop(s[2]+2.6,200,.2); m.pad(s[2]+2.4,s[3]+.3,[110,130.8,155.6],.045)
    m.heart(s[3]+.3); m.heart(s[3]+1.0); m.pop(s[3]+.25,300,.14); m.pop(s[3]+1.7,560,.17); play(m,mari,s[3]+1.6,s[4],[CH_('G3 B3 D4 G4'),CH_('C4 E4 G4 C5'),CH_('D4 F#4 A4 D5')],.135,(0,1,2,3),.15,7); [m.step(s[3]+3+i*.13) for i in range(11)]
    [m.step(s[4]+.1+i*.22) for i in range(7)]; m.pad(s[4],s[4]+2.6,[146.8,196,246.9],.03); m.pop(s[4]+1.5,300,.14); m.chime(s[4]+2.45); m.noise(s[4]+2.4,2.3,500,2600,.05,9); m.laugh(s[4]+2.7,7,420,.12); m.pop(s[4]+2.9,560,.16); waltz(s[4]+2.4,s[5]); mel(s[4]+2.4,'G5:2 B5 D6:3 B5:2 G5')
    play(m,keys,s[5],s[6],[CH_('G3 B3 D4 G4'),CH_('E3 G3 B3 E4'),CH_('C3 E3 G3 C4'),CH_('D3 F#3 A3 D4')],.27,(0,1,2,3,2,1),.11,6); mel(s[5]+.05,'B4:3 D5:3 G5:2 F#5 E5:3 D5:3',.035); m.chime(s[5]+1.9); m.pop(s[5]+1.35,440,.13)
    waltz(s[6],T-1.1,1.05); mel(s[6]+.05,'D5:2 B4 G4:2 B4 D5 E5 D5 G5:3 E5:2 G5 B5:2 G5 A5 G5 F#5 G5:6',.06,T-.9); m.laugh(s[6]+.3,7,250,.09); m.laugh(s[6]+.8,7,430,.09); m.chime(s[6]+1.8); crickets(m,s[6]+1,T-.5,.008); [m.noise(s[6]+i*3*b+b*j,.05,1200,5000,.05) for i in range(6) for j in(1,2)]; return m.out()
if __name__=='__main__': main(SH,audio,'stick-chair.mp4')
