from stick import *; from stick import _env
S=.92; RY=1800
def crew(u,md='smile',mk='smile',dl=(60,100),dk=(40,60),dt=0,kt=0,df=1,kf=1): return lambda c:(fig(c,'dot',-125,70,1.0,kf,lh=(-30,80),rh=dk,mood=mk,t=u,look=.4,tilt=kt),fig(c,'dan',35,88,.86,df,lh=(80,90),rh=dl,mood=md,t=u,look=.4,tilt=dt),c.save(),ell(c,112,-196,14,40),stroke(c,INK,11),c.restore())
def cnt(c,n,u):
    if u<=0: return
    q=back(u,.35); c.save(); c.translate(540,470); c.scale(q,q); rr(c,-190,-80,380,160,50); out(c,'FFFFFF',9); cow(c,-92-178*.8,-6+262*.8,.8,1,u,'chew',head=1); text(c,'x%d'%n,120,76,-128,'C2453D',1,900,ltr=True); c.restore()
def pas(u,t0,v=900,x=540): return x+(t0-u)*v   # roadside thing that is at x when u=t0
def d1(c,u,d):
    c.save(); zm(c,L(1.16,1.08,ez(u/2)),540,1700); v=760; country(c,u,v*u); roadsign(c,pas(u,1.35,v,560),1600,'BEACH','TOWN',-1); cw=pas(u,3.5,v,760); cow(c,cw,GY+14,.9,-1,u)
    cabrio(c,520+10*math.sin(u*1.7),RY,1,u,1,crew(u,'laugh' if u>1.9 else 'smile','smile' if u<1.7 else 'shock' if u<2.6 else 'smile',(70,96) if u<1.9 else (L(70,150,ez((u-1.9)/.2)),L(96,-40+12*math.sin(u*9),ez((u-1.9)/.2))),(L(40,-110,ez((u-1.3)/.25)*(1-ez((u-2.4)/.3))),L(60,-40,ez((u-1.3)/.25)*(1-ez((u-2.4)/.3)))))); dust(c,190,RY,u); c.restore()
    cnt(c,1,u-3.35)
    pill(c,'Beach: 10 minutes away',ez((u-.1)*4)*(1-ez((u-1.5)*4)),180,78); bubble(c,'The sign, Daddy!',330,900,(u-1.35) if u<2.35 else 0,60,62); bubble(c,'I know the way!',600,830,u-2.45,0,74)
def d2(c,u,d):
    v=800; c.save(); zm(c,1.12,540,1700); country(c,u+4,v*u+4000); cw=pas(u,1.25,v,740); cow(c,cw,GY+14,.9,-1,u); a=ez((u-1.0)/.3)
    cabrio(c,520+10*math.sin(u*1.7),RY,1,u,1,crew(u,'smile' if u<3.0 else 'calm','shock' if 1.1<u<2.8 else 'smile',(70,96) if u<2.9 else (150,-30+10*math.sin(u*8)),(L(40,120,a*(1-ez((u-2.2)/.3))),L(60,-40,a*(1-ez((u-2.2)/.3)))),-.1*ez((u-3)/.3),0,1)); dust(c,190,RY,u); c.restore()
    cnt(c,2,(u-1.3) if u<2.75 else 0); bubble(c,'That cow again!',360,880,(u-1.6) if u<2.75 else 0,30,64); bubble(c,'A different cow.',600,830,u-3.0,0,74)
