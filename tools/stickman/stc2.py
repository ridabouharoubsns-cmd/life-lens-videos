from tube import *
Lp=L; S1=1.3; RN='BFD4FF'; RW='FFD39A'; RY=1420
def ln_(on=1,t=0): return lambda c:(c.translate(0,14),lantern(c,t,1.05,on))
def roof(c,u,wl,k=0,x=0,chim=1):
    """the flat ridge people stand on; wl = water level y"""
    c.save(); c.translate(x,0); 
    if chim: c.rectangle(40,RY-330,150,340); out(c,'8C5A52',9); [(c.move_to(44,RY-300+44*i),c.line_to(186,RY-300+44*i),c.set_source_rgba(0,0,0,.22),c.set_line_width(5),c.stroke()) for i in range(7)]; rr(c,22,RY-362,186,44,10); out(c,'A86E62',9)
    c.move_to(-500,RY); c.line_to(560,RY); c.line_to(700,RY+300); c.line_to(700,2300); c.line_to(-500,2300); c.close_path(); out(c,'6E3E58',10); c.save(); c.move_to(-500,RY); c.line_to(556,RY); c.line_to(695,RY+300); c.line_to(695,2300); c.line_to(-500,2300); c.close_path(); c.clip()
    for j in range(4):
        for i in range(-4,9): X=i*92+46*(j%2)+j*26; c.move_to(X,RY+34+j*62); c.curve_to(X+4,RY+86+j*62,X+84,RY+86+j*62,X+90,RY+34+j*62); c.set_source_rgba(.15,.04,.12,.5); c.set_line_width(7); c.stroke()
    c.restore(); rr(c,-500,RY-16,1080,40,18); out(c,'8E5470',9); c.restore()
def wet(c,u,n=130): rain(c,u,n)
def bob(u,x=0): return 9*math.sin(u*1.9+x),.022*math.sin(u*1.6+x)
def crew(c,u,free=1,mood='worry',nia=0,row=1,dl=1):
    man(c,'ebba',-262,34,1.12,1,96,.06,lh=(20,70),rh=(56,60),mood=mood,t=u,rim=RN,shadow=0,body=blanket('C9566B',.95)); man(c,'maro',-95,34,1.12,1,96,.05,lh=(30,70),rh=(50,66),mood=mood,t=u+1,rim=RN,shadow=0)
    if nia: man(c,'nia',90,26,1.28,1 if nia==1 else -1,104,.03,lh=(-40,60),rh=(60,40) if nia==1 else (104,-46+12*math.sin(u*7)),mood='worry' if nia==1 else 'cry',look=(0,.2) if nia==1 else (.6,-.1),t=u,rim=RW,shadow=0,hold=None)
    r=math.sin(u*2.6)*row; man(c,'dane',262,34,1.16,-1,104,.10+.14*r,lh=(70+18*r,46),rh=(86+22*r,40),mood='brave',t=u,rim=RW,shadow=0,body=_v)
from tube import _vest as _v
def ship(c,u,x,y,s=1,free=1,mood='worry',nia=0,row=1,k=0,tilt=0):
    b,r=bob(u); fr=lambda c:oar(c,205,-84,2.2+.34*math.sin(u*2.6)*row,250); rboat(c,x,y+b,s,r+tilt,u,lambda c:crew(c,u,free,mood,nia,row),front=fr); 
def mast(c,u,x,y,s): b,r=bob(u); c.save(); c.translate(x,y+b); c.scale(s,s); bar(c,372,-96,372,-300,12,'8A5A3A'); glow(c,372,-280,420,'FFC766',.5); c.translate(372,-296); lantern(c,u,1.15); c.restore()
def e1(c,u,d):
    c.save(); cam(c,u,d,1.0,1.06,540,1420); floodsky(c,u); house2(c,930,1330,250,270,'4A4468','33305A',1); house2(c,650,1290,190,180,'3E4A74','2A3260',0,0,1); flood(c,1350,u+3); 
    x=Lp(1500,815,eout(u-.7,2.6)); mast(c,u,x,1520,.74); ship(c,u,x,1520,.74,1,'worry',0,1); flood(c,1600,u,0); roof(c,u,1700,x=-110)
    w=10*math.sin(u*8)*(u>1.4); man(c,'nia',125,RY-2,S1*1.02,1,132,.18,lh=(30,60),rh=(58,40+4*math.sin(u*26)),mood='cry',look=(.3,.2),t=u,rim=RN,wind=.5)
    man(c,'otto',345,RY-2,S1,1,146,.04,lh=(-36,96),rh=(108,-60+3*w) if u>1.1 else (70,20),ha=(1.5,-.9),mood='worry' if u<1.4 else 'shock' if u<2.2 else 'smile',look=(.8,-.1),t=u,rim=RW if u>1.6 else RN,wind=.5,hold=ln_(1,u) if u<1.1 else None); 
    flood(c,1700,u+1,0); wet(c,u); c.restore(); pill(c,'The last boat.',ez((u-1.6)*4),210,92)
