from stick import *
S=1.0; A=('adam','nora','tim'); B=('hamid','salma','zoe'); CF='BUS'
def sit(c,who,x,face,u,mood,hand,tilt=0,hold=None,lh=(52,96),lean=.03,look=.2): fig(c,who,x,GY,S,face,100,(104,0),(148,0),lh,hand,lean,tilt,mood,u,look,hold)
def chairs(c):
    for x,f in((250,1),(830,-1)): [bar(c,x+q,GY,x+q,GY-84,9,'6B4530') for q in(-50,50)]; bar(c,x-f*62,GY-84,x-f*70,GY-260,10,'6B4530'); rr(c,x-f*70-14,GY-270,28,120,10); out(c,'8A5230',6); rr(c,x-70,GY-98,140,22,9); out(c,'8A5230',6)
def room_(c,u,fam,lamp=1,dark=0):
    if fam is A: homewall(c,u,'BFC8D6','7C6A62',1,'6A7FA0')
    else: homewall(c,u,'F0CF9E','A8744A',1,'C8553D')
    ceillamp(c,540,1010,lamp); chairs(c)
def ph(on): return lambda c:phone(c,on)
RD=(100,36)  # hand while reading a phone
def famA(c,u,dad='calm',mom='calm',kid='sad',on=1,dh=RD,mh=RD,dt=.2,mt=.2,kh=(60,70),kl=(-60,70),khold=None,dp=1,mp=1,kx=540,kf=1,kt=0):
    fig(c,'tim',kx,GY-30,1.12,kf,190,lh=kl,rh=kh,tilt=kt,mood=kid,t=u,look=.1,hold=khold)
    sit(c,'adam',250,1,u,dad,dh,dt,ph(on) if dp else None); sit(c,'nora',830,-1,u+1,mom,mh,mt,ph(on) if mp else None)
def famB(c,u,m=('laugh','laugh','laugh'),h=0,kh=(96,30),kl=(-60,60)):
    w=16*math.sin(u*7); fig(c,'zoe',540,GY-30-12*abs(math.sin(u*6))*h,1.12,1,190,lh=kl,rh=kh,mood=m[2],t=u,look=.1)
    sit(c,'hamid',250,1,u,m[0],(122,20+w),-.06,lh=(80,-30-w)); sit(c,'salma',830,-1,u+1,m[1],(118,10-w),-.05,lh=(60,60))
def cups(c,x,y,n=6,fall=-1):
    pos=[(-60,0),(0,0),(60,0),(-30,1),(30,1),(0,2)]
    for i,(a,r) in enumerate(pos[:n]):
        X,Y,R=x+a,y-r*62,0
        if fall>0: f=max(0,fall-.05*(2-r)); vx=(a*2.4+40*(1 if i%2 else -1)); g=min(1,f/.62); X+=vx*g; Y=min(y,Y-190*f*(1 if r else .4)+900*f*f) if g<1 else y; R=(1.57+i)*g if r else .5*g*i
        c.save(); c.translate(X,Y-28); c.rotate(R); c.move_to(-17,-28); c.line_to(17,-28); c.line_to(25,28); c.line_to(-25,28); c.close_path(); out(c,('E2574C','3F8FC9','F5B82E','4FA66A','F28BB0','8A5BB5')[i],6); c.restore()
