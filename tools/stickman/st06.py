from stick import *
S=1.18   # the children are small, so they are drawn larger
KN=dict(hip=66,lf=(-104,-6),rf=(66,0))  # kneeling
SITG=dict(hip=30,lf=(96,0),rf=(140,0))
def towel(c,x,y,col='3F8FC9'):
    c.move_to(x-150,y-14); c.line_to(x+150,y-14); c.line_to(x+176,y+30); c.line_to(x-176,y+30); c.close_path(); out(c,col,7)
    for i in range(1,4): q=-1+i*.5; c.move_to(x+150*q,y-10); c.line_to(x+176*q,y+26); stroke(c,'FFFFFF',12)
def lying(c,x,y,u,face=1,mood='smile',ice=1,lau=0): fig(c,'kid',x,y,S,face,34+6*lau*abs(math.sin(u*11)),(110,0),(156,-6-60*lau*abs(math.sin(u*9))),(-86,64),(104,L(6,-6,math.sin(u*2)*.5+.5)+30*lau*math.sin(u*18)),-.3-.12*lau,.1*lau,mood,u,.3,icecream if ice else None)
def rush(u,t0,x0,x1,up=.8,hold=.25,dn=1.5):
    """front of a wave: starts at t0 from x0, reaches x1, slides back"""
    q=u-t0
    return x0+18*math.sin(u*2.4) if q<0 else L(x0,x1,eout(q,up)) if q<up+hold else L(x1,x0,ez((q-up-hold)/dn))
def pat(c,x,y,u,on,face=-1,mood='smile',who='lila',hold=None): a=abs(math.sin(u*8))*on; fig(c,who,x,y,S,face,**KN,lh=(104,66-40*a),rh=(120,30+44*a),lean=.24,tilt=.06,mood=mood,t=u,hold=hold)
def flagfloat(c,x,y,u): c.save(); c.translate(x,y+8*math.sin(u*5)); c.rotate(1.1+.2*math.sin(u*4)); c.move_to(0,0); c.line_to(0,-90); stroke(c,INK,6); c.move_to(0,-90); c.line_to(52,-72); c.line_to(0,-52); c.close_path(); out(c,'E2574C',5); c.restore()
def d1(c,u,d):
    c.save(); zm(c,L(1.08,1.12,ez(u/d)),800,1760); hit=2.55; e=L(90,215,ez(u/1.9))
    e=L(215,420,eout(u-1.9,.95)) if u>1.9 else e; m=ez((u-hit)/.35); shake(c,u-hit,10); shore(c,u,'day',-60); towel(c,870,GY+70); 
    k=u>2.6; lying(c,870,GY+66,u,-1,'smile' if u<1.7 else 'laugh',1,.5*(u>1.7))
    castle(c,330,GY+10,1.12,1,m,1,u); b=back((u-2.35),.35); 
    if u<2.3: pat(c,525,GY+20,u,1,-1,'smile')
    else: fig(c,'lila',L(525,600,b),GY+16-0,S,-1,L(66,200,b),(L(-104,-34,b),0),(L(66,34,b),0),(-60,L(66,-60,b)),(70,L(40,-70,b)),L(.24,-.1,b),0,'shock',u)
    seawave(c,e,L(190,330,ez((u-.2)/1.6))*(1-.75*ez((u-2.5)/.6)),u); splash(c,330,GY,u-hit,1.05,.9,24,'BFEBF7'); c.restore()
def d2(c,u,d):
    c.save(); zm(c,1.12,800,1760); e=L(420,-170,ez(u/1.6)); shore(c,u+4,'day',420); castle(c,330,GY+10,1.12,1,1); towel(c,870,GY+70); lying(c,870,GY+66,u,-1,'laugh',1,1)
    fig(c,'lila',600,GY+16,S,-1,200,lh=(-40,110),rh=(44,112),tilt=.18*ez((u-.6)/.4),lean=.06,mood='shock' if u<.6 else 'sad',t=u); seawave(c,e,24*(1-ez(u)),u+3); flagfloat(c,L(330,60,ez(u/2)),GY-10,u) if u<2.4 else None
    c.restore(); bubble(c,'Ha ha! All gone!',690,860,u-.75,130,60)