def e2(c,u,d):
    c.save(); cam(c,u,d,1.08,1.16,560,1360); floodsky(c,u+6); flood(c,1350,u+9); mast(c,u+6,905,1520,.74); ship(c,u+6,815,1520,.74,1,'worry',0,0)
    # one finger: one seat
    if .3<u<2.4: k=back(u-.3,.35); c.save(); c.translate(800,1010); c.scale(k,k); ell(c,0,0,98,98); out(c,'FFFFFF',9); text(c,'1',130,-36,-136,INK,1,900,ltr=True); rr(c,8,18,62,16,6); out(c,'C98A4E',5); rr(c,56,-34,14,60,5); out(c,'C98A4E',5); [bar(c,q,34,q,56,6,'8A5A3A') for q in(14,62)]; c.restore()
    flood(c,1600,u+6); roof(c,u,1700,x=-110); st=ez((u-1.0)/.5); tn=u>2.5
    man(c,'nia',125,RY-2,S1*1.02,1,120,.24,lh=(40,50),rh=(52,44+4*math.sin(u*26)),mood='cry',look=(.6,.1),t=u,rim=RN,wind=.5)
    man(c,'otto',Lp(345,365,st),RY-2,S1,1 if not tn else -1,146,.08 if not tn else .02,lh=(-36,96),rh=(100,10) if not tn else (76,60),mood='joy' if u<2.2 else 'shock' if u<3.4 else 'worry' if u<4.1 else 'tender',look=(.8,0) if not tn else (.9,.5),t=u,rim=RW,wind=.5,**(stride(u,8,26) if 1.0<u<1.5 else {}))
    flood(c,1700,u+7); wet(c,u+3); c.restore(); pill(c,'One seat left.',ez((u-.4)*4)*(1-ez((u-3)*4)),210,92)
def e3(c,u,d):
    # he lifts the child across
    c.save(); cam(c,u,d,1.12,1.06,540,1360); floodsky(c,u+12); flood(c,1350,u+15); go_=ez((u-3.3)/2.4); X=815+330*go_; k=ez((u-.7)/1.1); inb=u>1.9; mast(c,u+12,X,1520,.74); ship(c,u+12,X,1520,.74,1,'worry' if u<1.9 else 'smile',0 if not inb else (1 if u<2.9 else 2),go_>0)
    flood(c,1600,u+12); roof(c,u,1700,x=-110)
    ox=Lp(230,390,ez((u-.5)/.9)); a=(Lp(64,140,k),Lp(-20,-60,math.sin(math.pi*k))+Lp(20,20,k)); wv_=14*math.sin(u*7)
    man(c,'otto',ox,RY-2,S1,1,146,Lp(.02,.24,k)*(u<2.1)+.03,lh=a if not inb else (-30,104),rh=(a[0]+6,a[1]+16) if not inb else (Lp(112,104,ez((u-2.4)/.4)),Lp(20,-70,ez((u-2.4)/.4))+wv_*(u>2.8)),ha=(-.3,-.3) if not inb else (1.5,-1.2),mood='brave' if u<1.9 else 'tender',look=(.8,.1),t=u,rim=RW,wind=.5)
    if not inb: nx=Lp(250,800,k); ny=Lp(RY-150,1440,k)-210*math.sin(math.pi*k); man(c,'nia',nx,ny,S1*1.0,1,104,.05,lf=(-20,-6),rf=(26,-2),lh=(-60,-20),rh=(70,-20),mood='shock',t=u,rim=RW,shadow=0)
    flood(c,1700,u+13); wet(c,u+6); c.restore(); pill(c,'He gave it to a child.',ez((u-2.2)*4),210,84)
