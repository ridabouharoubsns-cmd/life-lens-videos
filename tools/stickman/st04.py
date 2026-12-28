from stick import *
S=.9
def cough(c,x,y,u): pass
def drip(c,x,y,t,n=5,w=60,h=200):
    for i in range(n): z=(t*1.3+i*.29)%1; ell(c,x+w*math.sin(i*4.1),y+h*z*z,6,10); fill(c,'8FCBF0',1-z*.5)
RED='E2574C'
umb=lambda col=RED,op=1:(lambda c:umbrella(c,col,op))
def stop(c,t): street(c,t); lamp(c,60,GY-90); busstop(c,470,GY-70); bench(c,250,GY-8)
SIT=dict(hip=88,lf=(104,10),rf=(146,12))
# umbrella canopy centre in the frame for a holder at x,y (hand hx,hy from the shoulder)
def dry(x,face,hip,hxy,y=GY,s=S): return (x+face*(hxy[0]-55)*s,y-s*(hip+165-22-hxy[1]+265)+36,150*s)
def d1(c,u,d):
    c.save(); zm(c,L(1.16,1.24,ez(u/d)),540,1760); stop(c,u); puddle(c,620,GY+40,150,u)
    H=(125,0); fig(c,'sam',250,GY-14,S,1,**SIT,lh=(40,70),rh=H,lean=.02,mood='smile',t=u,look=.3,hold=umb(),hold2=lambda c:paper(c,0,.9))
    away=ez((u-2.5)/.5); vx=840+50*away
    x,w=go(1330,600,u+.55,2.0); wv=1.75<u<2.6; sv=5*math.sin(u*38)
    fig(c,'vince',vx,GY-34,S,1 if u>2.3 else -1,205,rh=(125,2),lh=(-40,100),tilt=-.12*away,mood='calm' if u>2.3 else 'smile',t=u,hold=umb('3A3F55'))
    drip(c,x,GY-420,u,6,70,300)
    fig(c,'grandma',x+sv*(u>1.4),GY+6,S,1 if wv else -1,200,rh=(L(54,130,ez((u-1.8)/.3)*(1-ez((u-2.7)/.3))),40),lh=(44,60),lean=.1,tilt=.08,mood='sad',t=u,**w)
    c.save(); rainy(c,u,[dry(250,1,88,H,GY-14),dry(vx,1 if u>2.3 else -1,205,(125,2),GY-34)]); c.restore(); c.restore(); bubble(c,'Not my problem.',640,600,(u-2.55),150,56)
def d2(c,u,d):
    c.save(); zm(c,L(1.24,1.36,ez(u/d)),440,1760); stop(c,u+5); puddle(c,620,GY+40,150,u)
    up=ez((u-1.0)/.6); gv=ez((u-1.7)/.5); got=u>2.35; H=(L(125,165,gv),0); x=L(250,345,up)
    aw=u>2.6; st=ez((u-2.7)/.5)
    gh=(L(50,112,ez((u-1.9)/.4)),L(60,-2,ez((u-1.9)/.4))); gh=(L(gh[0],125,ez((u-2.6)/.4)),L(gh[1],0,ez((u-2.6)/.4)))
    fig(c,'grandma',690+(5*math.sin(u*38) if u<1.8 else 0),GY+6,S,-1,200,rh=gh,lh=(30,90),lean=.08,tilt=.05,mood='sad' if u<1.6 else 'shock' if u<2.6 else 'kind',t=u,hold=umb() if got else None)
    fig(c,'sam',x,GY-14+10*up,S,1,L(88,205,up),(L(104,-34,up),0),(L(146,34,up),0),L(.02,.05,up) and (L(40,-50,st),L(70,95-20*st,st)),H if not got else (L(132,-120,st),L(0,20,st)),L(.02,.08,gv),0,'smile' if u<.4 else 'shock' if u<1 else 'kind',u,.3,None if got else umb(),lambda c:paper(c,0,.9))
    hld=dry(690,-1,200,gh,GY+6,S*.94) if got else dry(x,1,L(88,205,up),H,GY-4); rainy(c,u+5,[hld]); c.restore(); bubble(c,'Please, sit here.',400,560,u-2.75,-60,60)
