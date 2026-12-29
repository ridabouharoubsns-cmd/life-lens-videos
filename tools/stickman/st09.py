from stick import *
S=.92; OX,OY=850,1540; BG=GY+40
ck=lambda k,s=.8,cut=0,dx=20,dy=14:(lambda c:cake(c,dx,dy,s,k,cut))
def head(x,y,s,face=1,hip=205,lean=0): return x+face*s*179*math.sin(lean),y-s*(hip+165*math.cos(lean)+88)
def d1(c,u,d):
    op=ez((u-1.35)/.3); got=u>2.15; c.save(); zm(c,L(1.12,1.2,ez(u/d)),640,1700); kitchen(c,u); oven(c,OX,OY,u,1-.8*op,op,None if got else (lambda c:cake(c,0,40,.85,'burnt')))
    smoke(c,OX,OY-330 if not op else OY-200,u+3,1.15,16,h=720,w=170); q=ez((u-1.0)/.35)*(1-ez((u-2.2)/.4)); X=L(L(430,560,q),470,ez((u-2.2)/.5)); co=u>2.9; cj=.10*abs(math.sin(u*9))*(co and u<4.3)
    fig(c,'pip',X,BG,S*1.05,1,205,lh=(L(-60,100,q) if not got else 90,L(-60+10*math.sin(u*17),30,q) if not got else 60),rh=(L(70,150,q) if not got else 104,L(-70+10*math.sin(u*17+1),40,q) if not got else 50),lean=.22*q+cj,tilt=cj,mood='shock' if u<2.7 else 'hot' if u<3.9 else 'sad',t=u,look=.4,hold=ck('burnt',.8) if got else None)
    if got: smoke(c,X+130,BG-260,u,.7,6,h=230,w=40,s=.5)
    c.restore(); pill(c,'First day at work',ez((u-.2)*4)*(1-ez((u-2.7)*4)),180,84); bubble(c,'Cough! Cough!',400,900,(u-3.0) if u<4.2 else 0,40,60)
def d2(c,u,d):
    c.save(); zm(c,1.14,480,1700); shake(c,u-1.35,8); kitchen(c,u+5); oven(c,OX,OY,u,0,1); smoke(c,OX,OY-220,u+9,.5,8,h=520); x,w=go(-200,290,u-.1,1.0,S*1.05); an=1.2<u<2.8; pr=u>=2.8; a=abs(math.sin(u*9))*an
    fig(c,'pip',680,BG,S*1.05,-1,205-26*ez((u-1.3)/.3),lh=(90,60),rh=(104,50),lean=-.12*ez((u-1.3)/.3)*(u<2.8),tilt=.1*(u>1.7),mood='sad' if u<1.3 else 'shock' if u<1.9 else 'shame' if u<3.4 else 'smile',t=u,look=.2,hold=ck('burnt',.8))
    b=back(u-2.8,.45) if pr else 0
    fig(c,'bruno',x,BG,S,1,lh=(L(-60,-70,b),L(60-150*a,70,b)),rh=(L(130,50,b),L(-10-60*a,20,b)),lean=L(.14*an,-.1,b),tilt=-.12*b,mood='shock' if u<1.2 else 'angry' if not pr else 'calm',t=u,look=.4,**(w if u<1.1 else {}))
    c.restore(); bubble(c,'You burnt it?!',480,740,(u-1.3) if u<2.75 else 0,-150,78); bubble(c,'Watch a master!',480,740,u-2.95,-150,74)