def d3(c,u,d):
    c.save(); zm(c,1.08,900,1760); hit=3.0; e=-170+14*math.sin(u*3) if u<2.2 else L(-170,540,eout(u-2.2,1.05)); h=0 if u<1.2 else L(60,390,ez((u-1.2)/1.1))*(1-.75*ez((u-hit)/.6)); m=ez((u-hit)/.35); shake(c,u-hit,13); shore(c,u+8,'day',420 if u<hit else 540); towel(c,925,GY+70); lying(c,925,GY+66,u,-1,'smile' if u<hit+.35 else 'laugh',1,1.0*(u>hit+.35))
    castle(c,450,GY+10,.92,2,m,cl(u/1.7)*.999 if u<1.7 else 1,u); b=back(u-2.75,.35)
    if u<2.7: pat(c,655,GY+22,u,u<1.9,-1,'smile')
    else: fig(c,'lila',L(655,700,b),GY+18,S,-1,L(66,200,b),(L(-104,-34,b),0),(L(66,34,b),0),(L(-60,-40,ez((u-3.9)/.3)),L(66,L(-60,110,ez((u-3.9)/.3)),b)),(L(70,44,ez((u-3.9)/.3)),L(40,L(-70,112,ez((u-3.9)/.3)),b)),0,.16*(u>3.9),'shock' if u<3.9 else 'sad',u)
    seawave(c,e if u<4 else L(540,0,ez((u-4)/1.2)),h,u); splash(c,450,GY,u-hit,1.35,.95,28,'BFEBF7'); c.restore(); pill(c,'Try 2',ez(u*4)*(1-ez((u-1.6)*4)))
LINE=560
def line(c,k):
    c.save(); c.set_dash([34,22]); c.move_to(LINE+96,1440); n=int(40*k); [c.line_to(LINE+96-(i*10)*.42+9*math.sin((1440+i*10)*.05),1440+i*10) for i in range(1,n+1)]
    if n: stroke(c,'FFF6D8',13)
    c.restore()
def d4(c,u,d):
    c.save(); zm(c,L(1.16,1.26,ez((u-.8)/1.3)),700,1760); shore(c,u+14,'day',LINE-20); seawave(c,-60,0,u); castle(c,450,GY+10,.92,2,1); ln=ez((u-2.9)/1.0); line(c,ln)
    crab(c,L(260,400,ez(u/1.4))+14*math.sin(u*6)*(u<1.4),GY+150,u,1.1)
    if u<2.6: k=ez((u-2.3)/.3); fig(c,'lila',800,GY+24,S,-1,L(30,120,k),(96,0),(L(140,40,k),0),(L(86,40,k),L(40,90,k)),(L(80,60,k),L(24,60,k)),L(.2,.05,k),L(.24,0,ez((u-1.3)/.3)),'sad' if u<1.5 else 'smile',u,.6)
    else: q=ez((u-2.6)/.3); fig(c,'lila',800,GY+24,S,-1,L(120,170,q),(-50,0),(50,0),(-40,60),(L(60,146,q),L(60,112+10*math.sin(u*9),q)),L(.05,.4,q),.05,'smile' if u<4 else 'kind',u,.4,lambda c:bar(c,-14,-40,34,64,8,'A86A3E'))
    c.restore(); bulb(c,820,1010,u-1.55) if u<2.8 else None; bubble(c,'The sea stops here!',560,820,u-3.55,110,60)
def moat(c,x,y,k,f=0):
    if k<=0:return
    ell(c,x,y+16,300*k,58*k); out(c,'B98A4A',7); f>0 and (ell(c,x,y+18,276*k,45*k*f),out(c,'49BDE0',5))
