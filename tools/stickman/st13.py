from stick import *
S=.95
lan=lambda u,s=1.15,on=1:(lambda c:lantern(c,u,s,on))
RH=(104,24)
def ami(c,x,y,u,face=1,mood='smile',rh=RH,on=1,**k): fig(c,'amira',x,y,S,face,rh=rh,mood=mood,t=u,hold=lan(u,1.15,on),**k); return hand(x,y,S,face,rh)
def d1(c,u,d):
    c.save(); zm(c,L(1.12,1.2,ez(u/d)),560,1720); trail(c,u,.15,u*20); x,w=go(180,360,u,2.4,S)
    X,v=go(-260,760,u-.5,1.5,S); st=u>2.05; la=u>2.3
    ami(c,x,GY,u,1,'smile' if u<2.6 else 'kind',look=.3,lh=(-44,100),**w)
    dust(c,X-40,GY+30,u) if .6<u<1.9 else None
    fig(c,'max',X,GY+36,S,-1 if st else 1,lh=(-60,L(60,96,ez((u-2)/.3))) if not la else (-30,70+8*math.sin(u*18)),rh=(L(70,150,ez((u-2.1)/.25)),L(50,30+6*math.sin(u*9),ez((u-2.1)/.25))),lean=.2 if not st else -.13*la,tilt=-.14*la*(1+.4*math.sin(u*10)),mood='smile' if not la else 'laugh',t=u,look=.3,**v)
    c.restore(); bubble(c,'A lantern? In daylight?!',540,740,u-2.35,150,64)
def d2(c,u,d):
    c.save(); zm(c,L(1.3,1.36,ez(u/2)),500,1700); trail(c,u+4.6,.4,92); q=ez((u-.35)/.4)*(1-ez((u-2)/.4))
    ami(c,360,GY,u+4,1,'kind',(L(104,120,q),L(24,-34,q)),look=.4,lh=(-44,100))
    r=u-2.35; X=760+(-26*math.sin(math.pi*cl(r/.35)) if r<.35 else 1500*ein(r-.35,1.7)*1.5+260*(r-.35)); run=r>.35
    if run: dust(c,X,GY+40,u); puff(c,770,GY+36,r-.35,7)
    fig(c,'max',X,GY+36,S,1 if r>0 else -1,205-24*ez(r/.3)*(r<.45),lh=(-90,40+30*math.sin(u*16)) if r>0 else (-40,80),rh=(90,40-30*math.sin(u*16)) if r>0 else (60,110-60*ez((u-1.9)/.3)),lean=.24*ez(r/.35),tilt=-.05,mood='smile' if u<1.9 else 'laugh',t=u,look=.3,**(gait(X-760,S*1.3) if run else {}))
    c.restore(); bubble(c,'The dark always comes.',540,690,(u-.45) if u<2.3 else 0,-150,62); bubble(c,'I am faster!',640,720,u-2.45,120,76)
def d3(c,u,d):
    k=L(.5,2.75,ez((u-.3)/3.4)); v=lambda q:900*min(q,2.6)+(900*(1-(1-cl((q-2.6)/1.1))**2)*.55 if q>2.6 else 0); D=v(u); sp=1-ez((u-2.7)/1)
    c.save(); zm(c,1.18,540,1720); trail(c,u+8,k,D+300); 
    for i in range(3 if sp>.4 else 0): dust(c,520,GY+34,u+i*.13)
    st=u>3.65; w=math.sin(u*13)
    fig(c,'max',540,GY+20-12*abs(w)*sp,S,1 if not(4.0<u<4.45) else -1,205,lh=(-80,50+36*w*sp),rh=(L(84,60,1-sp),50-36*w*sp+30*(1-sp)),lean=.24*sp,tilt=-.16*ez((u-3.5)/.4),mood='laugh' if u<1.4 else 'smile' if u<2.6 else 'shock',t=u,look=.3,**gait(D*.55,S*1.3,max(.0,sp) if u<3.6 else 0) if not st else {})
    dark(c,540,1360,900,.4*ez((u-2.6)/1.4)); c.restore(); bubble(c,'Where is the path?',540,760,u-3.55,0,64)
