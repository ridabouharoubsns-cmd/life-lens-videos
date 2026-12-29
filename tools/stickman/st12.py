from stick import *
S=.92
def nsit(c,u,mood='smile',rh=(70,60),tilt=0,hold=None,face=1,x=300,lh=(60,70),look=.4):
    armchair(c,x,GY+30); fig(c,'nana',x-10,GY+26,S,face,118,(96,0),(146,0),lh,rh,.0,tilt,mood,u,look,hold); 
def tableset(c,u,h1=1,h2=1,ring=0): smalltable(c,590,GY+50); oldphone(c,590,GY-96,ring,u,.9); tea(c,510,GY-86,h1,u); tea(c,672,GY-86,h2,u,'D98A6A')
def cupm(c): tea(c,0,20,0)
def d1(c,u,d):
    c.save(); zm(c,L(1.12,1.24,ez(u/d)),500,1640); nanaroom(c,u,1,0); sd=u>3.1; nsit(c,u,'smile' if not sd else 'sad',(L(70,110,ez((u-1.2)/.4)*(1-ez((u-2.7)/.4))),L(60,40,ez((u-1.2)/.4)*(1-ez((u-2.7)/.4)))),.04+.12*ez((u-3)/.6)); tableset(c,u,1-ez((u-2.2)/1.5),1-ez((u-2.2)/1.5))
    c.restore(); pill(c,'Every evening, she waits.',ez((u-.2)*4)*(1-ez((u-3.4)*4)),180,72)
def laptop(c,x,y): c.move_to(x-70,y-6); c.line_to(x+70,y-6); c.line_to(x+84,y+6); c.line_to(x-84,y+6); c.close_path(); out(c,'B9C6D2',6); c.save(); c.translate(x+66,y-4); c.rotate(.22); rr(c,-10,-116,14,116,5); out(c,'8A96A4',6); c.restore(); glow(c,x,y-60,230,'9ACBFF',.55)
def deskf(c,x,y): [bar(c,x+q*230,y,x+q*230,y-150,16,'8A5A3E') for q in(-1,1)]; rr(c,x-280,y-182,560,34,10); out(c,'C98A4E',8)
def books(c,x,y,n=4): [(rr(c,x-60+6*((i*7)%4),y-28*(i+1),118,28,6),out(c,('E2574C','F5B82E','3FA07A','8A5BB5','4C9ED0')[i%5],5)) for i in range(n)]
def bigphone(c,k,u,off=0):
    if k<=.02: return
    c.save(); c.translate(540+(8*math.sin(u*60) if not off else 0),640); c.scale(k,k); c.rotate(.04); rr(c,-190,-250,380,500,44); out(c,'20243A',10); rr(c,-164,-222,328,444,26); fill(c,'EAF3FF' if not off else '12141F')
    if not off:
        ell(c,0,-90,84,84); out(c,'9FD3C8',7); c.save(); ell(c,0,-90,80,80); c.clip(); fig(c,'nana',-8,200,.68,1,mood='smile',t=.1); c.restore(); text(c,'Nana',74,0,-6,'20243A',1,900,ltr=True)
        for q,col in((-80,'E2574C'),(80,'4FB66A')): ell(c,q,160,40,40); out(c,col,6)
    c.restore()