CX=830
def d5(c,u,d):
    c.save(); zm(c,1.0,540,1760); shore(c,u+20,'day',LINE-20); seawave(c,-60,0,u); line(c,1); moat(c,CX,GY+20,ez((u-.2)/1.2)*.82); g=cl((u-.9)/2.6); castle(c,CX,GY+20,.8,3,0,g if g<1 else 1,u)
    # she digs behind the castle, then in front
    x=CX-250+60*math.sin(u*1.2) if u<1.2 else CX+0
    if u<1.0: pat(c,600,GY+120,u,1,1,'smile',hold=spade)
    else: pat(c,L(600,500,ez((u-1)/.5)),GY+120,u,u<3.6,1,'smile' if u<3.6 else 'laugh',hold=lambda c:bucket(c,'E2574C'))
    X,k=go(1240,190,u-.6,2.0,S*.72); X=X
    towel(c,190,GY+150,'F28A3C') if u>2.4 else None
    if u<2.65: fig(c,'kid',X,GY+(150 if u>.0 else 0),S,-1,200,lh=(40,60),rh=(100,30),mood='laugh',t=u,look=.2,hold=icecream,**k)
    else: lying(c,190,GY+146,u,1,'laugh',1,.6)
    c.restore(); pill(c,'Try 3',ez(u*4)*(1-ez((u-1.6)*4))); bubble(c,'It will fall again!',400,1000,u-3.0,-140,58)
def d6(c,u,d):
    c.save(); zm(c,1.0,540,1760); hit=1.55; E=LINE-46; e=-160+120*ez(u/.9) if u<.9 else L(-40,E,eout(u-.9,1.2)) if u<3 else L(E,-120,ez((u-2.9)/1.1)); shake(c,u-hit,14); shore(c,u+26,'day',LINE-20); line(c,1)
    h=L(120,470,ez(u/1.0))*(1-.9*ez((u-1.5)/.8)); f=ez((u-1.9)/.5); moat(c,CX,GY+20,.82,f); castle(c,CX,GY+20,.8,3,0,1,u); wob=0
    j=u>2.5; y=abs(math.sin((u-2.5)*6.5))*50*j; fig(c,'lila',975,GY+150-y,S,-1,200,(-34,.4*y),(34,.4*y),(-60,L(110,-120,ez((u-2.4)/.25))),(70,L(90,-124,ez((u-2.4)/.25))),0,0,'smile' if u<.6 else 'shock' if u<2.4 else 'laugh',u,.3)
    wet=u>hit
    if not wet: towel(c,190,GY+150,'F28A3C'); lying(c,190,GY+146,u,1,'laugh' if u<.7 else 'shock',1,.4*(u<.7))
    else:
        q=u-hit; x=L(190,330,eout(q,.8)); s2=u>2.9; 
        fig(c,'kid',x,GY+150-30*math.sin(math.pi*cl(q/.7)),S,1,L(34,40,cl(q)),(96,0),(140,0),(-90,L(-60,60,ez((q-1.2)/.4))),(90,L(-80,40,ez((q-1.2)/.4))),-.1,.2*math.sin(q*9)*(q<1.1),'shock' if u<3.6 else 'shame',u,.3)
        if u>1.9: c.save(); c.translate(x+16,GY+150-S*.72*345); c.rotate(.1); c.move_to(-86,14); c.curve_to(-60,-44,60,-44,86,10); c.curve_to(90,50,74,70,66,84); c.curve_to(56,50,66,30,40,10); c.curve_to(20,40,10,46,4,30); c.curve_to(-10,8,-40,4,-54,24); c.curve_to(-60,50,-70,60,-78,56); c.close_path(); out(c,'3F8E45',6); c.restore()
    seawave(c,e,h,u,a=.8); splash(c,240,GY+120,u-hit,1.2,1,26,'BFEBF7'); splash(c,CX-230,GY+20,u-2,.7,.7,16,'BFEBF7')
    if 1.7<u<4.2: c.save(); c.translate(L(300,120,ez((u-2.9)/1.2)),GY+90+8*math.sin(u*5)); c.rotate(1.4+.2*math.sin(u*4)); u<4 and icecream(c); c.restore()
    c.restore(); bubble(c,'It stands!',760,880,u-2.75,140,70)