def rainnight(c,u,car_=1,mini=0):
    stop(c,u+10); puddle(c,650,GY+92,170,u); H=(125,0); q=u-1.75 if car_ else -1
    fig(c,'grandma',250,GY-14,S,1,88,(104,10),(146,12),(30,70),H,0,.05,'kind' if not 0<q<1.0 else 'shock',u,.4,umb())
    sh=5*math.sin(u*38)*(q<0); hit=0<q<.9; la=q>1.1
    drip(c,640,GY-430,u,7,70,330)
    fig(c,'sam',640+sh,GY-4,S,-1 if not hit else 1,205,(-34,0),(34,0),(-52,110) if not hit else (-90,-40),(40,60) if not (hit or la) else (90,-50) if hit else (60,80+8*math.sin(u*20)),-.12*hit-.08*la,-.1*la,'smile' if q<0 else 'shock' if q<1.1 else 'laugh',u,.1,hold2=lambda c:paper(c,q>0,.9))
    rainy(c,u+10,[dry(250,1,88,H,GY-14,S*.94)])
    if car_: car(c,1500-1500*cl((u-1.1)/1.3)*1.3,1836,u); [splash(c,x,GY+80,q,1.15) for x in(600,700)]
    if q>1.1: c.translate(0,0); [heart(c,330+40*math.sin(u*3+i),GY-430-120*((u*.6+i/3)%1),.8,1-((u*.6+i/3)%1)) for i in range(3)]
def d3(c,u,d): c.save(); zm(c,1.2,480,1760); shake(c,u-1.75,8); rainnight(c,u); c.restore()
def office(c,t,wall='CFE3DC'): room(c,wall,'B98A66')
def plant(c,x,y): c.save(); c.translate(x,y); c.scale(1.5,1.5); c.translate(0,-46); pot(c); c.restore()
def chair(c,x,y,col='E8A33D'): [bar(c,x+q,y,x+q,y-70,8,'46506A') for q in(-52,52)]; bar(c,x-66,y-82,x-66,y-200,8,'46506A'); rr(c,x-78,y-216,26,110,10); out(c,col,6); rr(c,x-76,y-90,150,24,10); out(c,col,7)
def d4(c,u,d):
    c.save(); zm(c,1.17,520,1740); office(c,u); door(c,240,1440,0,sign='INTERVIEWS'); plant(c,1000,1470)
    for x in(560,860): chair(c,x,GY+4)
    sn=u-2.9; a=max(0,math.sin(math.pi*cl((sn+.35)/.35)))*(sn<0); z=(0<sn<.35)
    x,w=go(-150,270,u-.2,1.3); lau=u>1.9
    drip(c,x,GY-330,u,4,50,300); puddle(c,x,GY+14,120*ez((u-1.4)/1),u)
    fig(c,'sam',x,GY+20,S,1,205,lh=(-46,110),rh=(L(60,34,ez((u-2.5)/.3)),L(70,-44,ez((u-2.5)/.3)*(u<3.7))),lean=-.16*a+.3*z,tilt=-.2*a+.25*z,mood='smile' if u<1.9 else 'shock' if a>.1 or z else 'shame',t=u,hold2=lambda c:paper(c,1,.9),**w)
    if sn>0: puff(c,x+110,GY-400,sn,8,'DFF2FF')
    fig(c,'mia',560,GY+6,S,-1,90,(92,10),(134,12),(30,70),(96,84),0,0,'smile' if u<2 else 'laugh',u,.2,lambda c:paper(c))
    fig(c,'vince',860,GY+6,S,-1,90,(92,10),(134,12),(30,70),(L(56,140,ez((u-1.7)/.3)),L(20,-6+8*math.sin(u*9),ez((u-1.7)/.3))),-.1*lau,-.1*lau,'smile' if not lau else 'laugh',u,.2,None,lambda c:paper(c))
    c.restore(); pill(c,'Next morning',ez((u-.1)*4)*(1-ez((u-1.7)*4))); bubble(c,'You look terrible!',640,690,u-1.95,150,58)