def d3(c,u,d):
    v=1500; seg=[(0,3),(1.35,4),(2.7,5)]; i=max(j for j in range(3) if u>=seg[j][0]); q=u-seg[i][0]; c.save(); zm(c,1.12,540,1700); country(c,u*3+9,v*u+9000); cw=pas(q,.55,v,740); cow(c,cw,GY+14,.9,-1,u,('chew','shock','laugh')[i],shades=0)
    cabrio(c,520+14*math.sin(u*3),RY,1,u*1.5,1.6,crew(u,('shock','hot','angry')[i],('laugh','calm','calm')[i],(70,96),(40,60),.06*math.sin(u*14)*(i>0),.12*(i>0))); dust(c,190,RY,u*1.6); c.restore(); cnt(c,seg[i][1],q-.45)
    # little clock
    c.save(); c.translate(180,300); ell(c,0,0,96,96); out(c,'FFFFFF',10); [(c.save(),c.rotate(a*math.pi/6),c.move_to(0,-78),c.line_to(0,-66),stroke(c,INK,6),c.restore()) for a in range(12)]; [(c.save(),c.rotate(a),c.move_to(0,8),c.line_to(0,-l),stroke(c,col,w),c.restore()) for a,l,w,col in((u*.55-.3,40,11,INK),(u*6.6,64,8,'C2453D'))]; c.restore()
CX=760
def steam(c,x,y,u): [(ell(c,x+30*math.sin(k*5+i),y-190*k,16+34*k,14+30*k),fill(c,'FFFFFF',.7*(1-k))) for i,k in enumerate(((u*.6+j/4)%1 for j in range(4)))]
def d4(c,u,d):
    c.save(); zm(c,1.1,540,1640); country(c,u+20,2000); cabrio(c,300,RY-60,.9,0,0,lambda c:fig(c,'dot',-60,70,1.1,1,lh=(-30,80),rh=(L(40,100,ez((u-1.6)/.3)),L(60,-20,ez((u-1.6)/.3))),mood='smile' if u<3.2 else 'laugh',t=u,look=.5)); steam(c,575,1560,u)
    e=ez((u-2.7)/.45); bt=u>3.3; cow(c,1075-10*e-L(140,0,e)*0,GY+20,.95,-1,u,'chew',eat=.25*e*(1-ez((u-3.3)/.2)),hold=(lambda c:(c.save(),c.scale(.5,.5),c.rotate(.5),rr(c,-50,-20,100,70,6),out(c,'F7EFD2',7),c.restore())) if bt else None) if 1 else None
    j=.05*math.sin(u*22)*(u<1.8)
    fig(c,'dan',640,GY+70,S,1 if u<3.5 else 1,lh=(70,24+5*math.sin(u*16)*(u<1.8)),rh=(L(150,120,bt),14+5*math.sin(u*16)*(u<1.8)),tilt=.08+j,mood='angry' if u<1.7 else 'hot' if u<3.45 else 'shock',t=u,look=.4,hold=lambda c:(c.translate(-30,-10),roadmap(c,1,.86,bt)))
    c.restore(); bubble(c,'The map is wrong!',620,790,(u-.35) if u<1.75 else 0,20,74); bubble(c,'Let us ask someone.',330,830,(u-1.9) if u<3.2 else 0,-40,62); bubble(c,'Munch!',830,880,u-3.55,30,74)
def d5(c,u,d):
    # one pan: farmer -> the beach is right behind the hedge
    pn=eout(u-2.3,.9)*760; c.save(); zm(c,1.12,540,1640); c.save(); c.translate(-pn,0); 
    country(c,u+30,5200,0)
    c.save(); c.rectangle(1060,-700,1600,3300); c.clip(); c.push_group(); c.translate(640,0); shore(c,u,'day'); umb(c,640,1560); c.pop_group_to_source(); g=C.LinearGradient(1060,0,1230,0); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,1); c.mask(g); c.restore()
    for i in range(3): hedge(c,1090+20*(i%2),1420+i*150,1.05-.05*i,u)
    roadsign(c,880,1600,'BEACH',None,1); x,w=go(-60,270,u-.1,.8,S); pt=ez((u-1.85)/.3)
    fig(c,'gus',560,GY+30,S,-1 if u<1.8 else 1,lh=(-60,100),rh=(L(64,165,pt),L(90,-20,pt)),mood='smile',t=u,look=.3,hold=None); bar(c,480 if 0 else 640-150,GY+30,490,GY-330,10,'C98A4E')
    fig(c,'dot',x,GY+40,1.0,1,lh=(-40,90),rh=(L(50,110,ez((u-.95)/.25)*(1-ez((u-1.9)/.3))),L(90,-20,ez((u-.95)/.25)*(1-ez((u-1.9)/.3)))),mood='smile' if u<2.3 else 'laugh',t=u,look=.4,**(w if u<.95 else {})); c.restore(); c.restore()
    bubble(c,'Where is the beach?',400,900,(u-.95) if u<1.85 else 0,-70,66); bubble(c,'Right there.',560,820,(u-1.9) if u<2.7 else 0,40,74); pill(c,'It took 10 seconds.',ez((u-3.0)*4),180,84)
