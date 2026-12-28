from stick import *
S=.9
def cyc(u,p=1.15):
    """one shovel stroke: 0 push, then lift and throw. returns push 0..1, lift 0..1, index, seconds since the throw"""
    n=int(max(0,u)/p); q=(max(0,u)-n*p)/p; return eout(q,.4)*(1-ez((q-.75)/.25)),ez((q-.42)/.16)*(1-ez((q-.75)/.25)),n,(q-.55)*p
def digger(c,who,x,y,u,p=1.15,s=S,mood='smile',face=1):
    a,l,n,z=cyc(u,p); fig(c,who,x+26*a*face,y,s,face,L(196,176,a),(-60,0),(52,0),(L(20,40,a),L(100,104,a)-60*l),(L(96,128,a),L(112,120,a)-96*l),L(.2,.36,a)-.2*l,.12*a,mood,u,.1,lambda c:shovel(c,.05<l and z<0,-.15-.75*l))
    fling(c,x+190*face*s,y-150,z,150*face)
def d1(c,u,d):
    c.save(); zm(c,L(1.12,1.24,ez(u/d)),440,1740); p=1.15; a,l,n,z=cyc(u,p); x=250+62*(n+a); winter(c,u,'dawn',-400,x+150); digger(c,'noah',x-26*a,GY,u,p,mood='smile'); c.restore(); pill(c,'Every day, 5 AM',ez((u-.2)*4)*(1-ez((u-2.9)*3)))
def cup(c): c.move_to(-17,-40); c.line_to(17,-40); c.line_to(13,8); c.line_to(-13,8); c.close_path(); out(c,'FFF6E4',5); rr(c,-20,-48,40,12,5); out(c,'8A5230',5)
def phone(c): rr(c,-13,-40,28,50,6); out(c,'2B2F4A',5); fill(c,'9AD3F0') 
def loaves(c): c.move_to(-46,-14); c.line_to(46,-14); c.line_to(34,34); c.line_to(-34,34); c.close_path(); [bread(c,q,-26,.62) for q in()]; out(c,'B5743F',6); bread(c,-14,-24,.6); bread(c,18,-22,.6)
def pack(c): pass
def d2(c,u,d):
    c.save(); zm(c,1.13,520,1740); winter(c,u+3,'day',-400,1500,30); wv=.6<u<1.9; w=math.sin(u*16)*22*wv
    fig(c,'noah',860,GY-74,S*.95,-1,203,rh=(L(54,96,wv),L(96,-120,ez((u-.5)/.3)*(1-ez((u-2.6)/.6)))+w*.4),lh=(30,50),tilt=.14*ez((u-3)/.5),mood='smile' if u<2.7 else 'sad',t=u,look=.3)
    c.save(); c.translate(760,GY-150); c.rotate(.75); shovel(c); c.restore()
    x,k=go(1300,-250,u-.1,3.4); fig(c,'mia',x,GY+18,S,-1,203,rh=(104,30),lh=(-46,100),tilt=.16,lean=.06,mood='calm',t=u,look=.3,hold=cup,**k)
    x,k=go(-240,1350,u-.9,2.5,.76); fig(c,'leo2',x,GY+52,S,1,200,lh=(-70,60+20*math.sin(u*14)),rh=(80,50-20*math.sin(u*14)),lean=.2,mood='laugh',t=u,**k)
    x,k=go(-300,1400,u-2.1,3.6,.9); fig(c,'baker',x,GY+20,S,1,203,rh=(100,50),lh=(60,60),mood='calm',t=u,look=.4,hold=loaves,**k)
    c.restore(); bubble(c,'Good morning!',700,730,(u-.7) if u<2.8 else 0,140,58)