def e4(c,u,d):
    ri=ez(u/d); c.save(); cam(c,u,d,1.0,1.26,400,1250); floodsky(c,u+18); house2(c,850,1330,250,230,'33365C','262650',0); lx=Lp(860,1010,u/d); glow(c,lx,1240,Lp(150,40,ri),'FFC766',.7*(1-ri)); ell(c,lx,1240,7*(1-ri)+1,7*(1-ri)+1); fill(c,'FFF0B0'); flood(c,1340,u+20); roof(c,u,1700,x=180); climb=ez((u-1.5)/.8); wl=Lp(1640,1395,ri)
    dim=1-ez((u-2.7)/.3) if (u*9)%2>.8 or u>3 else 1
    man(c,'otto',Lp(500,275,climb),Lp(RY-2,RY-362,climb)-70*math.sin(math.pi*climb),S1,1,Lp(146,64,climb),.10+.1*climb,lf=(Lp(-26,30,climb),Lp(0,34,climb)),rf=(Lp(26,84,climb),Lp(0,30,climb)),lh=(Lp(-30,26,climb),Lp(100,64,climb)),rh=(Lp(80,72,climb),Lp(20,40,climb)),mood='worry' if u<1.4 else 'strain' if u<2.4 else 'sad' if u<3.9 else 'sleep',look=(.8,.1),t=u,rim=RN,wind=.7,hold=ln_(dim>.5,u),tilt=.16*ez((u-3.8)/.6),shadow=0)
    flood(c,wl,u+22); wet(c,u+9,150); tint(c,'060A24',.22*ez((u-2.8)/.4)); c.restore()
    pill(c,'The water kept rising.',ez((u-.4)*4)*(1-ez((u-4.3)*4)),210,82)
def e5(c,u,d):
    # safe on the hill: everybody goes in, the child takes an oar
    c.save(); cam(c,u,d,1.10,1.16,540,1440); floodsky(c,u+26,k=.12); flood(c,1330,u+26); house2(c,170,1520,330,470,'7A5A68','4A3658',1,0,2); glow(c,170,1330,520,'FFC766',.4); door(c,300,1566,1,120,250,'A86A3E'); glow(c,300,1450,200,'FFE09A',.7)
    c.move_to(-400,1560); c.curve_to(200,1530,640,1550,760,1640); c.line_to(820,2400); c.line_to(-400,2400); c.close_path(); out(c,'3E5C58',9)
    w=u*170; man(c,'maro',Lp(420,300,cl(u/1.5)),1580,1.12*(1-.1*cl(u/1.5)),-1,146,.10,lh=(-20,96),rh=(50,80),mood='smile',t=u,rim=RW,**stride(u,8,36)) if u<1.5 else None
    b,r=bob(u+30); gx=ez((u-3.2)/1.4); rboat(c,815+110*gx,1700+b,.76,r,u,lambda c:(man(c,'dane',150,34,1.24,-1,146-40*ez((u-3)/.4),.05,lh=(-20,100),rh=(60,70) if u<2.3 else (86,40),mood='smile' if u<1.5 else 'shock' if u<2.6 else 'brave',look=(.6,.2),t=u,rim=RW,shadow=0,body=_v),u>3.0 and man(c,'nia',-130,26,1.45,1,104,.16+.12*math.sin(u*7),lh=(66,40),rh=(84+18*math.sin(u*7),44),mood='brave',t=u,rim=RW,shadow=0)),front=lambda c:oar(c,-60 if u>3 else 190,-88,2.3+.3*math.sin(u*7)*(u>3),240))
    if u<=3.0:
        rn=ez((u-1.7)/.8); jp=cl((u-2.55)/.45); nx=Lp(430,580,rn)+130*jp; up=ez((u-.7)/.3); man(c,'nia',nx,1612-170*math.sin(math.pi*jp),S1*1.12,1,146,.06,lh=(-40,70) if u<2 else (60,10),rh=(66,60) if u<1.0 else (112,-30),ha=(1.5,-.3),mood='worry' if u<1.0 else 'shock' if u<1.5 else 'brave',look=(.8,-.2),t=u,rim=RW,wind=.2,body=blanket('F0B45A',.9),**(stride(u,11,40) if 1.7<u<2.5 else {}))
        k=back(u-.35,.35); 
        if k>.05 and u<1.75: c.save(); c.translate(640,985); c.scale(k,k); ell(c,0,0,140,140); out(c,'FFFFFF',9); ell(c,0,0,128,128); c.clip(); c.scale(.34,.34); c.translate(-230,-1180); floodsky(c,u); roof(c,u,1500,x=-40); man(c,'otto',330,RY-2,S1,1,146,.08,lh=(-30,100),rh=(60,60),mood='sad',t=u,rim=RN); flood(c,1470,u); c.restore(); [(ell(c,x,y,r_,r_),out(c,'FFFFFF',5)) for x,y,r_ in((590,1130,17),(566,1170,11))]
    wet(c,u+12,70); c.restore(); pill(c,'"One more. Please."',ez((u-1.9)*4),210,86)