def stu(c,u,mood,rh,lh=(96,66),tilt=.1,x=330,hold=None,lean=.08,face=1): bar(c,x-70,GY+30,x-70,GY-250,12,'5A6898'); rr(c,x-84,GY-270,26,170,12); out(c,'E2574C',6); rr(c,x-74,GY-86,150,26,12); out(c,'E2574C',7); bar(c,x,GY-60,x,GY+20,12,'5A6898'); fig(c,'omar',x,GY+30,S,face,112,(100,0),(150,0),lh,rh,lean,tilt,mood,u,.3,hold)
def d2(c,u,d):
    c.save(); zm(c,1.16,520,1640); flat(c,u); ty=u<1.0 or u>3.6; h=8*math.sin(u*22)*ty; fl=ez((u-2.7)/.3)*(1-ez((u-3.4)/.3)); lk=1.0<u<3.4
    stu(c,u,'calm' if u<1 else 'smile' if u<1.7 else 'sad' if u<2.8 else 'calm',(L(130,150,fl),L(40+h,50,fl)),(110,44-h),.1+.12*lk); deskf(c,650,GY+70); laptop(c,540,GY-116); books(c,830,GY-112)
    off=u>3.05; bz=1.0<u<3.05; c.save(); c.translate(680+(4*math.sin(u*70) if bz else 0),GY-118); c.scale(1,.42); rr(c,-34,-20,68,44,8); out(c,'20243A',6); not off and (rr(c,-26,-13,52,30,4),fill(c,'BFE2FF')); c.restore(); bz and glow(c,680,GY-130,130,'9ACBFF',.6)
    c.restore(); bigphone(c,back(u-1.05,.35)*(1-ez((u-2.95)/.25)) if u>1.05 else 0,u); bubble(c,'Later...',480,830,u-3.3,-90,82)
DAYS=((1,1.0,'smile',.0),(9,.45,'calm',.1),(20,.06,'sad',.2))
def d3(c,u,d):
    n=min(2,int(u/1.65)); q=u-1.65*n; D,lf,md,tl=DAYS[n]; c.save(); zm(c,1.2+.03*q,L(420,520,n/2),1600); nanaroom(c,u+9,lf,(.1,.45,.95)[n]); nsit(c,u,md,((70,60),(70,60),(-20,84))[n],tl); tableset(c,u,(1,.5,0)[n]*(1-.6*cl(q/1.6)),(1,.4,0)[n]*(1-.6*cl(q/1.6)))
    n==2 and tint(c,'141A40',.28); k=1-ez(q/.2) if n else 0; k and tint(c,'FFF3D6',k); c.restore(); pill(c,'Day %d'%D,ez(q*6)*(1-ez((q-1.5)*8)*(n<2)),180,96)
def d4(c,u,d):
    c.save(); zm(c,1.14,620,1600); flat(c,u+8); q=ez((u-.1)/.4); fallk=cl((u-1.0)/1.3); x,w=go(430,560,u,.5,S); pk=ez((u-2.2)/.35)*(1-ez((u-2.75)/.35)); got=u>2.55
    bx=1.0>u>.0; fig(c,'omar',x,GY+30,S,1,L(205,120,pk),lh=(L(-40,-50,pk),L(100,60,pk)),rh=(L(L(100,110,q),L(110,104,ez((u-2.7)/.4)),got),L(L(-70,10,ez((u-.8)/.3)),L(140,20,ez((u-2.75)/.35)),ez((u-2.1)/.35))),lean=.1+.5*pk,tilt=-.1*q+.24*ez((u-1.2)/.4),mood='calm' if u<1.1 else 'shock' if u<1.7 else 'smile' if u<3.4 else 'shame',t=u,look=.4,hold=(lambda c:(c.translate(20,-30),oldphoto(c,.42))) if got else (lambda c:(rr(c,-14,-90,46,120,5),out(c,'8A5BB5',6))) if u>.35 and u<2.2 else None,**(w if u<.5 else {}))
    if u>=2.2: rr(c,860,GY+16,120,34,6); out(c,'8A5BB5',6)
    if not got and u>.9: z=fallk; c.save(); c.translate(730+90*math.sin(z*9)*(1-z*.6),L(1190,GY+34,z)); c.rotate(.5*math.cos(z*9)*(1-z)); c.scale(1,L(1,.45,ez((z-.8)/.2))); oldphoto(c,.42); c.restore()
    c.restore(); e=back(u-3.2,.45) if u>3.2 else 0
    if e>.02: tint(c,'0B1030',.5*min(1,e)); c.save(); c.translate(540,800); c.rotate(-.04); c.scale(e,e); oldphoto(c,2.9); c.restore()