def d7(c,u,d):
    c.save(); zm(c,1.05,540,1760); shore(c,u+33,'dusk',330); seawave(c,-90+20*math.sin(u*1.4),0,u,'dusk'); moat(c,560,GY+20,1.13,.9); castle(c,560,GY+20,1.0,3,0,1,u)
    g=back(u-1.9,.5); 
    if u>1.9: castle(c,560,GY-92,.62,2,0,max(.02,cl((u-1.9)/1.1)) if u<3 else 1,u)
    gv=ez((u-.5)/.4); got=u>.95
    fig(c,'lila',880,GY+130,S,-1,L(200,200,0),(-34,0),(34,0),(-40,100),(L(L(60,150,gv),120,ez((u-1.4)/.4)),L(L(70,10,gv),0+30*abs(math.sin(u*6))*(u>1.8),ez((u-1.4)/.4))),.1,.04,'kind',u,.3,None if got else (lambda c:bucket(c)))
    x,k=go(-100,230,u-.05,.0+.8,S*.72); sm='shame' if u<1.1 else 'kind' if u<2.4 else 'laugh'
    fig(c,'kid',x,GY+130,S,1,200,lh=(-40,100),rh=(L(60,140,gv),L(80,L(10,30*abs(math.sin(u*6+1)),ez((u-1.6)/.3)),gv)),lean=.1,tilt=.08*(u<1.1),mood=sm,t=u,look=.3,hold=(lambda c:bucket(c,'E2574C',u<2.2)) if got else None,**k)
    if .75<u<1.15: c.save(); z=ez((u-.75)/.2); c.restore()
    crab(c,120+30*math.sin(u),GY+240,u,.9); c.restore(); bubble(c,'Build with me?',640,800,(u-.4) if u<2.4 else 0,170,62); moral(c,u-2.9,'Fall. Learn.','Build it smarter.') if u>2.9 else None
SH=[(3.9,d1),(3.4,d2),(5.2,d3),(5.2,d4),(4.7,d5),(5.6,d6),(7.0,d7)]
def audio(T,s):
    m=Fx(T); A=[CH_('C4 E4 G4 A4'),CH_('F4 A4 C5 D5'),CH_('G4 B4 D5 F5'),CH_('C4 E4 G4 C5')]; pl=lambda m,t,f,v:m.pluck(t,f,v,.5); U=(0,None,2,1,3,None,2,1)
    def band(a,b,ch=A,st=.17): play(m,mari,a,b,ch,st,U,.2); play(m,pl,a,b,[[q[0]/2,q[2]/2] for q in ch],st*2,(0,1),.16,4); shaker(m,a,b,st)
    band(.1,s[1]-1.5); band(s[1]+.7,s[2]); band(s[2]+.1,s[2]+2.6,A,.16); play(m,pl,s[3]+.1,s[3]+1.4,[CH_('A3 C4 E4 A4')],.36,(3,2,1,0),.14); band(s[3]+2.8,s[4]); band(s[4]+.1,s[5]+.6,A,.15); band(s[5]+2.5,T-1.3,A,.17); play(m,bell,s[6]+.2,T-1.5,[CH_('C5 G5 E5 A5'),CH_('F5 C5 A5 D5')],.51,(0,1,2,3),.05)
    m.noise(0,T,300,2600,.022,.22)
    def big(t,v): m.noise(t-.9,1.7,120,2600,v); m.thud(t); m.noise(t,.9,1500,9000,v*.8)
    big(2.5,.16); big(s[2]+2.95,.22); big(s[5]+1.5,.27); m.rise(1.35,.3,400,700,.08); m.rise(s[5]+.3,1.1,160,420,.05)
    for a,n in((.1,7),(s[2]+.1,6),(s[4]+1.1,9)): [m.noise(a+i*.28,.08,400,2600,.1) for i in range(n)]
    m.laugh(s[1]+.7,9,360,.2); m.laugh(s[2]+3.5,8,370,.2); m.rise(s[1]+.1,.6,500,200,.08); m.rise(s[2]+3.05,.7,600,180,.08)
    for i in range(6): m.pop(s[3]+.2+i*.2,700+60*(i%2),.05)
    m.chime(s[3]+1.55); m.noise(s[3]+2.9,1,900,3500,.05,7); m.pop(s[3]+3.6,420)
    for i in range(5): m.pop(s[4]+.95+i*.5,300+50*i,.2)
    m.laugh(s[4]+3,7,360,.16); m.noise(s[5]+1.95,.5,400,1600,.08,9); m.chime(s[5]+2.6); m.pop(s[5]+2.8,500); m.pop(s[6]+.45,380); m.chime(s[6]+.95); [m.pop(s[6]+2+i*.35,330+60*i,.15) for i in range(3)]; m.chime(s[6]+3.7); m.laugh(s[6]+2.5,5,360,.09); return m.out()
if __name__=='__main__': main(SH,audio,'stick-sandcastle.mp4')