def egg(c,x,y,r=0): c.save(); c.translate(x,y); c.rotate(r); ell(c,0,0,17,23); out(c,'FFF3E0',5); c.restore()
def tbl(c,x=470): diningtable(c,x,GY+100,430)
def d3(c,u,d):
    c.save(); zm(c,1.14,560,1700); kitchen(c,u+10); jug=u<1.9; put=u-2.35; op=ez((put+.35)/.25)*(1-ez((put-.75)/.25)); inn=put>.35
    oven(c,OX,OY,u,1,op,(lambda c:cake(c,0,40,.85,'raw')) if inn else None)
    X=L(400,600,ez((u-2.05)/.4)); X=L(X,430,ez((u-3.4)/.4)); fr=ez((u-2.3)/.25)*(1-ez((u-3.0)/.3)); dn=u>3.4
    fig(c,'pip',165,BG+60,S*1.05,1,lh=(-40,90),rh=(L(50,70,jug),L(90,-10,.5+.5*math.sin(u*8)) if jug else 80),mood='smile' if u<.6 else 'laugh' if u<2 else 'smile',t=u,look=.6)
    ln=None
    if jug: rh=(90,L(40,10,abs(math.sin(u*8)))); lh=(-70,L(10,40,abs(math.sin(u*8))))
    elif not inn: rh=(104+50*fr,40); lh=(90+40*fr,56)
    else: rh=(L(150,50,ez((u-3.3)/.3)),L(40,20,ez((u-3.3)/.3))); lh=(L(130,-70,ez((u-3.3)/.3)),L(56,70,ez((u-3.3)/.3)))
    fig(c,'bruno',X,BG-10,S,1,lh=lh,rh=rh,lean=.16*fr-.08*dn,tilt=-.1*jug-.12*dn,mood='laugh' if jug else 'smile' if not dn else 'calm',t=u,look=.3,hold=ck('raw',.8) if not jug and not inn else None)
    if jug:
        for i in range(4): z=(u*1.15+i/4)%1; egg(c,X-132+300*z,BG-290-440*4*z*(1-z),u*9+i)
        tbl(c); cake(c,470,GY-52,.8,'raw'); [(ell(c,400+40*i,GY-150-50*((u*1.4+i*.3)%1),20,16),fill(c,'FFFFFF',.7*(1-(u*1.4+i*.3)%1))) for i in range(5)]
    else: tbl(c); rr(c,360,GY-120,70,64,14); out(c,'FFFFFF',6); egg(c,560,GY-76,1.4); egg(c,600,GY-76,1.7)
    c.restore(); pill(c,'The master at work',ez((u-.1)*4)*(1-ez((u-1.9)*4)),180,80); bubble(c,'Perfect. As always.',540,740,u-3.7,-80,68)
def broom(c): bar(c,0,-150,0,150,9,'C98A4E'); c.move_to(-26,150); c.line_to(26,150); c.line_to(44,230); c.line_to(-44,230); c.close_path(); out(c,'F5C83A',6)
def zzz(c,x,y,t):
    for i in range(3): z=(t*.5+i/3)%1; c.save(); c.translate(x+70*z+14*math.sin(z*7),y-190*z); c.scale(.5+.8*z,.5+.8*z); text(c,'Z',90,0,-80,'2F5D8A',math.sin(math.pi*z),900,ltr=True); c.restore()
