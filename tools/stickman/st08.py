from stick import *
S=.92; RX=600; BX=150; KY=GY+30
def kinghide(c,u,up=1,mood='smile',sh=0): fig(c,'king',BX,GY+425-250*(up-1),S,1,lh=(-60,90),rh=(60,90),mood=mood,t=u,look=.5); hedge(c,BX,GY+236,1.02,u,sh)
def hole(c,gl=0,u=0,s=.8): ell(c,RX,GY+44,120,26); fill(c,'8A6238'); ell(c,RX,GY+50,96,18); fill(c,'6A4526'); pouch(c,RX,GY+50,s,gl,u)
def d1(c,u,d):
    c.save(); zm(c,L(1.12,1.18,ez(u/d)),560,1720); palace(c,u); st=ez((u-.2)/2.0); st=.5*st+.5*cl((u-.2)/2.0) if u<2.2 else 1; rx=L(300,RX,st); shake(c,u-2.2,6)
    if u<2.25: hole(c,1,u)
    kx=rx-215; q=u-2.7; b=2.55
    p=gait(kx,S,.8) if .2<u<2.2 else {}
    if u<b: fig(c,'king',kx,KY,S,1,188,lh=(118,20),rh=(128,56),lean=.3,tilt=.05+.04*math.sin(u*20),mood='hot' if u<2.2 else 'smile',t=u,**p)
    else: fig(c,'king',kx,KY,S,1,205,lh=(-40,100),rh=(L(110,62,ez(q/.25)),L(60,-66,ez(q/.25))),lean=.04,tilt=.08*math.sin(u*5),mood='smile',t=u,look=.1)
    rock(c,rx,GY+46,1,(rx-RX)/104); puff(c,RX,GY+40,u-2.2,9); c.restore(); pill(c,"The king's secret test",ez((u-.2)*4)*(1-ez((u-2.4)*4)),180,78); bubble(c,'Shh! Watch.',480,760,u-2.95,-70,76)
def kick(u): return ez((u+.25)/.2)*(1-ez((u-.12)/.3))
def d2(c,u,d):
    c.save(); zm(c,1.14,590,1720); palace(c,u+6); X,w=go(-160,370,u,1.6,S); a=u-2.75; hop=0<a<1.05; g=u-4.0
    bh=abs(math.sin(a*10))*34*hop; shake(c,a,7); wob=.03*math.sin(a*60)*(0<a<.3)
    yy=KY
    if g>0: X,w=go(370,1300,g,1.9,S); yy=L(KY,GY+130,ez(g/.5))
    rk=lambda:rock(c,RX,GY+46,1,wob)
    def man():
        fig(c,'lord',X,yy-bh,S,1,205,lh=(-60,90) if not hop else (90,150),rh=(L(60,130,ez((u-1.75)/.25)*(a<-.3)),L(100,20,ez((u-1.75)/.25)*(a<-.3))) if not hop else (104,140),lean=-.12*kick(a)+.05*hop,tilt=-.1*hop,mood='calm' if u<1.5 else 'shock' if u<1.95 else 'angry' if a<0 or g>0 else 'shock',t=u,look=.3,**(w if u<1.6 or g>0 else dict(lf=(-34,0),rf=(L(34,150,kick(a)),-60*kick(a))) if not hop else dict(lf=(0,0),rf=(70,-80-bh*.2))))
    if yy<GY+60: man(); rk()
    else: rk(); man()
    kinghide(c,u,1,'smile' if u<2 else 'shock' if u<3.6 else 'sad'); c.restore(); bubble(c,'Who left this here?!',560,770,(u-1.85) if u<3.8 else 0,-150,66); puff(c,520,GY-60,a,6)
def parasol(c): umbrella(c,'F7A8C0',1,150,250)
def d3(c,u,d):
    c.save(); zm(c,1.14,590,1720); palace(c,u+14,.5); g=u-2.9; X,w=go(-170,330,u,1.5,S); yy=KY
    if g>0: X,w=go(330,1320,g,1.9,S); yy=L(KY,GY-34,ez(g/.4))
    up=ez((u-1.9)/.3); f=lambda:fig(c,'lady',X,yy,S,1,205,lh=(-40,100) if u<1.9 else (L(-40,-90,up),L(100,-10,up)),rh=(125,0),tilt=-.16*up,mood='smile' if u<1.4 else 'shock' if u<1.9 else 'calm',t=u,look=.3,hold=parasol,**(w if u<1.5 or g>0 else {}))
    f(); rock(c,RX,GY+46); kinghide(c,u,1,'smile' if u<1.9 else 'sad'); c.restore(); pill(c,'Hours later',ez((u-.1)*4)*(1-ez((u-1.4)*4)),180,80); bubble(c,'Not my job.',560,720,(u-2.0) if u<3.6 else 0,-130,76)