def tableA(c): diningtable(c,540,GY+20); plate(c,440,GY-134); plate(c,640,GY-134)
def draw_(c,s=1):
    """the child's drawing: two grown-ups with phones, a small child alone"""
    c.save(); c.scale(s,s); c.rectangle(-150,-110,300,220); out(c,'FFFDF4',7/ s**.5)
    def man(x,h,col,ph=0): c.new_sub_path(); c.arc(x,70-h,h*.24,0,7); stroke(c,col,5); c.move_to(x,70-h*.76); c.line_to(x,70-h*.3); c.line_to(x-h*.16,70); c.move_to(x,70-h*.3); c.line_to(x+h*.16,70); c.move_to(x,70-h*.6); c.line_to(x+h*.26,70-h*.62); c.move_to(x,70-h*.6); c.line_to(x-h*.2,70-h*.42); stroke(c,col,5); ph and (rr(c,x+h*.22,70-h*.82,h*.16,h*.26,3),fill(c,'3F8FC9'))
    man(-96,130,'2F5D8A',1); man(-14,122,'C2452D',1); man(98,72,'E8803A'); c.move_to(-130,84); c.line_to(130,84); stroke(c,'4FA66A',5)
    ell(c,94,-4,5,3); fill(c,'E8803A'); c.move_to(88,8); c.curve_to(93,2,99,2,104,8); stroke(c,'E8803A',3.5); c.restore()
def slot(c,y,h,f):
    """one flat of the building: scene y 850..1690 shown in a slot 900 wide"""
    c.save(); c.rectangle(90,y,900,h); c.clip(); z=.8333; c.translate(90,y-(1690*z-h)); c.scale(z,z); f(c); c.restore(); c.rectangle(90,y,900,h); stroke(c,INK,14)
def building(c,u,fa,fb,pw=1):
    sky(c,'10163A','35427A'); stars(c,u,70); moon(c,860,190,62); q=random.Random(5)
    for i in range(15): x=-440+i*135; h=q.randint(300,900); c.rectangle(x,1760-h,120,h); fill(c,'1B2348'); [(c.rectangle(x+16+a*32,1790-h+b*60,16,26),fill(c,'FFD777' if pw and q.random()<.4 else '27305C')) for a in range(3) for b in range(int(h/60)-1)]
    c.rectangle(52,300,976,1460); out(c,'8C5A48',10); c.move_to(10,300); c.line_to(200,190); c.line_to(880,190); c.line_to(1070,300); c.close_path(); out(c,'5A3A44',10); c.rectangle(700,110,80,100); out(c,'8C5A48',8)
    c.rectangle(-500,1760,2200,900); fill(c,'232A48'); c.rectangle(-500,1752,2200,14); fill(c,'4A527A')
    slot(c,340,680,fa); slot(c,1060,680,fb)
def dk(c,a=.62): tint(c,'0B1030',a)
def warm(c,a=.2): tint(c,'FF9A3C',a*.35)
def d1(c,u,d):
    k=ez((u-3.3)/1.5); c.save(); zm(c,L(1,1.32,k),540,690)
    building(c,u,lambda c:(room_(c,u,A),famA(c,u,kid='smile' if u<1.4 else 'sad',kf=1 if u<1 else -1),tableA(c)),lambda c:(room_(c,u+3,B),famB(c,u,h=1),diningtable(c,540,GY+20),cups(c,540,GY-136,1+min(5,int(u*1.6)))))
    c.restore(); pill(c,'Same night. Two homes.',ez((u-.2)*4)*(1-ez((u-3)*4)),60,72)
def d2(c,u,d):
    c.save(); zm(c,L(1.17,1.25,ez((u-2.4)/2)),540,1640); room_(c,u+5,A); up=ez((u-.5)/.35)*(1-ez((u-3)/.5)); nod=.08*math.sin(u*9)*(1.9<u<2.6)
    famA(c,u+5,kid='smile' if u<2.5 else 'shame',kf=-1,kh=(L(60,104,up),L(70,-24,up)),khold=(lambda c:draw_(c,.62)) if u<4 or 1 else None,kt=.18*ez((u-2.9)/.4),dt=.2+nod); tableA(c); c.restore()
    bubble(c,'Dad, look!',600,740,(u-.6) if u<2 else 0,-10,64); bubble(c,'Mm-hm.',330,790,(u-2.0) if u<4 else 0,-40,60)