def umb(c,x,y): c.move_to(x,y); c.line_to(x-30,y-330); stroke(c,INK,13); c.save(); c.translate(x-30,y-320); c.rotate(-.1); c.move_to(-190,20); c.curve_to(-170,-130,170,-130,190,20); [c.curve_to(190-95*i-30,-6,190-95*i-65,-6,190-95*(i+1),20) for i in range(4)]; c.close_path(); out(c,'E2574C',8); [(c.move_to(0,-92),c.curve_to(q*.7,-70,q,-30,q,8),stroke(c,'FFF3D6',10)) for q in(-60,60)]; c.restore()
def d6(c,u,d):
    c.save(); zm(c,L(1.25,1.36,ez((u-.3)/1.6)),420,1500); country(c,u+40,5200); cabrio(c,960,RY-60,.9,0,0,None); sm=u>2.3; x,w=go(150,250,u-.0,.5,S); sh=ez((u-1.5)/.5)
    fig(c,'dan',500,GY+40,S,-1 if u>.35 else 1,lh=(-60,110),rh=(L(60,-34,ez((u-1.75)/.35)*(1-ez((u-3.3)/.3))),L(110,-120 +8*math.sin(u*18),ez((u-1.75)/.35)*(1-ez((u-3.3)/.3)))),lean=.08*sh,tilt=.14*sh*(1-ez((u-3)/.4)),mood='angry' if u<.5 else 'shock' if u<1.6 else 'shame' if u<2.9 else 'laugh',t=u,look=.3)
    fig(c,'dot',x+20,GY+50,1.0,1,lh=(-50,90),rh=(L(110,60,ez((u-1.3)/.3)),L(-30,90,ez((u-1.3)/.3))),mood='smile' if u<2.9 else 'laugh',t=u,look=.4,**(w if u<.5 else {})); c.restore()
    bubble(c,'It is behind the hedge.',420,760,(u-.3) if u<1.75 else 0,-160,62); bubble(c,'...I should have asked.',560,740,u-2.0,20,62)
def d7(c,u,d):
    c.save(); zm(c,L(1.16,1.08,ez(u/2)),560,1640); shore(c,u+9,'day'); umb(c,960,1500); j=abs(math.sin(u*5))*46*(u<2.6 or 1)
    cow(c,800,GY+10,.88,-1,u,'chew',shades=1); fig(c,'dan',470,GY+70-j*.5,S,-1,lh=(-125,-95+14*math.sin(u*9)),rh=(125,-95+14*math.sin(u*9+1)),mood='laugh',t=u,look=.3)
    fig(c,'dot',215,GY+60-j,1.05,1,205,lh=(-125,-90),rh=(125,-90),mood='laugh',t=u+.3,look=.3); swimring(c,215,GY+60-j-195,.72); c.restore()
    if u<2.0: cnt(c,6,u-.4)
    moral(c,u-2.3,'Just ask.','It is faster than pride.') if u>2.3 else None