def stool(c,x,y): [bar(c,x+q*46,y,x+q*30,y-84,10,'6B4530') for q in(-1,1)]; rr(c,x-62,y-100,124,22,10); out(c,'C2703A',6)
def d4(c,u,d):
    B=4.75; k=ez((u-1.5)/2.8); c.save(); zm(c,L(1.12,1.2,ez((u-1)/3)),560,1650); sh=2.5*k*(u<B); c.translate(sh*math.sin(u*60),sh*math.cos(u*47)); shake(c,u-B,34); kitchen(c,u+16,clock=u*5.2+.4)
    oven(c,OX,OY,u,1,0,lambda c:cake(c,0,40,.85,'raw' if u<1.1 else 'gold' if u<2.2 else 'burnt')); k>0 and smoke(c,OX,OY-330,u+2,k*1.2,16,h=700,w=170)
    stool(c,250,BG+4); br=.05*math.sin(u*2.6); fig(c,'bruno',250,BG,S,1,96,(96,0),(150,0),(-30,96),(40,96),-.12+br,.3+br,'calm',.3,0); zzz(c,330,BG-420,u)
    al=u>1.9; X=L(620,440,ez((u-2.5)/.5)); tap=u>3.0; sw=math.sin(u*6)
    if not al: fig(c,'pip',640,BG+40,S*1.05,-1,lh=(70,70),rh=(80+16*sw,50),lean=.1,mood='smile',t=u,hold=lambda c:(c.rotate(.2*sw+.25),broom(c)))
    else: fig(c,'pip',X,BG+40,S*1.05,1 if u<2.5 else -1,lh=(-60,L(100,-60+30*math.sin(u*15),tap)),rh=(L(60,140,ez((u-3)/.2)),L(80,20+20*math.sin(u*17),ez((u-3)/.2))),mood='shock',t=u,look=.5)
    if u>B: glow(c,OX,OY-200,1500*eout(u-B,.3),'FFD27A',1); tint(c,'4A4448',ez((u-B-.1)/.35))
    c.restore(); bubble(c,'Chef...? CHEF!',560,860,(u-3.05) if u<B else 0,-20,72)
    if u>B: c.save(); q=back(u-B,.3); c.translate(540,820); c.scale(q,q); c.rotate(-.08); [text(c,'BOOM!',220,a,-240+b,'5A1E1A',1,900,ltr=True) for a in(-10,10) for b in(-10,12)]; text(c,'BOOM!',220,0,-240,'FFD24A',1,900,ltr=True); c.restore()
def memo(c,u): kitchen(c,u); oven(c,OX,OY,u,0,1); fig(c,'brunokid',500,GY+80,1.12,1,lh=(90,60),rh=(104,50),tilt=.12,mood='sad',t=u,hold=ck('burnt',.8)); smoke(c,630,1390,u,.6,6,h=240,w=40,s=.6); tint(c,'C98A3A',.34)
def d5(c,u,d):
    c.save(); zm(c,1.16,520,1680); kitchen(c,u+24); oven(c,OX,OY,u,0,.6); 
    for i in range(3): bar(c,OX-60+60*i,OY-170,OX-90+90*i,OY-330-20*i,6,'5B6B7E')
    sq=ez((u-1.6)/.5)*(1-ez((u-2.3)/.3)); bl=.02*math.sin(u*2)
    fig(c,'bruno',300,BG,S,1,lh=(90,64),rh=(104,54),tilt=.12*ez((u-1.5)/.6),mood='shock' if u<2.0 else 'shame',t=u,look=.5,hold=ck('burnt',.92)); hx1=head(300,BG,S*1.05); soot(c,hx1[0],hx1[1],84)
    fig(c,'pip',790,BG,S*1.05,-1,lh=(90,60),rh=(104,50),mood='shock' if u<1.2 else 'kind',t=u,look=.5,hold=ck('burnt',.8)); hx2=head(790,BG,S*1.05*.8,-1); soot(c,hx2[0],hx2[1]-14,34)
    smoke(c,430,BG-260,u,.8,6,h=300,w=40,s=.55); smoke(c,690,BG-220,u+1,.5,5,h=240,w=30,s=.4); f=1-ez(u/1.1)
    if f>0: tint(c,'5A5054',.95*f)
    c.restore(); think(c,560,600,270,u-2.35,lambda c:memo(c,u),350,1060); pill(c,'His own first day...',ez((u-2.7)*4),1660,72)