def d5(c,u,d):
    c.save(); zm(c,1.1,540,1700); sky(c,'8FCDEB','FFF0C8'); sun(c,860,420,84,u); cloud(c,(u*16+200)%1500-200,560,1); cloud(c,(u*10+900)%1500-200,330,.8)
    c.move_to(-300,2300); [c.line_to(x,1430-70*math.sin((x+200)*.0032)) for x in range(-300,1500,30)]; c.line_to(1500,2300); c.close_path(); fill(c,'9CCB68'); c.rectangle(-300,1500,1900,900); fill(c,'86BD5A'); grass(c,'5E9A4A',u); X,w=go(150,430,u,3.0,S*.93); X2,w2=go(470,770,u,3.0,S*.62); st=u>3.0; hd_=hand(X2,GY+50,1.05*.62,1,(80,-90)); kx,ky=L(700,820,cl(u/4)),860+30*math.sin(u*2)
    c.move_to(*hd_); c.curve_to(hd_[0]+20,hd_[1]-120,kx-40,ky+200,kx,ky); stroke(c,'FFFFFF',4); kite(c,kx,ky,u,1.1)
    fig(c,'omarkid',X2,GY+50,1.05,1 if u<3.1 else -1,lh=(-90,-40),rh=(80,-90) if u<3.1 else (-80,-90),lean=.12*(not st),mood='laugh',t=u,look=.3,**(w2 if not st else {})); fig(c,'nana',X,GY+20,S,1,lh=(-60,60),rh=(110,L(-20,60,ez((u-3)/.4))),lean=.1*(not st),mood='laugh' if u<3 else 'kind',t=u,look=.3,**(w if not st else {}))
    tint(c,'F2A54A',.2); c.restore(); p=C.RadialGradient(540,1200,480,540,1200,1150); p.add_color_stop_rgba(0,1,.96,.86,0); p.add_color_stop_rgba(1,1,.96,.86,.95); c.set_source(p); c.paint()
    bubble(c,'I will visit you every day!',520,650,(u-2.5),190,60)
def d6(c,u,d):
    D=1050*u; c.save(); zm(c,1.18,540,1700); park(c,u,D,cl(u/5)); w=math.sin(u*14); 
    for i in range(3): z=(u*2.4+i/3)%1; ell(c,480-130*z,GY+20-50*z*(1+i*.4),13,7); fill(c,('C8502E','EDA03C','F3BE55')[i],1-z)
    fig(c,'omar',540,GY+24-14*abs(w),S,1,205,lh=(-84,46+40*w),rh=(90,40-40*w),lean=.26,tilt=.0,mood='sad' if u<2.2 else 'angry' if 0 else 'hot',t=u,look=.4,hold=lambda c:oldphoto(c,.3),**gait(D*.52,S*1.35)); fall(c,u*2.4,('D9772E','EDA03C','C8502E','F3BE55'),40,170,14); c.restore(); bubble(c,'Please be home!',540,760,u-1.0,0,72)