def desk(c,x,y): rr(c,x-20,y-196,300,30,8); out(c,'8A5A38',8); c.rectangle(x,y-166,262,166); out(c,'A86A3E',8); rr(c,x+30,y-130,200,56,8); c.set_source_rgba(.2,.08,.05,.35); c.set_line_width(6); c.stroke()
def d5(c,u,d):
    c.save(); zm(c,L(1.14,1.26,ez((u-2.4)/1.4)),590,1640); office(c,u,'D9DCEB'); op=ez((u-2.5)/.45); door(c,470,1440,op)
    if op>.05:
        c.save(); c.rectangle(365,900,320,560) if u<3.1 else c.rectangle(-400,0,2000,2200); c.clip(); gx=L(530,520,ez((u-2.8)/.5)); fig(c,'grandma',gx,1450+20*ez((u-3)/.6),.84,1 if u<9 else 1,200,rh=(70,70),lh=(-40,110),mood='smile',t=u,look=.3,hold=lambda c:(c.rotate(math.pi),umbrella(c,RED,0,h=150))); c.restore()
    sad=u>1.5; turn=u>3.1; fig(c,'sam',200,GY+20,S,1,205,lh=(-46,110),rh=(40,100),lean=.05*sad,tilt=.16*sad*(not turn),mood='smile' if not sad else 'shame' if not turn else 'shock',t=u,look=.3)
    no=math.sin(u*13)*.12*(1.2<u<2.4)
    fig(c,'boss',900,GY+10,S,-1,120,(-30,0),(30,0),(60,20),(L(74,96,ez(u/.3)),L(20,-2,ez(u/.3))),.04,no,'calm' if u<.8 else 'sad' if u<2.9 else 'shock',u,.3,(lambda c:paper(c,1)) if u<3 else None)
    desk(c,730,GY+40)
    if u>=3: c.save(); c.translate(820,GY-150); c.rotate(-1.3); paper(c,1); c.restore()
    drip(c,830,GY-300,u,3,20,130) if u<3 else None
    c.restore(); bubble(c,'Sorry. No.',740,720,(u-1.25) if u<2.7 else 0,110,66); bubble(c,'Mom?!',820,720,u-3.4,60,74)
def d6(c,u,d):
    c.save(); zm(c,1.14,520,1700); office(c,u,'D9DCEB'); door(c,150,1440,0); pt=ez((u-.3)/.35)*(1-ez((u-3)/.3)); sh=ez((u-3.3)/.5)
    bk=ez((u-2.9)/.6); gx=520+95*bk; fig(c,'grandma',gx,GY-20-46*bk,S,-1,200,lh=(-40,110),rh=(L(60,150,pt),L(60,-20,pt)),mood='kind' if u>1 else 'smile',t=u,look=.3)
    c.save(); c.translate(gx+38,GY-232-46*bk); c.rotate(math.pi); umbrella(c,RED,0,h=170); c.restore()
    bx=L(930,775,ez((u-2.8)/.6)); pump=16*math.sin((u-3.8)*13)*(3.8<u<4.9)
    sx,w=go(240,455,u-2.7,.7)
    fig(c,'boss',bx,GY+34,S,-1,205,(-34,0),(34,0),(-46,110),(L(50,168,sh),L(110,6+pump,sh)),.12*sh,0,'shock' if u<2.7 else 'kind',u,.3)
    fig(c,'sam',sx+120*sh*0,GY+34,S,1,205,lh=(-46,110),rh=(L(40,170,sh),L(100,6+pump,sh)),lean=.12*sh,mood='shock' if u<1.6 else 'smile' if u<3.5 else 'laugh',t=u,look=.3,**w)
    c.restore()
    if u<3.1: c.save(); think(c,560,640,270,u-.6,lambda c:(c.translate(90,20),rainnight(c,u,0)),500,1030); c.restore()
    bubble(c,"You're hired!",700,720,u-3.6,90,72)