SH=[(4.4,d1),(4.4,d2),(4.05,d3),(4.9,d4),(4.7,d5),(4.4,d6),(6.4,d7)]
def banjo(m,t,f,v): m.pluck(t,f,v,.5)
def bass(m,t,f,v): x=_env(.3); m.add(t,v*np.minimum(1,x/.008)*np.exp(-7*x)*(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x)))
def whistle(m,t,f,v): x=_env(.26); m.add(t,v*np.minimum(1,x/.03)*np.minimum(1,(.26-x)/.08)*np.sin(2*np.pi*f*x+.6*np.sin(2*np.pi*6*x)))
def moo(m,t,v=.13,g=1): x=_env(1.1); f=g*(150-25*x+14*np.sin(np.pi*x/1.1)); ph=2*np.pi*np.cumsum(f)/SR; m.add(t,v*np.sin(np.pi*x/1.1)**.6*sum(np.sin(k*ph)*np.exp(-((k*f-420)/330)**2) for k in range(1,9)))
def horn(m,t,v=.09): x=_env(.22); m.add(t,v*np.minimum(1,x/.01)*np.minimum(1,(.22-x)/.03)*(np.sign(np.sin(2*np.pi*392*x))+np.sign(np.sin(2*np.pi*494*x)))*.5)
def audio(T,s):
    m=Fx(T); A=[CH_('G3 B3 D4 G4 B4'),CH_('C4 E4 G4 C5 E5'),CH_('D4 F#4 A4 D5 F#5'),CH_('G3 B3 D4 G4 B4')]; B=[CH_('G2 D3'),CH_('C3 G2'),CH_('D3 A2'),CH_('G2 D3')]; W=[CH_('B5 D6 G5 B5'),CH_('C6 E6 G5 C6'),CH_('A5 D6 F#5 A5'),CH_('G5 B5 D6 G5')]
    def band(a,b,st,wh=1,v=1): play(m,banjo,a,b,A,st,(0,2,3,1,4,3,2,1),.17*v,8); play(m,bass,a,b,B,st*2,(0,1),.2*v,4); shaker(m,a,b,st,.022*v); wh and play(m,whistle,a,b,W,st*2,(0,None,1,2),.045*v,4)
    band(.05,s[2],.155); band(s[2],s[3]-.15,.115,0,1.1); band(s[3]+2.0,s[3]+2.7,.19,0,.5); band(s[4],s[5]+.2,.17,0,.8); band(s[5]+2.8,T-.9,.15,1,1.05)
    m.noise(0,s[3],50,220,.09,23); m.noise(s[2],s[3]-s[2],80,400,.06,31); horn(m,1.95); horn(m,2.2); m.pop(1.35,600,.14); moo(m,3.3); moo(m,s[1]+1.1); m.pop(s[1]+1.35,300,.2); m.pop(s[1]+3,420,.14)
    for i,q in enumerate((.5,1.85,3.2)): m.pop(s[2]+q,320+90*i,.24); moo(m,s[2]+q-.05,.13,1+.15*i)
    m.rise(s[3]-.1,.8,420,90,.12); m.noise(s[3]+.1,s[4]-s[3]-.2,2500,7000,.022); [m.pop(s[3]+.4+i*.2,150+30*(i%2),.16) for i in range(6)]; m.pop(s[3]+1.9,520,.14); [m.noise(s[3]+3.3+i*.24,.12,400,2800,.17) for i in range(5)]; moo(m,s[3]+3.7,.1,1.2)
    [m.step(s[4]+.1+i*.13) for i in range(6)]; m.pop(s[4]+.95,560,.14); m.pop(s[4]+1.9,240,.16); m.rise(s[4]+2.2,.8,300,1100,.09); m.noise(s[4]+2.6,2.1,300,1500,.04,.4); m.chime(s[4]+3.0)
    m.pop(s[5]+.3,540,.14); m.rise(s[5]+.9,.7,400,150,.09); m.pluck(s[5]+1.6,98,.3); m.pluck(s[5]+1.85,92.5,.3); m.laugh(s[5]+2.9,6,190,.17); m.laugh(s[5]+3.0,6,420,.12)
    m.noise(s[6],T-s[6]-.3,300,1500,.045,.4); m.laugh(s[6]+.3,7,420,.13); m.laugh(s[6]+.5,6,200,.14); m.pop(s[6]+.45,500,.2); moo(m,s[6]+.9,.12); m.chime(s[6]+2.5); return m.out()
if __name__=='__main__': main(SH,audio,'stick-wrongturn.mp4')