def d3(c,u,d):
    c.save(); hit=2.3; shake(c,u-hit-.5,5); zm(c,1.2,540,1640); room_(c,u+3,B); pre=u<hit; rch=ez((u-1.5)/.6)
    famB(c,u,('smile','smile','smile') if u<1 else ('shock',)*3 if hit<u<hit+.55 else ('smile','shock','smile') if pre else ('laugh',)*3,h=u>hit+.6,kh=(L(70,40,rch),L(20,-66,rch)))
    diningtable(c,540,GY+20); cups(c,540,GY-136,5 if u<1.9 else 6,u-hit); c.restore(); bubble(c,'Ha ha ha!',540,740,u-hit-.7,60,68)
def outroom(c,u,fam,q):
    room_(c,u,fam,q<0)
def d4(c,u,d):
    z=1.0; q=u-z; fl=(q<0 and u>.55 and int(u*18)%2); c.save(); 
    def fa(c): room_(c,u,A,q<0 and not fl); famA(c,u,*(('calm','calm','sad') if q<.25 else ('shock','shock','shock')),on=q<1.5,dh=(L(100,96,ez(q/.3)),L(36,-10,ez(q/.3))),dt=.2-.2*ez(q/.3),mt=.2-.2*ez(q/.3)); tableA(c); (q>0 or fl) and dk(c,.6 if q>0 else .35); q>0 and q<1.5 and (glow(c,346,GY-280,230,'8FC4FF',.5),glow(c,734,GY-280,230,'8FC4FF',.5))
    def fb(c): room_(c,u,B,q<0 and not fl); famB(c,u,('laugh',)*3 if q<.1 or q>1.1 else ('shock',)*3,h=q>1.4); diningtable(c,540,GY+20); (q>0 or fl) and dk(c,.6-.32*ez((q-1.1)/.4) if q>0 else .35); q>1.1 and (candle(c,540,GY-136,u),warm(c))
    building(c,u+5,fa,fb,q<0); c.restore(); pill(c,'Power cut!',ez((q-.15)*6)*(1-ez((q-2)*4)),60,84); bubble(c,'No wifi?!',330,470,(q-1.6),-60,60)
def d5(c,u,d):
    c.save(); zm(c,L(1.16,1.22,ez((u-2)/1.5)),540,1600); room_(c,u+9,A,0); li=ez((u-1.3)/.4); bs=back(u-2.3,.5) if u>2.3 else 0; la=u>3.2
    if bs>0: bunnyshadow(c,540,960,bs*.92,u)
    famA(c,u,'sad' if u<1.5 else 'shock' if u<2.9 else 'smile' if not la else 'laugh','sad' if u<1.7 else 'shock' if u<3 else 'laugh','smile' if u<2.6 else 'laugh',0,dh=(L(100,70,ez((u-2.6)/.4)),L(36,84,ez((u-2.6)/.4))),mh=(L(100,70,ez((u-2.8)/.4)),L(36,84,ez((u-2.8)/.4))),dt=.2-.32*ez((u-1.6)/.4),mt=.2-.32*ez((u-1.7)/.4),kh=(L(70,54,li),L(70,-86-8*math.sin(u*9)*(bs>0),ez((u-2)/.3))),kl=(-50,L(80,-70,ez((u-2)/.3))),dp=u<3.0,mp=u<3.2)
    diningtable(c,540,GY+20); dk(c,.62-.42*li); 
    if bs>0: glow(c,540,960,330*bs,'FFE9AE',.4)
    if u>1.3: candle(c,540,GY-136,u); warm(c)
    c.restore(); pill(c,'Silence...',ez((u-.2)*4)*(1-ez((u-1.2)*4))); bubble(c,'Ha ha!',250,900,u-3.35,-30,58)