def d6(c,u,d):
    c.save(); zm(c,L(1.16,1.26,ez((u-2.2)/1.5)),520,1640); kitchen(c,u+31); oven(c,OX,OY,u,0,1); smoke(c,OX,OY-300,u,.25,6,h=400)
    gv=ez((u-1.9)/.4); eat=ez((u-2.9)/.35); got=u>2.5; gone=u>3.35; hp_=L(205,150,ez(u/.5))
    fig(c,'bruno',270,BG,S,1,hp_,lh=(-40,100) if u<3.9 else (-60,60),rh=(L(L(60,150,gv),62,eat),L(L(90,40,gv),-30,eat)) if u<4.0 else (150,30),lean=.1,tilt=.06,mood='shame' if u<2.5 else 'shock' if u<3.2 else 'calm' if u<4 else 'laugh',t=u,look=.4,hold=(lambda c:slice_(c,20,10,.8 if not gone else .8)) if got and not gone else None); h=head(270,BG,S*1.05,1,hp_,.1); soot(c,h[0],h[1],70)
    cut=u>1.7; sl=u>1.35; tbl(c,800); cake(c,840,GY-52,.95,'burnt',u>1.35)
    kn=1.0<u<1.5
    fig(c,'pip',620,BG,S*1.05,1 if u<1.75 else -1,lh=(-30,90),rh=(L(110,130,kn),30+26*math.sin(u*14)*(.5<u<1.4)) if u<1.75 else (L(80,130,gv),L(60,24,gv)),lean=.12,mood='smile' if u<3.5 else 'laugh',t=u,look=.4,hold=(lambda c:(bar(c,0,0,30,0,10,'5B3A2A'),bar(c,34,0,110,-6,9,'DDE3EA'))) if u<1.55 else (lambda c:slice_(c,20,10,.8)) if 1.7<u<2.5 else None)
    c.restore(); bubble(c,'I am sorry, Pip.',400,770,(u-.25) if u<1.85 else 0,-60,68); bubble(c,'The inside is good!',620,770,(u-2.0) if u<3.6 else 0,40,68); bubble(c,'Mmm! Delicious!',430,770,u-3.75,-60,72)
    if u>4.1: [heart(c,300+40*math.sin(u*3+i*2),1010-160*((u*.6+i/3)%1),1.1,1-((u*.6+i/3)%1)) for i in range(3)]
def d7(c,u,d):
    c.save(); zm(c,L(1.2,1.1,ez(u/2.4)),540,1700); kitchen(c,u+38); oven(c,OX+70,OY,u,1,0,lambda c:cake(c,0,40,.85,'gold')); j=abs(math.sin(u*6))*24*(u>1.5); hi=ez((u-1.5)/.25)*(1-ez((u-2.1)/.3))
    fig(c,'bruno',220,BG,S,1,lh=(-50,90) if u<2.1 else (-70,-60+12*math.sin(u*9)),rh=(L(L(104,60,ez((u-2.2)/.3)),180,hi),L(24,-40,hi)),mood='kind' if u<1.4 else 'laugh',t=u,look=.4)
    fig(c,'pip',830,BG-j,S*1.05,-1,lh=(-50,90) if u<2.1 else (-70,-70),rh=(L(104,180,hi),L(30,-130,hi)),mood='smile' if u<1.4 else 'laugh',t=u,look=.4)
    tbl(c,530); cake(c,530,GY-52,1.15,'party',0,3,u); u>2.2 and fall(c,u,('E2574C','F5C83A','3F8FC9','F7A8C0','6CC25F'),36,230,14); c.restore()
    if u<2.4: pill(c,'Try again, together.',ez((u-.2)*4)*(1-ez((u-2.0)*4)),180,76)
    moral(c,u-2.6,'Be patient.','You were a beginner too.') if u>2.6 else None