def d7(c,u,d):
    c.save(); zm(c,L(1.1,1.2,ez(u/3)),540,1760); street(c,u,'dusk'); lamp(c,60,GY-90); busstop(c,930,GY-70); puddle(c,700,GY+50,150,u)
    x,w=go(-170,430,u,1.7); on=ez((u-1.6)/.5); H=(L(125,150,on),L(0,-26,on))
    vx=640; fig(c,'vince',vx+5*math.sin(u*38)*(u<2),GY,S,-1,L(192,203,on),lh=(44,60),rh=(54,L(50,90,on)),lean=.1*(1-on),tilt=.08,mood='sad' if u<1.6 else 'shock' if u<2.3 else 'kind',t=u,look=.2)
    drip(c,vx,GY-420,u,6,70,300) if u<2 else None
    fig(c,'samsuit',x,GY,S,1,205,lh=(-46,110),rh=H,lean=.04,mood='kind',t=u,look=.3,hold=lambda c:umbrella(c,RED,1,190),**w)
    # his broken umbrella on the ground
    c.save(); c.translate(770,GY+66); c.rotate(1.9); c.scale(.7,.7); umbrella(c,'3A3F55',.6); c.restore()
    X,Y,W_=dry(x,1,205,H); rainy(c,u+20,[(X,Y,190*S)],90); c.restore(); c.identity_matrix(); moral(c,u-2.6,'Be kind before','you know who they are')
SH=[(4.8,d1),(4.8,d2),(4.8,d3),(4.9,d4),(5,d5),(5.6,d6),(6.8,d7)]
def audio(T,s):
    m=Fx(T); mn=[CH_('D3 F3 A3 C4'),CH_('Bb2 D3 F3 A3'),CH_('G2 Bb2 D3 F3'),CH_('A2 C#3 E3 G3')]; mj=[CH_('F3 A3 C4 E4'),CH_('D3 F3 A3 C4'),CH_('Bb2 D3 F3 A3'),CH_('C3 E3 G3 Bb3')]
    play(m,keys,.1,s[2]+1.6,mn,.36,(0,2,3,1,2,3),.13,6); play(m,keys,s[2]+2.9,s[3],mj,.3,(0,2,3,2),.13); 
    play(m,mari,s[3]+.1,s[4],mn,.26,(0,None,2,3,None,2,1,None),.2); m.pad(s[4],s[4]+3.2,[73.4,110,146.8],.04); play(m,keys,s[4]+.2,s[4]+2.8,mn,.55,(0,2,3,1),.1)
    play(m,keys,s[5]+.1,T-1.2,mj,.3,(0,2,3,5,3,2),.14,6); m.pad(s[5]+3,T-.2,[87.3,130.8,174.6],.035); [bell(m,s[6]+2.6+i*.4,f,.06) for i,f in enumerate(CH_('A5 C6 F6 E6 C6'))]
    for a,b,v in((0,s[3]+.1,.045),(s[6],T,.03)): m.noise(a,b-a,900,8000,v); m.noise(a,b-a,200,700,v*.5)
    for i in range(5): m.step(.05+i*.27)
    m.pop(2.55,260,.15); m.rise(1.75,.4,420,300,.05); m.rise(s[1]+.4,.25,400,700,.07); m.noise(s[1]+1,.4,500,3000,.05); m.chime(s[1]+2.35); m.pop(s[1]+2.8,380,.15)
    m.noise(s[2]+.9,1.5,60,300,.3); m.noise(s[2]+1.72,.8,500,7000,.22); m.thud(s[2]+1.75); m.laugh(s[2]+2.9,8,250)
    for i in range(5): m.step(s[3]+.3+i*.24)
    m.laugh(s[3]+2,7,300,.17); m.rise(s[3]+2.55,.3,300,650,.09); m.noise(s[3]+2.9,.28,1200,9000,.22); 
    m.pop(s[4]+1.25,200,.2); m.rise(s[4]+1.5,.6,300,180,.06); m.noise(s[4]+2.5,.35,200,900,.07); m.rise(s[4]+3.1,.3,400,800,.09); m.pop(s[4]+3.4,460)
    m.rise(s[5]+.6,.4,300,700,.06); m.chime(s[5]+1); m.chime(s[5]+3.6); m.laugh(s[5]+3.9,5,270,.12)
    for i in range(6): m.step(s[6]+.1+i*.27)
    m.chime(s[6]+1.9); return m.out()
if __name__=='__main__': main(SH,audio,'stick-umbrella.mp4')