def d6(c,u,d):
    k=ez((u-1.0)/.7); cu=1.25<u<3.4; c.save(); zm(c,L(1.12,1.3,k),400,1480); room_(c,u+15,A,0); diningtable(c,540,GY-6); candle(c,690,GY-162,u); hug=ez((u-3.9)/.5); up=ez((u-.4)/.5)*(1-ez((u-3.5)/.3))
    fig(c,'nora',L(830,640,ez((u-3.7)/.6)),GY-20*ez((u-3.7)/.3),S,-1,L(100,200,ez((u-3.7)/.4)),(L(104,-34,ez((u-3.7)/.4)),0),(L(148,34,ez((u-3.7)/.4)),0),(L(52,120,hug),L(96,120,hug)),(L(70,126,hug),L(84,90,hug)),.03+.2*hug,.05,'smile' if u<1 else 'shame' if u<3.9 else 'kind',u,.2)
    fig(c,'tim',L(540,455,hug),GY-30+20*hug,1.12,-1,190,lh=(L(-60,70,hug),L(70,30,hug)),rh=(L(60,90,hug),L(70,40,hug)),tilt=0,mood='smile' if u<3.9 else 'kind',t=u,look=.1)
    sit(c,'adam',250,1,u,'smile' if u<.9 else 'shock' if u<2.2 else 'shame' if u<3.9 else 'kind',(L(L(70,104,up),150,hug),L(L(84,-6,up),30,hug)),.1*(1-hug),(lambda c:draw_(c,.62)) if .55<u<3.6 else None,lh=(L(52,130,hug),L(96,70,hug)))
    dk(c,.2); glow(c,600,GY-250,480,'FFCB6B',.35); warm(c); c.restore()
    e=back(u-1.4,.45)*(1-ez((u-3.2)/.35)) if u>1.4 else 0
    if e>.02: tint(c,'0B1030',.45*min(1,e)); c.save(); c.translate(540,800); c.rotate(-.05); c.scale(e,e); draw_(c,2.9); c.restore()
    if u>4.2: [heart(c,430+50*math.sin(u*2+i*2),1000-140*((u*.6+i/3)%1),1.3,1-((u*.6+i/3)%1)) for i in range(3)]
def d7(c,u,d):
    on=u>.9; b=lambda c:None; bz=1.6<u<3.2
    def fa(c):
        room_(c,u,A,on); m='laugh' if u>.2 else 'smile'; w=14*math.sin(u*7)
        fig(c,'tim',540,GY-30-14*abs(math.sin(u*6)),1.12,1,190,lh=(-80,-50),rh=(84,-60),mood=m,t=u,look=.1); sit(c,'adam',250,1,u,m,(120,10+w),-.06,lh=(70,30)); sit(c,'nora',830,-1,u+1,m,(116,20-w),-.05)
        diningtable(c,540,GY+20); cups(c,540,GY-136,6)
        X=408+(6*math.sin(u*60) if bz else 0); rr(c,X-56,1170,112,16,4) ; out(c,'8A5230',6); rr(c,X-40,1116,80,54,6); out(c,'C98A4E',6); c.save(); c.translate(X-14,1120); c.rotate(-.1); c.scale(.7,.7); phone(c,bz); c.restore(); c.save(); c.translate(X+16,1120); c.rotate(.12); c.scale(.7,.7); phone(c,bz); c.restore()
        c.save(); c.translate(420,1010); c.restore()
        if not on: dk(c,.3); candle(c,680,GY-136,u); warm(c)
    def fb(c): room_(c,u+3,B,on); famB(c,u+2,h=1); diningtable(c,540,GY+20); cups(c,540,GY-136,6); not on and (dk(c,.3),candle(c,680,GY-136,u),warm(c))
    c.save(); zm(c,L(1.22,.74,ez((u-.4)/2.4)),540,L(760,1900,ez((u-.4)/2.4))); building(c,u+20,fa,fb,on); c.restore(); c.identity_matrix()
    c.save(); c.translate(0,-70); moral(c,u-3.2,'Look up.','They are right there.'); c.restore()
