from stick import *; from stick import _env
S=.92; NC=[('33507E','1D3158'),('2B4672','182A4E'),('22395F','101D3A')]
def fl_(u,*ts): return max([0]+[math.exp(-7*(u-q))*(1 if (u-q)<.05 or (u-q)>.12 else .3) for q in ts if u>=q])
def d1(c,u,d):
    f=fl_(u,.5,3.0); c.save(); zm(c,L(1.05,1.3,ez(u/d)),700,820); nightsky(c,u,1,f); bolt(c,230,250,f if u<2 else 0,1); bolt(c,420,200,f if u>2 else 0,.8)
    a=2.75+.5*math.sin(u*1.1-.6); swell(c,1180,u,20,100,1.7,0,*NC[0]); searock(c,790,1330,1.6,3); lighthouse(c,790,1270,.98,u,1); swell(c,1290,u,30,130,2,2,*NC[0]); beam(c,790,1270-686,a,1500,.1,.6)
    x=250+16*u; y=1430; q=wv(x,u,38,120,2.1,1); boat(c,x,y+q+8,.42,.2*math.cos(x/120+u*2.1+1),lambda c:(fig(c,'finn',60,60,.8,1,mood='shock',t=u),fig(c,'wren',-90,40,.9,1,mood='shock',t=u)),u)
    swell(c,1470,u,38,120,2.1,1,*NC[1]); swell(c,1640,u,50,170,2.4,3,*NC[2]); splash(c,640,1330,(u-.9)%1.9,1.2,.9,20,'E4F0FF'); rain(c,u,110); c.restore(); pill(c,'One stormy night',ez((u-.3)*4)*(1-ez((u-3.7)*4)),180,84)
def d2(c,u,d):
    f=fl_(u,3.1); c.save(); zm(c,L(1.12,1.2,ez((u-2.5)/2)),520,1640); lamproom(c,u+3,1,f); x,w=go(478,430,u-2.9,.5,S); mv=2.9<u<3.4; r=ez((u-3.95)/.4)
    # lever rests at left (-.75): grip about 508,1330
    fig(c,'marla',x,GY+20,S,-1 if u<2.6 else 1,rh=(L(50,96,r),L(120,40,r)) if u>2.6 else (70,-10*ez((u-.4)/.4)*(u<2.2)+60),lh=(-46,110),lean=.03+.05*r,tilt=.16*ez((u-.6)/.6),mood='sad' if u<5 else 'calm',t=u,look=.2,**(w if mv else {}))
    c.restore(); bubble(c,'20 years...',470,760,(u-.5) if u<1.95 else 0,20,74); bubble(c,'Does anybody need me?',540,760,(u-2.0) if u<4.1 else 0,-40,66); bubble(c,'Goodnight, old lamp.',540,760,u-4.2,-60,68)
def crew(u,lk=1,pt=0,m1='shock',m2='shock'): 
    return lambda c:(fig(c,'wren',-70,60,1.0,1,lh=(-50,L(60,-60,pt)),rh=(L(60,140,pt),L(70,-40,pt)),mood=m2,t=u,look=.5*lk),fig(c,'finn',95,100,.9,1,lh=(-40,90),rh=(L(80,150,pt),L(60,-50,pt)),mood=m1,t=u,look=.5*lk,lean=.08))
def seaboat(c,u,x,s,ppl,dy=0,on=1,A=44):
    y=1480+dy; q=wv(x,u,A,190,2.0,1); boat(c,x,y+q,s,.14*math.cos(x/190+u*2.0+1),ppl,u)
def d3(c,u,d):
    off=u>2.75; f=fl_(u,.2); c.save(); zm(c,1.08,540,1500); nightsky(c,u+8,1,f); an=L(-2.9,-3.35,.5+.5*math.sin(u*1.8)); 
    swell(c,1230,u,26,130,1.8,0,*NC[0]); searock(c,965,1290,.8,3); lighthouse(c,965,1262,.42,u,0 if off else 1); not off and beam(c,965,1262-288,math.pi-.32+.1*math.sin(u*2),1500,.13,.75)
    swell(c,1330,u,34,150,1.9,2,*NC[0]); x=400; seaboat(c,u,x,.92,crew(u,1,ez((u-.9)/.3)*(1-ez((u-3)/.3)),'shock' if u<.9 or u>3.0 else 'laugh','shock' if u<.9 or u>3 else 'laugh')); swell(c,1550,u,44,190,2.0,1,*NC[1]); swell(c,1720,u,54,200,2.4,3,*NC[2]); rain(c,u,120)
    tint(c,'05081C',.62*ez((u-2.75)/.15)); c.restore(); bubble(c,'A light! We are saved!',520,760,(u-.95) if u<2.7 else 0,-40,68); bubble(c,'It... went out?!',480,760,u-3.2,-20,74)