def d3(c,u,d):
    n=min(2,int(u/1.55)); q=u-1.55*n; m=('grey','dark','dawn')[n]; c.save(); zm(c,1.2,460,1740); p=.95; a,l,j,z=cyc(q+.1,p); x=(260,330,400)[n]+55*(j+a); winter(c,u+7,m,-400,x+150,(150,70,40)[n]); wind=n==0
    if wind: [(c.move_to(((i*197+u*1900)%1700)-400,1000+i*61),c.line_to(((i*197+u*1900)%1700)-190,990+i*61),c.set_source_rgba(1,1,1,.6),c.set_line_width(7),c.stroke()) for i in range(12)]
    if n==1: glow(c,x-90,GY-260,340,'FFD98A',.45)
    co=n==2 and q>.75; digger(c,'noah',x-26*a,GY,0 if co else q+.1,p,mood=('calm','smile','sad' if not co else 'hot')[n])
    if co: puff(c,x+120,GY-330,q-.8,7,'FFFFFF',.6)
    k=max(1-ez(q/.18),0) if n else 0
    if k: tint(c,'FFFFFF',k)
    c.restore(); al=ez(q*7)*(1-ez((q-1.38)*8)*(n<2)); pill(c,('Storm','Night','Even sick')[n],al)
def slip(c,who,x,y,f,s=S,face=1,hold=None,k=None,mood='smile',v=0):
    """f = seconds since the foot slid; falls on the seat"""
    if f<0: return fig(c,who,x,y,s,face,203,lh=(-50,100),rh=(90,50),mood=mood,t=f+9,hold=hold,**(k or {}))
    e=ein(f,.42); b=bounce(f-.42,.5) if f>.42 else 0; up=ez(f/.2)*(1-ez((f-.5)/.3)); X=x+face*110*eout(f,.7)
    fig(c,who,X,y-26*up,s,face,L(203,34,e),(L(-20,96,ez(f/.25)),-60*up),(L(40,150,ez(f/.25)),-96*up),(L(-60,-74,e),L(-60*ez(f/.15),64,e)),(L(100,76,e),L(-110*ez(f/.15),70,e)),L(-.35*ez(f/.2),-.12,ez((f-.5)/.3)),-.1,'shock' if f<1.15 else 'sad',f+3,.1,None); puff(c,X,y,f-.4,9,'FFFFFF')
def d4(c,u,d):
    c.save(); zm(c,1.13,540,1740); [shake(c,u-t,7) for t in(1.32,2.32,3.12) if 0<u-t<.6]; winter(c,u+5,'grey',None,None,60)
    [ (ell(c,120+i*170,GY+30+(i%3)*14,70,9),fill(c,'BFE2F5',.8)) for i in range(7)]
    f=u-1.9; x,k=go(1300,930,u-.6,1.3); slip(c,'mia',x,GY+6,f,S,-1,cup,k,'calm')
    if f>0: c.save(); c.translate(x-90-170*f,GY-330-300*f+900*f*f if f<.95 else GY+10); c.rotate(-8*min(f,.95)); (f<.95) and cup(c); c.restore()
    f=u-2.7; x,k=go(-260,440,u-.9,1.8); slip(c,'baker',x-20,GY+26,f,S,1,loaves,k,'smile')
    if f>0:
        for i in range(3): vx=(-60,130,260)[i]; t=min(f,.9+.06*i); c.save(); c.translate(x+80+vx*t,GY-260-(520+60*i)*t+(840+20*i)*t*t); c.rotate(7*t+i); bread(c,0,0,.75); c.restore()
    f=u-.9; x,k=go(-150,85,u,.9,.76); slip(c,'leo2',x,GY+66,f,S,1,None,k,'laugh')
    c.restore(); pill(c,'One morning...',ez((u-.1)*5)*(1-ez((u-2.3)*4))); bubble(c,'Where is the path?',540,800,u-3.7,-120,62)
def inbed(c):
    c.rectangle(-60,60,300,120); out(c,'8A5230',7); fig(c,'noah',60,236,.62,1,120,mood='sad',t=2); c.move_to(-60,96); c.curve_to(40,60,140,66,250,100); c.line_to(250,200); c.line_to(-60,200); c.close_path(); out(c,'C2574C',7)