def tripped(c,u): palace(c,u,1); rock(c,470,GY+46); q=u%1.5; e=ein(q-.2,.5); fig(c,'grandpa',560+70*e,GY-10+30*e,S,1,L(200,90,e),(L(-60,-150,e),-50),(L(-20,-120,e),-20),(100,-40),(130,-20),L(.3,1.15,e),.1,'shock',u)
def d4(c,u,d):
    c.save(); zm(c,1.16,560,1720); palace(c,u+20,.8); X,w=go(-160,360,u,1.7,S); dn=ez((u-4.2)/.5); 
    carry=u<4.6
    fig(c,'dara',X,KY,S,1,L(205,150,math.sin(math.pi*cl((u-4.1)/1.0))),lh=(-46,100),rh=(L(92,110,dn),L(70,150,dn)),lean=.35*math.sin(math.pi*cl((u-4.1)/1.0)),mood='smile' if u<1.5 else 'shock' if u<2.1 else 'sad' if u<4.0 else 'kind',t=u,look=.4,hold=(lambda c:basket(c,0,72,1)) if carry else None,**(w if u<1.7 else {}))
    if not carry: basket(c,430,GY+36,S)
    rock(c,RX,GY+46); kinghide(c,u,1,'sad' if u<1.6 else 'smile' if u<4.4 else 'shock'); c.restore()
    if u<4.3: think(c,600,640,235,u-2.0,lambda c:tripped(c,u),430,1000)
    pill(c,'Someone could get hurt.',ez((u-2.3)*4)*(1-ez((u-4.2)*4)),200,64) 
def d5(c,u,d):
    c.save(); zm(c,L(1.16,1.2,ez((u-3)/2)),500,1720); A=u-1.7; B=u-2.5; R=u-4.35; roll=ein(R,1.3)*.6+.4*cl(R/1.3)**2 if R>0 else 0; shake(c,R,7); palace(c,u+26,.9)
    basket(c,250,GY-26,S*.9); rx=RX+900*roll
    if R>0: hole(c,ez((R-.45)/.4),u)
    push=u<1.7; trem=3*math.sin(u*45)*(.4<u<1.7 or 3.3<u<4.35); slide=26*ez((u-.5)/1.1)
    rk=lambda:rock(c,rx,GY+46-(10*math.sin(math.pi*cl((R+.5)/.6)) if R<.1 else 0),1,.02*math.sin(u*45)*(.4<u<1.7)+(rx-RX)/104+.1*ez((u-3.4)/.9)*(R<0)+.1*(R>=0))
    lv=u>2.6
    if push: rk(); fig(c,'dara',RX-232+trem*.4,KY,S,1,178,(-120-slide,0),(-30-slide*.6,0),(126,16),(132,50),.42,.05,'angry' if u<1.3 else 'hot',u)
    elif not lv: rk(); e=ez(A/.25); fig(c,'dara',RX-250,KY,S,1,205,lh=(-46,100),rh=(60,L(60,-70+8*math.sin(u*9),e)),lean=.05,mood='hot',t=u)
    else:
        k=ez((u-2.7)/.5); p=ez((u-3.3)/1.0); a=L(-.62,-.12,p if R<0 else 1); px,py=RX-150,GY+20; ln=280; hx_,hy_=px-ln*math.cos(a),py+ln*math.sin(a); bob=R>.3 and abs(math.sin(R*7))*36*(u<d+1)
        fx=RX-355
        if R<.15:
            c.save(); c.translate(0,L(500,0,k) if k<1 else 0); c.restore(); rk(); 
            if k>.2: rr(c,px-34,GY+18,60,38,12); out(c,'8C8784',7); bar(c,hx_,hy_,px+100*math.cos(a),py-100*math.sin(a),20,'9A6A3E')
            sh=(fx,KY-S*.95*(L(205,140,p)+143)); rh=((hx_+18-sh[0])/(S*.95),(hy_-6-sh[1])/(S*.95)); fig(c,'dara',fx,KY,S,1,L(205,140,p),lh=(rh[0]+30,rh[1]-8),rh=rh,lean=0.08,tilt=.1*p+.03*math.sin(u*40)*(p>.1),mood='smile' if u<3.3 else 'angry',t=u)
        else: rk(); rr(c,px-34,GY+18,60,38,12); out(c,'8C8784',7); bar(c,px-250,GY+76,px+120,GY+66,20,'9A6A3E'); fig(c,'dara',fx,KY-(bob or 0),S,1,205,lh=(-60,-100) if R<1.1 else (-50,90),rh=(80,-104) if R<1.1 else (70,70),mood='laugh' if R<1.1 else 'shock',t=u,look=.4)
    if 0<R: dust(c,rx-60,GY+40,u) if R<1.2 else None; puff(c,RX,GY+40,R-.05,9)
    kinghide(c,u,1,'sad' if 1.6<u<2.6 else 'smile' if u<4.4 else 'laugh'); c.restore(); bubble(c,'Too heavy...',470,770,(u-1.75) if u<2.6 else 0,-60,64); bulb(c,330,900,u-2.45) if u<3.3 else None; 