CL,FR=610,1330
def night(c,u,br=1): trail(c,u,3,400,CL,FR,br)
def d4(c,u,d):
    c.save(); zm(c,L(1.16,1.34,ez((u-1)/1.6)),560,1640); shake(c,u-3.35,8); night(c,u+20,0); fog(c,u,.34)
    x,w=go(60,505,u-.1,2.1,S); T=u-2.25; back_=u-3.0
    tee=.2*math.sin(T*13)*(0<T<.75)
    if T<.75: fig(c,'max',x,GY,S,1,rh=(130,20+16*math.sin(u*5)) if T<0 else (120,-60-60*math.sin(T*17)),lh=(104,44-16*math.sin(u*5)) if T<0 else (-120,-50+60*math.sin(T*17)),lean=.1+tee+.12*(T>0),mood='sad' if T<0 else 'shock',t=u,look=.4,**(w if T<0 else dict(lf=(-30,0),rf=(66,-34-20*math.sin(T*14)))))
    else:
        e=ein(back_,.35); fig(c,'max',505-130*eout(back_,.5),GY,S,1,L(205,34,e),(96,0),(140,-50*(1-ez((back_-.4)/.3))),(-80,L(-60,64,e)),(L(110,70,e),L(-80,40,e)),L(-.2,-.05,ez((back_-.5)/.4)),0,'shock' if u<4.2 else 'sad',u,.4); puff(c,380,GY,u-3.33,7,'8C93BE')
    for i in range(5):
        f=T-.1-.12*i
        if 0<f<1.6: c.save(); c.translate(CL-10+70*f+14*i,GY-20+i*9+1100*f*f); c.rotate(f*7+i); rr(c,-13,-10,26-2*i,20,6); out(c,'59618F',5); c.restore()
    dark(c,x if T<.75 else 420,GY-230,620,.62); c.restore(); pill(c,'Night and fog',ez((u-.2)*4)*(1-ez((u-1.9)*4)),180,76); bubble(c,'Help!',560,800,u-3.95,-100,80)
def d5(c,u,d):
    c.save(); zm(c,L(1.34,1.18,ez((u-.6)/1.8)),L(560,40,ez((u-.6)/1.8)),1640); night(c,u+25,ez((u-1.6)/1.4)); fog(c,u+5,.34); x,w=go(-420,150,u-.1,2.7,S); tn=u>1.3; rise_=ez((u-3.75)/.6); g=ez((u-3.1)/.4)
    fig(c,'max',375,GY,S,-1 if tn else 1,L(34,205,rise_),(L(96,-34,rise_),0),(L(140,34,rise_),0),(-70,L(60,100,rise_)),(L(70,150,g),L(44,L(-70,20,rise_),g)),L(.03,.06,rise_),.0,'sad' if u<1.35 else 'shock' if u<2.7 else 'shame' if u<4 else 'kind',u,.3)
    lh=(L(-44,120,g),L(100,L(110,40,rise_),g)); h=ami(c,x,GY+24,u,1,'smile' if u<2.6 else 'kind',(L(104,60,g),L(24,66,g)),lh=lh,lean=.1*g*(1-rise_),look=.4,**w)
    n=ez((u-.1)/2.6); dark(c,h[0],h[1]+60,L(520,1150,n),L(.66,.6,n)); glow(c,h[0],h[1]+60,520,'FFC766',.34); c.restore()
    bubble(c,'Take my hand.',440,730,u-3.3,-150,72)
def d6(c,u,d):
    x,w=go(330,1130,u,d+.2,S); c.save(); zm(c,1.14,540,1640); c.translate(36-(x-330)*.55,0); trail(c,u+30,3,400,CL,FR); fog(c,u+10,.26); sag=26*math.sin(math.pi*cl((x-CL)/(FR-CL))); sg2=26*math.sin(math.pi*cl((x-215-CL)/(FR-CL)))
    fig(c,'max',x-215,GY+sg2,S,1,lh=(-50,100),rh=(118,64),lean=.06,mood='shame' if u<2.7 else 'kind',t=u,look=.2,**gait(x-545,S))
    h=ami(c,x,GY+sag+4,u,1,'smile' if u<2.4 else 'kind',(104,-20),lh=(-104,64),look=.3,**gait(x-330,S)); bridgerope(c,CL,FR)
    dark(c,h[0]-40,h[1]+60,1050,.62); glow(c,h[0],h[1]+60,480,'FFC766',.32); c.restore()
    bubble(c,'Sorry I laughed.',400,730,(u-.7) if u<2.7 else 0,-60,66); bubble(c,'Now you know.',620,730,u-2.95,60,66)
def d7(c,u,d):
    c.save(); zm(c,L(1.12,1.18,ez(u/3)),540,1720); trail(c,u+3,L(.3,0,ez(u/2)),900+u*8); x,w=go(120,330,u,1.7,S); X,v=go(480,740,u,1.7,S); on=u>1.0
    f=u>2.0; ami(c,x,GY,u,1,'smile' if u<2.4 else 'laugh',look=.4,lh=(-44,100),**w)
    up=ez((u-1.9)/.35); rh=(L(104,120,up),L(24,-50+10*math.sin(u*5)*(u>2.4),up)); fig(c,'max',X,GY+24,S,1 if not f else -1,rh=rh,lh=(-44,100),mood='smile' if u<2.3 else 'laugh',t=u,look=.3,hold=lan(u+1,1.15),**v)
    butterfly(c,520,960,u,'F28BB0'); c.restore(); pill(c,'Next day',ez((u-.1)*4)*(1-ez((u-1.7)*4)),180,84); moral(c,u-2.6,'Be ready','before the dark.') if u>2.6 else None