def tiny(c,u): nightsky(c,u,1,0); swell(c,1330,u,30,120,2,2,*NC[0]); boat(c,540,1440+wv(540,u,40,130,2.2,1),.8,.18*math.cos(u*2.2),crew(u),u); swell(c,1500,u,40,130,2.2,1,*NC[1])
def d4(c,u,d):
    f=fl_(u,1.0); on=ez((u-4.75)/.12); lv=1-ez((u-4.55)/.2); c.save(); zm(c,L(1.14,1.24,ez((u-1)/2)),500,1640); shake(c,u-1.05,6); lamproom(c,u+12,on,f,lev=lv if u>4.55 else 1)
    # walks away with a lantern, thunder, thinks, runs back to the lever (grip right side 712,1330 -> pushes it left)
    x,w=go(560,250,u,1.0,S) if u<1.05 else go(250,540,u-3.75,.7,S); mv=u<1.0 or 3.75<u<4.4; r=ez((u-4.35)/.2); ln=u<3.7
    push=ez((u-4.55)/.2)
    fig(c,'marla',x,GY+20,S,-1 if u<1.35 else 1,rh=(L(70,L(172,-30,push),r),L(50,L(40,30,push),r)),lh=(-50,100),lean=.1*r+(.16 if 3.75<u<4.4 else 0),tilt=-.05,mood='sad' if u<1.0 else 'shock' if u<4.9 else 'kind',t=u,look=.5,hold=(lambda c:lantern(c,u,.9)) if ln else None,**(w if mv else {}))
    c.restore(); ln and glow(c,300,1420,460,'FFC766',.35); think(c,650,640,235,(u-1.5) if u<3.8 else 0,lambda c:tiny(c,u),330,1000); pill(c,'What if... just one boat?',ez((u-1.9)*4)*(1-ez((u-3.7)*4)),180,72)
def d5(c,u,d):
    on=ez((u-.75)/.12); st=ez((u-2.0)/1.5); c.save(); zm(c,1.06,560,1500); shake(c,u-1.7,6); nightsky(c,u+20,1,0); swell(c,1230,u,26,130,1.8,0,*NC[0]); searock(c,190,1290,.8,3); lighthouse(c,190,1262,.42,u,on); on and beam(c,190,974,.34+.06*math.sin(u*2),1700,.16,.85)
    swell(c,1330,u,34,150,1.9,2,*NC[0]); x=L(L(230,375,cl(u/1.9)),1000,ein(u-1.9,3.6)*1.0+.35*st); s=L(.92,.74,st); seaboat(c,u,x-0,s,crew(u,1,ez((u-1.5)/.2)*(1-ez((u-3)/.3)),'shock' if u<3.1 else 'laugh','shock' if u<3.1 else 'laugh'),L(0,-130,st))
    st>.02 and swell(c,1450,u,30,170,1.9,2,*NC[0])
    if st<=.02: swell(c,1550,u,44,190,2.0,1,*NC[1])
    searock(c,880,1590+0,1.45,2,'5A6078'); searock(c,1130,1600,1.2,5,'525870'); splash(c,840,1400,(u-.4)%1.6,1.3,.9,24,'E4F0FF'); swell(c,1640,u,40,190,2.0,1,*NC[1]); swell(c,1770,u,54,200,2.4,3,*NC[2]); rain(c,u,120); tint(c,'05081C',.66*(1-on)); c.restore()
    bubble(c,'ROCKS! TURN!',500,740,(u-1.35) if u<2.9 else 0,10,86); bubble(c,'The light saved us!',540,740,u-3.2,60,76)