SH=[(4.9,d1),(4.8,d2),(4.4,d3),(4.6,d4),(5.2,d5),(5.6,d6),(7.4,d7)]
def audio(T,s):
    m=Fx(T); D=[CH_('D3 A3 D4 F#4'),CH_('G2 D3 B3 D4'),CH_('A2 E3 C#4 E4'),CH_('D3 A3 D4 F#4')]; mn=[CH_('B2 F#3 B3 D4'),CH_('G2 D3 G3 B3')]; g=lambda m,t,f,v:m.pluck(t,f,v,1.3); W=(0,2,3)
    play(m,g,.1,s[1],D,.36,W,.18,6); play(m,g,s[1]+.1,s[2],mn,.44,W,.15,6); play(m,g,s[2]+.1,s[2]+2.3,D,.24,W,.18,6); play(m,g,s[2]+3,s[3]+.6,D,.24,W,.18,6)
    m.pad(s[3]+1.1,s[4]+1.6,[73.4,110],.035); play(m,bell,s[4]+1.4,s[5]+1.2,[CH_('D5 F#5 A5'),CH_('B4 D5 G5')],.36,(0,1,2),.07,6); play(m,g,s[4]+2.4,s[5]+1.1,D,.36,W,.12,6)
    m.pad(s[5]+1.2,s[6]+.3,[98,146.8,196,246.9],.04); play(m,keys,s[5]+1.5,s[6],[CH_('G3 B3 D4 F#4'),CH_('A3 C#4 E4 A4')],.55,(3,2,1),.1,6); play(m,g,s[6]+.1,T-1.3,D,.3,W,.19,6); play(m,bell,s[6]+1,T-1.5,[CH_('D5 F#5 A5'),CH_('B4 D5 G5'),CH_('C#5 E5 A5')],.6,(0,2,1),.05,3); m.pad(s[6]+.4,T-.1,[73.4,146.8,220],.03)
    [m.pop(.3+i*.62,420+50*i,.12) for i in range(6)]; m.laugh(2,6,300,.1); [m.pop(1+i*.9,900,.03) for i in range(4)]
    m.noise(s[1]+.5,.25,1500,7000,.05); m.pop(s[1]+.65,480,.16); m.pop(s[1]+2.05,190,.18); m.rise(s[1]+2.9,.8,420,230,.06)
    m.pop(s[2]+1.95,600,.18); [m.noise(s[2]+2.4+i*.09,.07,900,5000,.13) for i in range(7)]; m.laugh(s[2]+2.95,8,320,.2); m.laugh(s[2]+3.1,7,240,.14)
    [m.noise(s[3]+.55+i*.12,.06,100,400,.12) for i in range(4)]; m.thud(s[3]+1); m.rise(s[3]+1,.7,500,60,.14); m.noise(s[3]+2.05,.3,1500,8000,.06); m.laugh(s[3]+2.6,6,300,.13); m.rise(s[3]+2.5,.35,500,250,.09)
    crickets(m,s[3]+1.2,s[4]+2.4); m.laugh(s[4]+.7,5,260,.04); m.noise(s[4]+1.3,.3,1500,8000,.07); m.chime(s[4]+2.35); m.laugh(s[4]+3.3,8,230,.16); m.laugh(s[4]+3.6,7,370,.13)
    m.noise(s[5]+.5,.25,1500,7000,.06); m.rise(s[5]+1.35,.5,300,180,.09); m.heart(s[5]+2); m.heart(s[5]+2.9); m.chime(s[5]+4.1)
    m.pop(s[6]+.9,500,.2); m.rise(s[6]+.85,.3,200,600,.06); m.buzz(s[6]+1.65,.4); m.buzz(s[6]+2.4,.4); m.laugh(s[6]+1.2,7,320,.13); m.laugh(s[6]+3,7,240,.1); m.chime(s[6]+3.9); return m.out()
if __name__=='__main__': main(SH,audio,'stick-dinner.mp4')