def d7(c,u,d):
    c.save(); px=430*ez((u-1.15)/.9); zm(c,1.16,540,1640); c.translate(60*(1-ez((u-1.15)/.9))-px,0); op=ez((u-2.0)/.35); off=u>.95 and u<2.3; nanaroom(c,u+20,.04,1,not off,op)
    if op>.05: c.save(); c.rectangle(1180,930,220,486); c.clip(); glow(c,1290,1200,420,'FFD9A0',.9); c.restore()
    armchair(c,300,GY+30); tableset(c,u,0,0); run=ez((u-3.0)/.55); t1=u>1.6; hug=ez((u-3.45)/.4); x,w=go(150,250,u,.0+.01,S); 
    nx=L(190,930,0) if u<1.5 else L(190,860,ez((u-1.6)/1.7)); mv=1.6<u<3.3; g=gait((nx-190),S*.93) if mv else {}
    ox,v=go(1290,1008,u-2.75,.75,S); 
    if op>.3: fig(c,'omar',ox,GY-90+110*ez((u-2.75)/.6),S,-1,205,lh=(L(-50,120,hug),L(100,86,hug)),rh=(L(80,130,ez((u-2.8)/.4)),L(60,60,hug)) if u>2.6 else (-84,-10),lean=.1+.1*hug,tilt=.12*hug,mood='hot' if u<2.75 else 'sad' if u<3.7 else 'kind',t=u,look=.3,**(v if u>2.75 else {}))
    fig(c,'nana',nx,GY+30,S,-1 if not t1 else 1,200,lh=(L(-40,120,hug),L(100,60,hug)),rh=(L(110,60,ez((u-1)/.4)),L(-150,90,ez((u-1)/.4))) if u<2.4 else (L(L(60,20,ez((u-2.4)/.2)),130,ez((u-3.1)/.4)),L(L(90,-40,ez((u-2.4)/.2)),70,ez((u-3.1)/.4))),lean=.05+.1*hug,tilt=.06,mood='sad' if u<1.7 else 'shock' if u<3.2 else 'kind',t=u,look=.3,**g)
    if off: tint(c,'0E1238',.5)
    c.restore(); bubble(c,'Knock! Knock!',620,800,(u-1.25) if u<2.1 else 0,190,60); bubble(c,'Nana!',640,730,(u-2.65) if u<4.0 else 0,110,92)
    if u>3.9: [heart(c,480+60*math.sin(u*2+i*2),1010-190*((u*.55+i/3)%1),1.5,1-((u*.55+i/3)%1)) for i in range(3)]
def d8(c,u,d):
    c.save(); zm(c,L(1.24,1.14,ez(u/2.5)),520,1640); nanaroom(c,u+30,.04,1); nsit(c,u,'smile' if u<1 else 'laugh',(L(70,120,ez((u-.6)/.4)),L(60,30+6*math.sin(u*4),ez((u-.6)/.4))),-.03,(lambda c:tea(c,0,14,1,u)) if u>.8 else None)
    stool_=lambda x:([bar(c,x+q*46,GY+40,x+q*30,GY-50,10,'6B4530') for q in(-1,1)],rr(c,x-62,GY-66,124,22,10),out(c,'8A5A78',6)); stool_(880); fig(c,'omar',880,GY+36,S,-1,104,(96,0),(146,0),(60,70),(L(70,120,ez((u-.9)/.4)),L(60,30+6*math.sin(u*4+1),ez((u-.9)/.4))),0,-.03,'smile' if u<1.2 else 'laugh',u,.3,(lambda c:tea(c,0,14,1,u,'D98A6A')) if u>1.1 else None)
    smalltable(c,590,GY+50); oldphone(c,545,GY-96,0,u,.75); u<.8 and tea(c,480,GY-86,1,u); u<1.1 and tea(c,690,GY-86,1,u,'D98A6A'); c.save(); c.translate(640,GY-140); c.rotate(.06); oldphoto(c,.42); c.restore(); tint(c,'FF9A3C',.07); c.restore(); moral(c,u-2.4,'Someone is waiting.','Call them today.') if u>2.4 else None
SH=[(4.8,d1),(4.9,d2),(4.95,d3),(5.3,d4),(4.7,d5),(3.9,d6),(5.5,d7),(6.8,d8)]
def ding(m,t):
    for i in range(14): bell(m,t+i*.045,1450 if i%2 else 1700,.03)