def d6(c,u,d):
    c.save(); zm(c,L(1.1,1.2,ez((u-1.5)/2.5)),540,1620); pier(c,u); boat(c,70,1590+6*math.sin(u*1.6),.8,.03*math.sin(u*1.4),None,u,0); swell(c,1640,u,8,110,.9,4,'4F93BE','2A6590',.5); pier2(c,u,ez((u-.1)/.4)); x,w=go(905,790,u-.3,.7,S); X,v=go(215,400,u-.2,1.1,S); X2=X+170; sh=u>1.7
    hug=ez((u-3.9)/.4); q=ez((u-2.0)/.35)
    fig(c,'finn',X-20,GY,S,1,lh=(-50,100),rh=(L(60,120,q),L(110,10,q)),mood='smile' if u<4 else 'kind',t=u,look=.3,**(v if u<1.35 else {}))
    fig(c,'marla',x,GY,S,-1,lh=(L(-50,90,hug),L(100,80,hug)),rh=(L(L(60,70,sh),110,hug),L(L(-90 if u<1.6 else 100,60,sh),90,hug)),tilt=-.12*(u<1.6)+.08*hug,mood='calm' if u<1.6 else 'smile' if u<2.4 else 'shock' if u<3.8 else 'kind',t=u,look=.3,**(w if .3<u<1.05 else {}))
    fig(c,'wren',L(X2,665,hug),GY+14,S,1,lh=(L(-40,80,hug),L(90,0,hug)),rh=(L(60,100,hug),L(90,-10,hug)),lean=.1*hug,mood='laugh' if u<3.6 else 'kind',t=u,look=.4,**(v if u<1.35 else {}))
    if u>4.2: [heart(c,700+40*math.sin(u*3+i*2),1010-160*((u*.6+i/3)%1),1.1,1-((u*.6+i/3)%1)) for i in range(3)]
    c.restore(); pill(c,'At sunrise',ez((u-.1)*4)*(1-ez((u-1.6)*4)),180,84); bubble(c,'Your light brought us home.',540,760,u-2.1,-190,62)
def d7(c,u,d):
    c.save(); zm(c,L(1.16,1.24,ez(u/d)),420,1560); lamproom(c,u+30,1,0,5,'0' if u<1.3 else '1',storm=0); w=.5<u<2.0; fig(c,'marla',215 if 0 else 460,GY+20,S,-1,rh=(L(60,150+12*math.sin(u*16)*(u<1.35),ez((u-.4)/.3)*(1-ez((u-2)/.3))),L(110,-56,ez((u-.4)/.3)*(1-ez((u-2)/.3)))),lh=(-46,110),mood='kind' if u<1.7 else 'laugh',t=u,look=.3); u>1.3 and glow(c,245,1190,190*back(u-1.3,.4),'FFD98A',.4)
    c.restore(); pill(c,'The next night',ez((u-.1)*4)*(1-ez((u-3.2)*4)),180,84)
def d8(c,u,d):
    c.save(); zm(c,L(1.16,1.04,ez(u/3.5)),760,1100); nightsky(c,u+40,0,0); swell(c,1180,u,7,120,.8,0,'3A62A0','23467C',.4); searock(c,800,1340,1.2,3); wa=lambda c:fig(c,'marla',-46,-600,.2,-1,lh=(-60,60),rh=(70,-90+30*math.sin(u*9)),mood='laugh',t=u)
    lighthouse(c,800,1300,.66,u,1,wa); beam(c,800,838,2.62+.25*math.sin(u*.8),1700,.11,.6); swell(c,1300,u,9,130,.9,2,'3A62A0','23467C',.45)
    for i,(x,y,s) in enumerate(((120,1330,.2),(420,1360,.24),(230,1430,.32),(560,1470,.36),(960,1500,.4),(150,1560,.46))):
        x+=u*9; boat(c,x,y+5*math.sin(u*1.6+i),s,.04*math.sin(u*1.4+i),lambda c,i=i:fig(c,('finn','wren')[i%2] if i in(5,2) else 'worker',30,80,.85,1,lh=(-60,60),rh=(80,-80+30*math.sin(u*8+i)),mood='laugh',t=u+i),u,1,('E2574C','3FA0A8','F5C83A','8A5BB5','5E9A5A','D9763A')[i]); glow(c,x,y+30,120*s*2,'FFD27A',.3); swell(c,y+26*s*2+18,u,6,120,.9,i*1.3,mix('3A62A0','23467C',i/6),'16305C',.3)
    c.restore(); moral(c,u-1.3,'Keep your light on.','Someone needs it.') if u>1.3 else None