SH=[(4.5,d1),(4.7,d2),(5.2,d3),(5.6,d4),(5.2,d5),(5.5,d6),(6.8,d7)]
def tuba(m,t,f,v): x=_env(.32); m.add(t,v*np.minimum(1,x/.012)*np.exp(-6*x)*sum(np.sin(2*np.pi*f*n*x)/n**1.3 for n in range(1,7)))
def clar(m,t,f,v): x=_env(.2); m.add(t,v*np.minimum(1,x/.01)*np.minimum(1,(.2-x)/.05)*sum(np.sin(2*np.pi*f*n*x)/n for n in(1,3,5)))
from stick import _env
def audio(T,s):
    m=Fx(T); A=[CH_('F2 C3 A3 C4'),CH_('F2 C3 A3 C4'),CH_('G2 D3 Bb3 D4'),CH_('C2 G2 Bb3 E4')]; mel=[CH_('F5 A5 C6 A5 G5 E5'),CH_('F5 C5 A5 F5 D5 C5'),CH_('G5 Bb5 D6 Bb5 A5 G5'),CH_('E5 G5 Bb5 C6 G5 E5')]
    def oom(a,b,st=.23,v=1,mm=1):
        play(m,tuba,a,b,A,st*2,(0,1),.15*v,4); play(m,mari,a+st,b,A,st*2,(3,2),.12*v,4); mm and play(m,clar,a,b,mel,st,(0,None,1,2,None,3,4,None),.028*v,8)
    oom(.1,s[1]+.9,.23); oom(s[1]+2.8,s[2]); oom(s[2],s[3],.18); oom(s[3],s[3]+1.9,.3,.8,0); play(m,tuba,s[3]+2,s[3]+4.6,[CH_('F2 F#2 G2 G#2')],.17,(0,1,2,3),.17,4); m.pad(s[4]+1.6,s[5]+1.9,[130.8,164.8,220],.035); play(m,bell,s[4]+2.4,s[5],[CH_('F5 A5 C6'),CH_('D5 F5 A5')],.4,(0,1,2),.06,6); play(m,mari,s[5]+.2,s[5]+3.6,[CH_('F3 A3 C4 F4'),CH_('Bb3 D4 F4 A4')],.3,(0,2,1,3),.12); oom(s[5]+3.7,T-1.2,.2,1.1)
    m.noise(0,s[1],200,1400,.03,7); m.noise(.1,2.2,2000,6000,.03,14); m.noise(1.35,.3,300,1200,.12); m.pop(2.2,250,.15); [m.noise(t,.16,300,2200,.16) for t in(3.0,3.3,3.75)]
    [m.step(s[1]+.15+i*.2) for i in range(5)]; m.thud(s[1]+1.35); [m.pop(s[1]+1.4+i*.17,150+25*(i%2),.22) for i in range(7)]; m.chime(s[1]+2.95)
    [m.pop(s[2]+.1+i*.22,560+120*(i%3),.1) for i in range(8)]; m.noise(s[2]+2.1,.25,300,1200,.1); m.noise(s[2]+3.15,.2,200,900,.14); m.chime(s[2]+3.5)
    [m.pop(s[3]+.1+i*.25,1200 if i%2 else 900,.05) for i in range(16)]; [m.noise(s[3]+.3+i*1.3,.6,90,420,.1,22) for i in range(4)]; m.noise(s[3]+1.6,3.1,200,2000,.06,9); m.rise(s[3]+1.9,.3,400,800,.1); m.rise(s[3]+3,.4,500,900,.08); m.rise(s[3]+3.8,.9,200,900,.09); m.thud(s[3]+4.75); m.thud(s[3]+4.8); m.noise(s[3]+4.75,1.1,60,5000,.3)
    m.noise(s[4]+.2,1.4,1500,5000,.03); m.pop(s[4]+1.4,300,.12); m.pop(s[4]+1.75,200,.14); m.chime(s[4]+2.5)
    [m.noise(s[5]+.5+i*.22,.12,1500,5000,.05) for i in range(4)]; m.pop(s[5]+2.05,480,.15); [m.noise(s[5]+3.1+i*.2,.08,600,2500,.09) for i in range(3)]; m.chime(s[5]+3.7); m.laugh(s[5]+4.1,6,220,.17)
    m.noise(s[6]+1.6,.09,900,6000,.35); m.laugh(s[6]+1.8,7,230,.17); m.laugh(s[6]+2,7,390,.13); m.chime(s[6]+3.3); return m.out()
if __name__=='__main__': main(SH,audio,'stick-cake.mp4')