def scroll(c,k):
    if k<=.02: return
    c.save(); c.translate(540,640); c.scale(k,k); c.rotate(-.03); c.rectangle(-380,-120,760,240); out(c,'FFF3D6',9); [(rr(c,q*380-24,-142,48,284,20),out(c,'D9A05A',8)) for q in(-1,1)]; text(c,'For the one',84,0,-128,'5A3420',1,900,ltr=True); text(c,'who moves it',84,0,-22,'B5303A',1,900,ltr=True); c.restore()
def d6(c,u,d):
    c.save(); zm(c,1.1,560,1720); palace(c,u+33,1); hole(c,1 if u<2.4 else 0,u) if u<.95 else (ell(c,RX,GY+44,120,26),fill(c,'8A6238')); up=ez((u-.6)/.35); bend=math.sin(math.pi*cl((u-.3)/1.2)); 
    fig(c,'dara',420,KY,S,1,L(205,140,bend),lh=(L(-46,96,up),L(100,L(90,30,1-bend),up)),rh=(L(80,118,ez((u-.3)/.4)),L(90,L(24,150,bend),ez((u-.3)/.4))),lean=.4*bend,mood='shock' if u<2.6 else 'smile' if u<3.4 else 'laugh',t=u,look=.4,hold=(lambda c:pouch(c,20,10,.75,.8,u)) if u>.95 else None)
    x,w=go(1330,850,u-2.0,1.2,S); fig(c,'lord',x+100,GY-6,S,-1,rh=(60,60),mood='shock' if u<4.3 else 'shame',t=u,look=.3,**w); fig(c,'lady',x-60,KY+20,S,-1,lh=(-30,100),rh=(50,L(90,-40,ez((u-3.3)/.3)*(1-ez((u-4.4)/.4)))),mood='shock' if u<4.4 else 'shame',t=u+1,look=.3,**w)
    j,hp=jump(u-2.9,.9,90); kinghide(c,u,1+1.0*ez((u-2.8)/.35),'smile' if u<2.8 else 'laugh',(2.7<u<3.2)*1); c.restore(); scroll(c,back(u-1.15,.4)*(1-ez((u-2.8)/.25)) if u>1.15 else 0); bubble(c,'She did not walk away!',500,700,u-3.2,-200,62)
def d7(c,u,d):
    c.save(); zm(c,L(1.08,1.14,ez(u/3)),540,1720); palace(c,u+40,.4)
    q=(u*1.0)%2
    for who,x0,ph,yy in(('lord',800,0,GY-60),('lady',950,1.2,GY-20)): 
        xx=x0+24*math.sin(u*2+ph); fig(c,who,xx,yy,S*.8,-1,190,lh=(80,70),rh=(96,70),lean=-.06,tilt=.05*math.sin(u*9+ph),mood='hot',t=u,hold=lambda c:rock(c,16,46,.42),**gait(u*90+ph*50,S,.35))
    bw=ez((u-.5)/.5)*(1-ez((u-1.7)/.5)); clap=u>2.3
    fig(c,'king',230,GY+70,S,1,lh=(-40,L(100,130,bw)) if not clap else (70+26*math.sin(u*16),20),rh=(L(60,-10,bw),L(90,40,bw)) if not clap else (96-20*math.sin(u*16),24),lean=.45*bw,tilt=.2*bw,mood='kind' if u<2.2 else 'laugh',t=u,look=.3)
    fig(c,'dara',540,GY+90-(26*abs(math.sin(u*6)) if u>2.3 else 0),S,-1,lh=(-50,100) if u<2.2 else (-70,-90),rh=(96,60),mood='shock' if 1.0<u<1.7 else 'kind' if u<2.2 else 'laugh',t=u,look=.3,hold=lambda c:pouch(c,10,20,.75,.6,u))
    if u>2.4: fall(c,u,('E2574C','F5C83A','3F8FC9','F7A8C0','6CC25F'),34,240,14)
    c.restore(); moral(c,u-2.5,'Every obstacle','hides a gift.') if u>2.5 else None