SH=[(4.5,d1),(5.8,d2),(5.0,d3),(5.6,d4),(5.0,d5),(5.8,d6),(3.5,d7),(6.2,d8)]
def cello(m,t,f,v): x=_env(1.5); m.add(t,v*np.minimum(1,x/.12)*np.minimum(1,(1.5-x)/.5)*sum(np.sin(2*np.pi*f*n*x+.05*n*np.sin(2*np.pi*5*x))/n**1.5 for n in range(1,7)))
def audio(T,s):

    m=Fx(T); D=[CH_('D2 A2 D3 F3'),CH_('Bb1 F2 D3 F3'),CH_('G1 D2 Bb2 D3'),CH_('A1 E2 C#3 E3')]; B=[CH_('D4 F#4 A4 D5'),CH_('B3 D4 F#4 B4'),CH_('G3 B3 D4 G4'),CH_('A3 C#4 E4 A4')]
    m.noise(0,s[5]+.3,60,420,.085,.35); m.noise(0,s[1]+.3,1500,7000,.03); m.noise(s[1],s[2]-s[1],1200,3500,.012); m.noise(s[2]-.2,s[3]-s[2]+.4,1500,7000,.03); m.noise(s[3],s[4]-s[3],1200,3500,.012); m.noise(s[4]-.2,s[5]-s[4]+.3,1500,7000,.03)
    for q in(.5,3.0,s[1]+3.1,s[2]+.2,s[3]+1.0): m.thud(q+.12); m.noise(q+.1,1.8,40,300,.16)
    play(m,cello,.1,s[1],D,.75,(0,1),.12,2); play(m,keys,s[1]+.2,s[2],[CH_('D4 F4 A4'),CH_('Bb3 D4 F4'),CH_('G3 Bb3 D4'),CH_('A3 C#4 E4')],.5,(0,1,2,1),.10,4); play(m,cello,s[2],s[2]+2.6,[CH_('Bb2 F3'),CH_('C3 G3')],.6,(0,1),.12,2); m.rise(s[2]+2.7,.7,420,90,.16); m.heart(s[2]+3.3); m.heart(s[2]+4.1); m.pad(s[2]+2.8,s[4]+1,[73.4,103.8,146.8],.045)
    m.heart(s[3]+1.5); m.heart(s[3]+2.3); m.heart(s[3]+3.1); [m.step(s[3]+.05+i*.24) for i in range(4)]; [m.step(s[3]+3.8+i*.12) for i in range(6)]; m.pop(s[3]+4.6,160,.3); m.thud(s[3]+4.7); m.chime(s[3]+4.75)
    play(m,cello,s[4],s[4]+3.1,[CH_('D2 D3')],.22,(0,0,1),.10,6); m.thud(s[4]+.75); m.chime(s[4]+.78); m.rise(s[4]+1.6,.7,200,500,.1); m.noise(s[4]+1.9,1.4,200,1800,.12); [m.pluck(s[4]+3.2+i*.16,f,.2) for i,f in enumerate(CH_('D4 F#4 A4 D5 F#5'))]
    m.pad(s[4]+3.4,s[7]+.5,[146.8,220,293.7],.03); play(m,keys,s[5],s[6],B,.42,(0,1,2,3,2,1),.11,6); [m.bird(s[5]+q) for q in(.3,1.5,3.3,4.6)]; m.noise(s[5],T-s[5]-.4,150,700,.022,.3); [m.step(s[5]+.3+i*.22) for i in range(5)]; m.pop(s[5]+2.1,420,.14); m.chime(s[5]+4.0)
    play(m,keys,s[6],T-1.4,B,.36,(0,1,2,3,2,1),.12,6); play(m,bell,s[6]+.1,T-1.6,[CH_('A5 F#5 D5'),CH_('F#5 D5 B5'),CH_('B5 G5 D5'),CH_('C#6 A5 E5')],.72,(0,1,2),.06,3); [m.noise(s[6]+.5+i*.2,.09,2500,7000,.05) for i in range(4)]; m.chime(s[6]+1.3); m.pad(s[7],T,[73.4,146.8,220,370],.035)
    for i,q in enumerate((1.0,2.0,3.1)): x=_env(.8); m.add(s[7]+q,.05*np.minimum(1,x/.05)*np.minimum(1,(.8-x)/.2)*sum(np.sin(2*np.pi*f*x) for f in((185,233),(220,277),(165,208))[i]))
    m.chime(s[7]+1.4); return m.out()
if __name__=='__main__': main(SH,audio,'stick-lighthouse.mp4')