def dawnroof(c,u,k,slump,wake,S=S1):
    man(c,'otto',275,RY-364,S,1,64,.16-.16*wake,lf=(30,34),rf=(84,30),lh=(Lp(26,-60,wake),Lp(64,-40,wake)),rh=(Lp(72,104,wake),Lp(40,-70+12*math.sin(u*9),wake)),mood='sleep' if wake<=0 else 'shock' if wake<.9 else 'cry' if u<4.2 else 'joy',look=(.9,.1),tilt=.2*(1-wake),t=u,rim='FFE2C0',shadow=0,hold=ln_(0,u) if wake<.05 else None)
def e6(c,u,d):
    c.save(); k=ez(u/2.0)*.75+.25; cam(c,u,d,1.32,1.04,430,1240); floodsky(c,u+40,k=k); house2(c,960,1330,240,200,'8A7AA4','6A5A90',0); flood(c,1340,u+40,k); roof(c,u,1700,x=180); wk=ez((u-2.2)/.5)
    x=Lp(1560,790,eout(u-.9,3.0)); b,r=bob(u); flood(c,1392,u+41,k); dawnroof(c,u,k,0,wk)
    rboat(c,x,1580+b,.80,r,u,lambda c:(man(c,'dane',180,34,1.24,-1,106,.12+.14*math.sin(u*5),lh=(70,46),rh=(90,40),mood='smile',t=u,rim='FFE2C0',shadow=0,body=_v),man(c,'nia',-190,20,1.55,-1,140,.05,lh=(-66,-20),rh=(104,-76+16*math.sin(u*10)),mood='joy',t=u,rim='FFE2C0',shadow=0)),front=lambda c:oar(c,130,-88,2.2+.34*math.sin(u*5),250)); flood(c,1640,u+44,k); fog(c,u,.16,'FFE9DC',7); c.restore(); pill(c,'At sunrise...',ez((u-.3)*4)*(1-ez((u-2.1)*4)),210,92)
def e7(c,u,d):
    c.save(); cam(c,u,2.6,1.28,1.08,540,1330); floodsky(c,u+50,k=1); house2(c,120,1330,240,220,'A08AAE','8068A0',0); house2(c,1010,1340,200,170,'9686B4','7664A4',0,0,1); flood(c,1360,u+50,1); hg=ez((u-.5)/.5); b,r=bob(u)
    rboat(c,540,1560+b,1.06,r,u,lambda c:(man(c,'dane',290,34,1.2,-1,106,.10+.12*math.sin(u*3),lh=(70,46),rh=(88,40),mood='tender',t=u,rim='FFE2C0',shadow=0,body=_v),man(c,'otto',Lp(-140,-105,hg),34,1.32,1,104,.10*hg,lh=(Lp(-20,96,hg),70),rh=(Lp(80,112,hg),Lp(20,56,hg)),mood='cry' if u<1.7 else 'joy',look=(.6,.4),t=u,rim='FFE2C0',shadow=0,tilt=.10*hg,body=blanket('F0B45A',.95)),man(c,'nia',Lp(90,28,hg),20,1.5,-1,112,.16*hg,lh=(60,10),rh=(90,-6),mood='joy',t=u,rim='FFE2C0',shadow=0)),front=lambda c:oar(c,250,-88,1.9+.28*math.sin(u*3),240)); flood(c,1650,u+54,1)
    [(c.save(),c.translate(-100+((u*70+i*300)%1300),760+60*math.sin(i*2)+20*math.sin(u*2+i)),c.move_to(-34,-12*math.sin(u*8+i)),c.curve_to(-16,-20,-6,-8,0,0),c.curve_to(6,-8,16,-20,34,-12*math.sin(u*8+i)),stroke(c,'FFFFFF',7),c.restore()) for i in range(4)]
    if u>1.4: [heart(c,520+70*math.sin(u*2+i*2.1),1060-200*((u*.45+i/3)%1),1.4,1-((u*.45+i/3)%1)) for i in range(3)]
    c.restore(); u>2.3 and moral(c,u-2.3,'What you give','finds its way back.')