SH=[(4.7,d1),(5.6,d2),(4.5,d3),(5.3,d4),(5.9,d5),(5.2,d6),(6.9,d7)]
def lute(m,t,f,v): m.pluck(t,f,v,.9); m.pluck(t+.012,f*2,v*.35,.6)
def horn(m,t,d,f,v=.05): x=np.arange(int(d*SR))/SR; m.add(t,v*np.minimum(1,x/.04)*np.minimum(1,(d-x)/.08)*sum(np.sin(2*np.pi*f*n*x)/n for n in range(1,7)))
def audio(T,s):
    m=Fx(T); A=[CH_('G3 D4 G4 B4'),CH_('C4 E4 G4 C5'),CH_('D4 F#4 A4 D5'),CH_('G3 D4 G4 B4')]; B=[CH_('E3 B3 E4 G4'),CH_('A3 E4 A4 C5'),CH_('D3 A3 D4 F#4')]; U=(0,2,3,1,3,2)
    def band(a,b,ch=A,st=.21,v=.17):
        play(m,lute,a,b,ch,st,U,v,6); t=a
        while t<b-.3: m.noise(t,.1,60,260,.16); m.noise(t+st*3,.07,900,3500,.03); t+=st*6
    fan=lambda t:[horn(m,t+o,l,f) for o,l,f in((0,.14,392),(.17,.14,392),(.34,.14,392),(.51,.5,587.3))]
    fan(.05); band(.9,s[1]); band(s[1],s[1]+1.6); play(m,mari,s[1]+1.8,s[2],[CH_('G3 Bb3 D4 G4')],.21,(0,None,2,None,1,3),.16,6); band(s[2],s[3],B); band(s[3],s[4],B,.25,.13); band(s[4]+.05,s[4]+1.6,B,.18); play(m,mari,s[4]+2.6,s[4]+4.3,[CH_('D3 A3 D4 F#4')],.14,(0,2,1,3),.13); band(s[4]+4.5,s[5],A,.18); m.pad(s[5],s[5]+2.8,[98,146.8,196,246.9],.035); play(m,bell,s[5]+.7,s[5]+2.7,[CH_('G5 B5 D6'),CH_('C6 E6 G6')],.2,(0,1,2),.05,6); band(s[5]+2.9,s[6]); fan(s[6]+.05); band(s[6]+.9,T-1.3,A,.18,.2); play(m,bell,s[6]+2.6,T-1.4,[CH_('G5 B5 D6'),CH_('C6 E6 G6')],.54,(0,1,2),.05,3)
    m.noise(.2,2,60,420,.2,5); m.thud(2.2); m.noise(2.95,.5,3000,9000,.05); [m.bird(t) for t in(.8,3.6,s[2]+.6,s[3]+.5,s[6]+3.6)]
    [m.step(s[1]+.05+i*.26) for i in range(6)]; m.pop(s[1]+1.85,170,.25); m.thud(s[1]+2.75); m.rise(s[1]+2.8,.5,500,900,.1); [m.pop(s[1]+2.95+i*.31,500,.12) for i in range(3)]; [m.step(s[1]+4.1+i*.24) for i in range(6)]
    [m.step(s[2]+.05+i*.25) for i in range(6)]; m.rise(s[2]+1.9,.35,600,450,.07); [m.step(s[2]+3+i*.24) for i in range(6)]
    [m.step(s[3]+.05+i*.27) for i in range(6)]; m.pop(s[3]+1.6,300,.15); m.pop(s[3]+2.05,500,.15); m.thud(s[3]+2.75); m.pop(s[3]+4.6,260,.2)
    m.noise(s[4]+.4,1.2,80,500,.12,8); m.rise(s[4]+1.7,.5,400,200,.08); m.chime(s[4]+2.45); m.noise(s[4]+3.3,1,120,700,.1,11); m.rise(s[4]+3.3,1,160,520,.07); m.thud(s[4]+4.35); m.noise(s[4]+4.4,1.3,50,300,.25,6); m.laugh(s[4]+4.7,5,400,.15); m.chime(s[4]+4.9)
    m.chime(s[5]+.9); m.noise(s[5]+1.15,.3,2000,8000,.06); m.noise(s[5]+2.75,.5,1500,7000,.1); m.laugh(s[5]+3.1,8,230,.2); m.rise(s[5]+4.3,.5,300,190,.06)
    [m.noise(s[6]+2.4+i*.2,.07,900,5000,.12) for i in range(20)]; m.laugh(s[6]+2.5,7,390,.12); return m.out()
if __name__=='__main__': main(SH,audio,'stick-king.mp4')