def audio(T,s):
    m=Fx(T); pn=lambda m,t,f,v:m.piano(t,f,v,2.4); A=[CH_('A2 E3 A3 C4 E4'),CH_('F2 C3 F3 A3 C4'),CH_('C3 G3 C4 E4 G4'),CH_('G2 D3 G3 B3 D4')]; U=(0,2,3,4,3,2)
    play(m,pn,.2,s[1],A,.4,U,.085,6); play(m,pn,s[1]+.1,s[1]+1,A,.4,U,.07,6); m.pad(s[1]+3,s[2]+.4,[110,164.8],.03); play(m,pn,s[2]+.1,s[3]-.2,[CH_('A2 E3 A3 C4 E4'),CH_('F2 C3 F3 A3 C4'),CH_('D3 A3 D4 F4 A4')],.55,(0,4,3),.09,3); play(m,pn,s[3]+1.0,s[4],[CH_('F2 C3 F3 A3 C4'),CH_('G2 D3 G3 B3 D4')],.36,U,.075,6)
    play(m,bell,s[4]+.05,s[5],[CH_('C5 E5 G5 C6'),CH_('A4 C5 E5 A5')],.27,(0,1,2,3,2,1),.06,6); play(m,pn,s[4]+.05,s[5],[CH_('C3 G3 C4 E4 G4'),CH_('F2 C3 F3 A3 C4')],.54,(0,2,3),.09,3)
    play(m,pn,s[5]+.05,s[6],[CH_('A2 E3 A3 C4 E4'),CH_('F2 C3 F3 A3 C4'),CH_('G2 D3 G3 B3 D4')],.17,(0,2,3,4,3,2),.095,6); m.pad(s[5],s[6]+.8,[110,164.8,220],.035); m.pad(s[6]+2.6,T-.2,[130.8,196,261.6,329.6],.035); play(m,pn,s[6]+2.7,T-1.4,[CH_('C3 G3 C4 E4 G4'),CH_('F3 C4 F4 A4 C5'),CH_('G2 D3 G3 B3 D4'),CH_('C3 G3 C4 E4 G4')],.33,U,.11,6); play(m,bell,s[7]+2.4,T-1.6,[CH_('C6 G5 E5'),CH_('A5 F5 C5')],.66,(0,1,2),.045,3)
    [m.pop(.3+i*.5,1500 if i%2 else 1200,.022) for i in range(9)]; m.noise(0,s[1],200,900,.012,.4)
    [m.noise(s[1]+.05+i*.11,.03,1500,6000,.05) for i in range(9)]; [m.buzz(s[1]+1.1+i*.7,.42) for i in range(3)]; m.pop(s[1]+3.05,220,.18); [m.noise(s[1]+3.7+i*.11,.03,1500,6000,.05) for i in range(10)]
    [m.noise(s[2]+i*1.65,.35,700,4000,.05) for i in(1,2)]; m.noise(s[2]+3.3,1.7,200,900,.035,.8); m.noise(s[3]+.3,.3,500,2500,.05); m.rise(s[3]+1,1.2,900,420,.03); m.noise(s[3]+1.95,.2,300,1500,.05); m.thud(s[3]+2.2); m.chime(s[3]+3.3); m.heart(s[3]+4)
    m.bird(s[4]+.5); m.bird(s[4]+2); m.laugh(s[4]+.5,8,480,.12); m.laugh(s[4]+.9,7,340,.1); [m.step(s[5]+i*.15) for i in range(26)]; m.noise(s[5],3.9,300,1600,.045,.6)
    m.pop(s[6]+.95,700,.12); [m.thud(s[6]+t) for t in(1.3,1.55)]; [m.pop(s[6]+t,140,.4) for t in(1.3,1.55)]; m.noise(s[6]+2,.4,200,900,.08); m.chime(s[6]+2.75); [m.step(s[6]+1.7+i*.22) for i in range(7)]; m.heart(s[6]+3.7); m.heart(s[6]+4.6); m.laugh(s[7]+1.2,6,360,.11); m.laugh(s[7]+1.5,6,250,.12); m.pop(s[7]+.7,1300,.04); return m.out()
if __name__=='__main__': main(SH,audio,'stick-photo.mp4')