SH=[(4.7,e1),(4.9,e2),(5.3,e3),(5.2,e4),(4.8,e5),(5.0,e6),(7.1,e7)]
def audio(T,s):
    m=Fx(T); A=[CH_('D2 A2 D3 F3'),CH_('Bb1 F2 Bb2 D3'),CH_('G1 D2 G2 Bb2'),CH_('A1 E2 A2 C#3')]; B=[CH_('D3 A3 D4 F#4'),CH_('A2 E3 C#4 E4'),CH_('B2 F#3 B3 D4'),CH_('G2 D3 B3 D4')]
    m.noise(0,s[5]+.6,1500,7000,.035); m.noise(0,T-.4,90,480,.06,.35); [(m.thud(q),m.noise(q,1.6,40,320,.13)) for q in(.4,s[1]+3.5,s[3]+1.0)]
    ce=lambda m,t,f,v:strings(m,t,f,.75,v); play(m,ce,.05,s[4],A,.62,(0,1,2,3),.13,4); mu=lambda t,q,b,v=.05:[strings(m,t+i*b,N_(n),b*1.3,v) for i,n in enumerate(q.split()) if n!='-']
    pn=lambda m,t,f,v:m.piano(t,f,v,2.4); [m.heart(.2+i*.9) for i in range(5)]; m.chime(1.6); mu(s[0]+1.7,'D4 F4 A4 G4 F4',.6); m.pop(s[1]+.35,520,.16); m.pop(s[1]+.75,520,.12); mu(s[1]+.2,'A4 - G4 F4 E4 - D4 -',.6)
    play(m,pn,s[2],s[3],[CH_('Bb3 D4 F4'),CH_('C4 E4 G4'),CH_('A3 D4 F4'),CH_('G3 Bb3 D4')],.33,(0,1,2,1),.11,4); m.rise(s[2]+.8,.9,200,520,.05); m.thud(s[2]+1.9); mu(s[2]+2.0,'F4 G4 A4 - D5 -',.55,.06); [m.noise(s[2]+3.3+i*.8,.5,200,1400,.08) for i in range(3)]
    mu(s[3]+.2,'D4 - C4 - Bb3 - A3 -',.6); m.rise(s[3]+2.6,.6,500,120,.07); [m.heart(s[3]+3.0+i*1.0) for i in range(2)]; [m.noise(s[3]+i*.9,.9,150,1200,.07) for i in range(5)]
    play(m,ce,s[4],s[5],[CH_('G2 D3 G3 B3'),CH_('A2 E3 A3 C#4')],.3,(0,1,2,3),.10,8); m.pop(s[4]+.4,500,.14); [m.step(s[4]+1.7+i*.13) for i in range(8)]; m.pop(s[4]+1.95,640,.15); [m.noise(s[4]+3.1+i*.45,.3,200,1600,.11) for i in range(4)]; mu(s[4]+1.9,'D4 E4 F#4 A4 D5',.5,.06)
    m.pad(s[5],T,[73.4,146.8,220],.035); play(m,pn,s[5]+.1,T-1.3,B,.29,(0,1,2,3,2,1),.125,6); mu(s[5]+2.2,'F#4 A4 D5 - C#5 A4 B4 D5 F#5 - E5 D5 E5 - F#5 A5 - D5 - -',.52,.055); m.chime(s[5]+2.2); [m.noise(s[5]+1+i*.6,.4,200,1500,.07) for i in range(6)]; [m.bird(s[5]+q) for q in(.5,2.8,5.5,7.2,9)]
    m.laugh(s[6]+1.7,6,430,.10); m.laugh(s[6]+2.0,5,200,.10); m.chime(s[6]+2.4); return m.out()
if __name__=='__main__': main(SH,audio,'cine-seat.mp4')