def sickwin(c): c.save(); c.translate(-8,-14); c.scale(.6,.6); c.translate(-80,-20); fig(c,'noah',80,300,.8,1,150,mood='hot',t=3); c.move_to(-140,110); c.curve_to(0,84,140,84,320,116); c.line_to(320,300); c.line_to(-140,300); c.close_path(); out(c,'C2574C',9); c.restore()
def d5(c,u,d):
    c.save(); zm(c,L(1.05,1.28,ez((u-1.4)/1.4)),500,1500); winter(c,u+9,'grey',None,None,60,0); cabin(c,620,GY-60,u,1.18,1,win=sickwin)
    c.save(); c.translate(893,GY-165); c.rotate(.85); shovel(c); c.restore(); ell(c,925,GY+2,100,32); fill(c,'FFFFFF')
    x,k=go(-160,235,u,1.4,.76); m='smile' if u<1.5 else 'shock' if u<2.7 else 'shame'; tl=.12*(u>2.7); fig(c,'leo2',x,GY+50,S*1.04,1,203,lh=(-50,110),rh=(L(60,50,0),110),tilt=tl,mood=m,t=u,look=.5,**k)
    c.restore(); think(c,330,560,250,u-2.7,lambda c:(winter(c,u,'dawn',-400,640),digger(c,'noah',430,GY,u-2.7,mood='smile')),300,1040)
    bubble(c,'Cough!',700,760,(u-1.35) if u<2.75 else 0,-110,54)
def d6(c,u,d):
    c.save(); zm(c,1.1,500,1740); p=.8; a,l,n,z=cyc(u-.5,p); x=180+56*(n+a)*(u>.5); winter(c,u+2,'day',-400,x+130,20)
    y=u-1.5; x2,k2=go(-260,-20,y,.8); b=u-1.5
    X,k=go(1300,820,u-1.2,1.0)
    if u<2.3: fig(c,'mia',X,GY-60,S,-1,203,lh=(-40,90),rh=(90,60),mood='kind',t=u,hold=lambda c:shovel(c,0,-.2),**k)
    else: digger(c,'mia',820-46*int((u-2.3)/.9),GY-60,u-2.3,.9,mood='kind',face=-1)
    X,k=go(1500,960,u-1.7,1.1)
    if u<2.9: fig(c,'baker',X,GY+60,S,-1,203,lh=(-40,90),rh=(90,60),mood='kind',t=u,hold=lambda c:shovel(c,0,-.2),**k)
    else: digger(c,'baker',960-46*int((u-2.9)/.95),GY+60,u-2.9,.95,mood='laugh',face=-1)
    digger(c,'leo2',x-26*a,GY+24,u-.5,p,S*1.02,'kind' if u<2 else 'laugh'); c.restore(); bubble(c,'My turn!',330,860,(u-.4) if u<2.2 else 0,-30,64)
def d7(c,u,d):
    c.save(); zm(c,L(1.05,1.1,ez(u/2)),560,1700); winter(c,u+4,'gold',-400,1500,26,0); op=ez((u-.7)/.5); cabin(c,770,GY-52,u,1.12,1,op)
    ox=940
    if op>.1:
        x,k=go(ox,770,u-1.1,.9); y=GY-52+62*ez((u-1.1)/.9); fig(c,'noah',x,y,S*L(.9,1,ez((u-1.1)/.9)),-1,196,lh=(20,50),rh=(L(62,96,ez((u-2.3)/.3)),L(100,30,ez((u-2.3)/.3))),lean=.04,tilt=.05,mood='shock' if u<2.2 else 'kind',t=u,look=.3,hold=cup if u>2.7 else None,**k)
        if u>3: z=cl((u-3)/1.1); ell(c,x-52,y-S*430+70*z,7,11); fill(c,'8FD0F5',.9*(1-z*.6))
    ch=u>.2; b=lambda i:abs(math.sin(u*7+i))*24*(u<2.3 or u>3.2)
    fig(c,'mia',120,GY-20-b(0),S,1,203,(-34,b(0)*.5),(34,b(0)*.5),(-90,-120),(100,-130),0,0,'laugh',u)
    fig(c,'baker',300,GY+6-b(1),S,1,203,(-34,b(1)*.5),(34,b(1)*.5),(-90,-120),(96,-130),0,0,'laugh',u)
    gv=ez((u-2.2)/.4); fig(c,'leo2',540,GY+36,S*1.02,1,203,lh=(-50,100),rh=(L(70,166,gv),L(40,-24,gv)),lean=.16*gv,mood='kind',t=u,look=.3,hold=cup if u<=2.7 else None)
    c.restore(); bubble(c,'Thank you!',360,800,(u-.3) if u<2.6 else 0,-30,72); moral(c,u-2.9,'Notice the people','who help in silence') if u>2.9 else None