SH=[(4.7,d1),(4.5,d2),(5.0,d3),(5.3,d4),(5.2,d5),(5.2,d6),(7.0,d7)]
def audio(T,s):
    m=Fx(T); A=[CH_('E3 B3 E4 G4'),CH_('C3 G3 E4 G4'),CH_('D3 A3 D4 F#4'),CH_('E3 B3 E4 G4')]; g=lambda m,t,f,v:m.pluck(t,f,v,1.4)
    play(m,g,.1,s[2]+1.2,A,.29,(0,2,1,3,2,1),.17,6); shaker(m,.1,s[2]+1.2,.29,.018); play(m,g,s[2]+1.2,s[2]+3.4,[CH_('E3 B3 E4 G4'),CH_('C3 G3 C4 Eb4')],.22,(0,2,1,3),.14,4)
    m.pad(s[2]+2.6,s[4]+.8,[82.4,123.5,155.6],.045); m.noise(s[2]+3,s[4]+2-s[2]-3,150,700,.05,.3); [bell(m,s[3]+.5+i*1.1,f,.05) for i,f in enumerate(CH_('E5 Eb5 B4 C5'))]
    m.pad(s[4]+.6,s[6]+.4,[82.4,123.5,164.8,207.7],.04); play(m,bell,s[4]+1,s[5],[CH_('E5 G#5 B5'),CH_('C#5 E5 A5')],.42,(0,1,2,1),.07,6); play(m,g,s[5]+.05,s[6],[CH_('E3 B3 E4 G#4'),CH_('A2 E3 C#4 E4'),CH_('B2 F#3 D#4 F#4')],.32,(0,2,1,3,2,1),.17,6); play(m,g,s[6]+.05,T-1.2,[CH_('E3 B3 E4 G#4'),CH_('A2 E3 C#4 E4'),CH_('B2 F#3 D#4 F#4')],.27,(0,2,1,3,2,1),.2,6); play(m,bell,s[6]+2.6,T-1.4,[CH_('E5 G#5 B5'),CH_('A5 C#6 E6')],.54,(0,1,2),.05,3)
    [m.step(.05+i*.3) for i in range(8)]; [m.step(.55+i*.17) for i in range(9)]; m.pop(2.1,300,.15); m.laugh(2.45,8,270,.2); [m.bird(t) for t in(.6,1.9,s[1]+1,s[6]+.5,s[6]+2,s[6]+4)]
    m.chime(s[1]+.5); m.laugh(s[1]+1.9,4,280,.16); m.rise(s[1]+2.35,.35,350,220,.08); m.noise(s[1]+2.7,.8,300,2500,.08); [m.step(s[1]+2.75+i*.15) for i in range(9)]
    [m.step(s[2]+i*.16) for i in range(18)]; [m.step(s[2]+2.9+i*.27) for i in range(3)]; m.rise(s[2]+.4,3,520,130,.05); m.pop(s[2]+3.6,240,.18)
    crickets(m,s[3]+.2,s[6],.008); [m.step(s[3]+.15+i*.34) for i in range(6)]; m.rise(s[3]+2.25,.5,300,800,.12); m.heart(s[3]+2.5); m.heart(s[3]+3.0); [m.noise(s[3]+2.4+i*.13,.09,500,2500,.12) for i in range(6)]; m.thud(s[3]+3.35); m.heart(s[3]+4.2); m.heart(s[4]+.1)
    [m.step(s[4]+.3+i*.36) for i in range(7)]; m.chime(s[4]+1.4); m.pop(s[4]+3.3,420,.15); m.chime(s[4]+4)
    [(m.step(s[5]+.1+i*.31),m.noise(s[5]+.12+i*.31,.12,250,700,.05)) for i in range(16)]; m.pop(s[5]+.7,300,.14); m.pop(s[5]+2.95,420,.14)
    [m.step(s[6]+.1+i*.3) for i in range(5)]; m.laugh(s[6]+2.4,6,280,.14); m.laugh(s[6]+2.7,6,400,.1); m.chime(s[6]+3.4); return m.out()
if __name__=='__main__': main(SH,audio,'stick-lantern.mp4')