SH=[(4.7,d1),(4.8,d2),(4.65,d3),(5.3,d4),(5.4,d5),(4.9,d6),(7.2,d7)]
def audio(T,s):
    m=Fx(T); A=[CH_('G4 B4 D5 G5'),CH_('E4 G4 B4 E5'),CH_('C4 E4 G4 C5'),CH_('D4 F#4 A4 D5')]; Bm=[CH_('E4 G4 B4 E5'),CH_('C4 E4 G4 B4')]
    play(m,bell,.3,s[2],A,.42,(0,2,1,3,2,None),.09,6); m.pad(0,s[2]+.5,[98,146.8,196],.035); play(m,bell,s[2]+.1,s[3],Bm,.38,(0,2,3,1),.08); m.pad(s[2],s[3],[82.4,123.5],.05)
    play(m,mari,s[3]+.1,s[3]+3.3,[CH_('G3 B3 D4 F4'),CH_('C4 E4 G4 Bb4')],.2,(0,None,2,1,3,None),.2,6)
    m.pad(s[4],s[5]+.4,[82.4,123.5,164.8,196],.04); play(m,bell,s[4]+1.4,s[5]-.2,Bm,.55,(3,2,1,0),.09); play(m,bell,s[5]+.1,T-1.4,A,.28,(0,2,3,5,3,2),.1,6); play(m,mari,s[5]+.5,T-1.4,[[f/2 for f in q] for q in A],.42,(0,2),.16,4); m.pad(s[5]+.3,T-.1,[98,146.8,246.9],.04)
    m.noise(0,T,250,900,.012,.3); m.noise(s[2],1.7,300,1500,.12,3)
    def dig(t,p,n):
        for i in range(n): m.noise(t+i*p+.05,.3,700,4500,.1); m.noise(t+i*p+.62*p,.25,250,1500,.07)
    dig(0,1.15,4); dig(s[2],.95,2); dig(s[2]+1.5,.95,2); dig(s[2]+3.0,.95,1); dig(s[5]+.5,.8,5); dig(s[5]+2.3,.9,3)
    for i in range(3): m.noise(s[2]+3.85+i*.22,.14,250,1400,.16)
    for i in range(12): m.noise(s[1]+.2+i*.3,.09,900,5000,.045)
    m.pop(s[1]+.7,330,.15); m.rise(s[1]+2.8,.7,420,240,.05); m.bird(s[1]+1.5)
    for t in(.9,1.9,2.7): m.rise(s[3]+t,.4,900,250,.11); m.thud(s[3]+t+.42); m.noise(s[3]+t+.4,.3,300,2500,.12)
    m.pop(s[3]+3.75,260); m.rise(s[4]+1.5,.35,350,700,.08); m.chime(s[4]+2.75); m.pop(s[5]+.45,420); m.laugh(s[5]+3.2,6,280,.1)
    m.noise(s[6]+.7,.4,150,900,.09); m.chime(s[6]+1.1); m.laugh(s[6]+.3,7,310,.1); m.chime(s[6]+2.75); return m.out()
if __name__=='__main__': main(SH,audio,'stick-snow.mp4')
