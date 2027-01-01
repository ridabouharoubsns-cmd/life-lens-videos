from stick import *; from tube import firework,nycity,clockface,FWC,show; from clean import Song
S=1.0; G=GY+20
def mini(f,z,ox,oy): return lambda c:(c.scale(z,z),c.translate(-ox,-oy),f(c))
def party(who,bg,t,fw=0):
    def f(c): sky(c,*bg); [(ell(c,(i*173)%1080,300+(i*97)%700,9,9),fill(c,FWC[i%6])) for i in range(26)]; c.rectangle(-100,1560,1400,500); fill(c,mix(bg[0],'000000',.35)); [fig(c,w,170+i*240,1620-24*abs(math.sin(t*6+i)),1.0,1 if i%2 else -1,lh=(-104,-70),rh=(108,-70+16*math.sin(t*8+i)),mood='laugh',t=t+i) for i,w in enumerate(who)]
    return f
def fwk(t,hot): 
    def f(c): nycity(c,t,59,.9,1,11 if hot<0 else 12); hot>=0 and show(c,hot+.1,14,.3,int(3),300,900,1.25)
    return f
def street_(c,t): sky(c,'18204A','4A4A86'); c.rectangle(-300,1100,1700,1200); fill(c,'5A6284'); c.rectangle(-300,1500,1700,900); fill(c,'444B6C'); rr(c,80,760,280,760,10); out(c,'2F8F83',10); rr(c,120,820,200,300,10); out(c,'FFDF9A',8); glow(c,820,860,420,'FFD98A',.5)
LOW=('HAPPY','NEW YEAR,','DAD!')
def sign(c,s=1): c.save(); c.scale(s,s); bar(c,0,120,0,-40,13,'C98A4E'); rr(c,-180,-330,360,300,18); out(c,'FFFDF4',8); [text(c,w,z,0,-345+84*i+(8 if i==2 else 0),cc,1,900,ltr=True) for i,(w,z,cc) in enumerate((('HAPPY',78,'E2574C'),('NEW YEAR,',66,'3F6FC0'),('DAD!',92,'E2574C')))]; c.restore()
def family(c,u,y=1560,s=1.0):
    b=18*abs(math.sin(u*6)); fig(c,'omi',190,y,s,1,lh=(-60,90),rh=(104,-66+14*math.sin(u*7)),mood='laugh',t=u); fig(c,'wife',880,y+6,s,-1,lh=(-60,90),rh=(106,-72-14*math.sin(u*7)),mood='laugh',t=u+1); fig(c,'lou',540,y+50-b,s*1.16,1,lh=(-30,-40),rh=(30,-40),mood='laugh',t=u+2); c.save(); c.translate(540,y-250-b); sign(c,1.05); c.restore()
def doorcam(u,ppl): return lambda c:(street_(c,u),ppl and family(c,u),fall(c,u,('FFFFFF',),26,120,9))
def control(c,t,hot=-1,ppl=0,n=None,dim=0):
    """the room: six screens on the wall, desk in front"""
    sky(c,'141A30','2C3658'); c.rectangle(-300,1440,1700,1000); fill(c,'1E2540'); [(c.rectangle(-300,1440+i*90,1700,5),fill(c,'000000',.2)) for i in range(6)]; glow(c,560,820,820,'6A8AE0',.30)
    F_=[(party(('nora','leo','vic'),('5A2A6A','C85A7A'),t),'PARIS'),(fwk(t,hot),'NEW YORK'),(party(('dara','kai','marla'),('1F5A6A','4FB0A0'),t+3),'RIO'),(party(('sam','zoe','gus'),('6A3A1E','E09A4A'),t+5),'LAGOS'),(party(('jun','iris','theo'),('3A2A6A','7A6AD0'),t+7),'TOKYO'),(doorcam(t,ppl),'FRONT DOOR')]
    for i,(f,l) in enumerate(F_): x=60+330*(i%3); y=560+300*(i//3); screen(c,x,y,300,250,mini(f,.30,40,900 if i not in(1,5) else (300 if i==1 else 860)),l)
def desk(c): bar(c,640,G+6,640,G-150,18,'3A4468'); bar(c,1120,G+6,1120,G-150,18,'3A4468'); rr(c,560,G-186,640,38,10); out(c,'55628C',8)
def chair_(c,x): bar(c,x,G-10,x,G-110,16,'3A4468'); bar(c,x-60,G,x+60,G,13,'3A4468'); rr(c,x-76,G-136,150,32,12); out(c,'7A3B4A',8); rr(c,x-104,G-360,36,240,16); out(c,'7A3B4A',8)
def ben(c,u,**k): chair_(c,330); fig(c,'ben',322,G-4,S,1,hip=132,lf=(70,0),rf=(112,0),t=u,**k)
def mug(c): rr(c,-18,-40,36,44,7); out(c,'F4F4F0',6); [(c.move_to(-6+i*12,-48),c.curve_to(-14+i*12,-62,2+i*12,-70,-6+i*12,-84),c.set_source_rgba(1,1,1,.5),c.set_line_width(5),c.stroke()) for i in(0,1)]
def d1(c,u,d):
    c.save(); zm(c,L(1.0,1.1,ez(u/d)),480,1240); control(c,u); ben(c,u,lh=(20,100),rh=(112,58-50*ez((u-1.6)/.4)*(1-ez((u-3.2)/.4))),mood='smile' if u<3.3 else 'calm',look=.5,tilt=-.12,hold=mug); desk(c); cupcake(c,760,G-186,1.0,u); c.save(); c.translate(980,G-186); rr(c,-70,-92,140,92,12); out(c,'1A2034',7); text(c,'23:58',50,0,-98,'FF7A5A',1,900,ltr=True); c.restore(); c.restore(); pill(c,'Night shift. New Year\'s Eve.',ez((u-.2)*4),200,74)
def d2(c,u,d):
    c.save(); zm(c,L(1.3,1.42,ez(u/d)),470,1330); control(c,u+6); sd=ez((u-2.2)/.5); ben(c,u,lh=(30,90),rh=(104,24),mood='smile' if u<1.6 else 'kind' if u<2.3 else 'sad',look=.3,tilt=.06+.10*sd,hold=lambda c:phone(c)); desk(c); cupcake(c,760,G-186,1.0,u); c.restore()
    bubble(c,'Dad, will you be home tonight?',560,520,(u-.35) if u<2.4 else 0,-60,60); bubble(c,'Not this year, sweetheart.',540,520,u-2.7,-130,64)
def d3(c,u,d):
    n=3-int(u/.9); hot=u-2.7; c.save(); zm(c,L(1.06,1.14,ez(u/2.7)),520,1100); shake(c,hot,6); control(c,u+11,hot); ben(c,u,lh=(20,100),rh=(112,L(30,-50,ez((hot)/.3))),mood='calm' if hot<0 else 'smile' if hot<1.3 else 'sad',look=.5,tilt=-.12+.16*ez((hot-1.3)/.4),hold=mug); desk(c); cupcake(c,760,G-186,1.0,u,hot<1.5)
    c.restore()
    if hot<0: f=(u/.9)%1; c.save(); c.translate(540,360); c.scale(.6+.4*back(f,.35),.6+.4*back(f,.35)); ell(c,0,0,130,130); out(c,'F5C83A',10); text(c,str(n),190,0,-198,'1E2A44',1,900,ltr=True); c.restore()
    else: bubble(c,'Happy New Year... to me.',540,420,hot-.4,-140,72)
def d4(c,u,d):
    z=ez((u-1.3)/.7); c.save()
    if u<1.35: zm(c,L(1.15,1.3,ez(u/1.2)),620,1180); control(c,u+17,9,u>.35); ben(c,u,lh=(20,100),rh=(112,20) if u>.5 else (112,58),mood='sad' if u<.6 else 'shock',look=.6,tilt=-.05,lean=.10*ez((u-.5)/.3)); desk(c); cupcake(c,760,G-186,1.0,u,0); u>.3 and (c.set_source_rgba(*hx('F5C83A'),.5+.5*math.sin(u*16)),rr(c,706,846,328,278,18),c.set_line_width(12),c.stroke()); c.restore(); u>.55 and bubble(c,'Wait... what?',420,520,u-.55,-60,84)
    else: v=u-1.35; c.set_source_rgb(*hx('1A2138')); c.paint(); k=L(.86,1.0,eout(v,.5)); zm(c,k,540,1100); rr(c,-40,150,1160,1700,40); out(c,'20263A',20); c.save(); c.rectangle(10,200,1060,1600); c.clip(); street_(c,u); family(c,u); [firework(c,x,y,v-t0,FWC[i],1.0,20,i) for i,(x,y,t0) in enumerate(((250,480,.2),(800,420,.7),(520,560,1.3),(260,420,2.0),(840,540,2.5)))]; fall(c,u,('FFFFFF',),40,150,9); [(c.rectangle(0,i*14,1080,4),fill(c,'000000',.05)) for i in range(140)]; c.restore(); ell(c,80,262,13,13); fill(c,'FF4A3A',.5+.5*math.sin(u*7)); text(c,'FRONT DOOR  00:01',46,330,216,'FFFFFF',1,800,ltr=True); c.restore()
def night_st(c,t,fw=0): street(c,t,'night'); lamp(c,900,1500); show(c,t+1.5,40,.5,7,260,800,1.0) if fw else None; fall(c,t,('FFFFFF',),44,140,9)
def d5(c,u,d):
    c.save(); zm(c,L(1.05,1.25,ez((u-.9)/1.2)),540,1500); night_st(c,u,1); door(c,120,1500,ez((u-.1)/.25),230,560,'2F8F83'); glow(c,120,1300,360,'FFDF9A',.5*ez(u/.3)); hg=ez((u-1.25)/.35)
    x,w=go(120,410,u-.25,1.0,S); fig(c,'ben',x,G-4,S,1,hip=L(205,150,hg),lf=(L(-34,-70,hg),0),rf=(L(34,50,hg),0),lh=(L(-70,110,hg),L(40,40,hg)),rh=(L(100,118,hg),L(-10,70,hg)),lean=.12+.06*hg,mood='laugh' if u<1.5 else 'kind',t=u,look=.4,**({k:v for k,v in w.items()} if 0 else {})) if u>1.2 else (u>.25 and fig(c,'ben',x,G-4,S,1,lh=(-70,40),rh=(100,-10),lean=.14,mood='laugh',t=u,**w))
    j=eout(u-.5,.75); fig(c,'lou',L(900,560,j),G+10,1.16,-1,lh=(L(-60,70,hg),L(-40,-20,hg)),rh=(L(90,96,hg),L(-60,10,hg)),lean=.14,mood='laugh' if u<1.7 else 'kind',t=u,**(gait(340*j,.9) if j<.96 else {})); w2=ez((u-1.8)/.6); fig(c,'wife',L(1000,735,w2),G-16,S,-1,lh=(-50,100),rh=(L(70,112,w2),L(60,30,w2)),mood='kind',t=u); fig(c,'omi',955,G+24,S,-1,lh=(-50,100),rh=(80,-20+10*math.sin(u*6)),mood='laugh',t=u)
    if u>1.9: [heart(c,520+70*math.sin(u*2+i*2.1),960-190*((u*.5+i/3)%1),1.3,1-((u*.5+i/3)%1)) for i in range(3)]
    c.restore(); bubble(c,'You came!',330,620,(u-1.0) if u<2.5 else 0,-20,92); bubble(c,'We saved you some cake.',560,600,u-2.7,140,72)
def d6(c,u,d):
    c.save(); zm(c,L(1.35,1.06,ez((u-2.6)/1.2)),L(420,540,ez((u-2.6)/1.2)),1400); night_st(c,u+5,1); wv_=18*math.sin(u*8)
    fig(c,'wife',860,G-10,S,-1,lh=(-60,90),rh=(104,-60+wv_),mood='laugh' if u>2.6 else 'smile',t=u+1); fig(c,'omi',1000,G+30,S,-1,lh=(-50,100),rh=(90,-50-wv_),mood='laugh',t=u+2); fig(c,'ben',400,G,S,1,lh=(-60,100),rh=(112,20+8*math.sin(u*4)) if u<2.6 else (112,-64+wv_),mood='smile' if u<.5 else 'laugh' if .5<u<2.3 or u>2.7 else 'kind',t=u,look=-.8); fig(c,'lou',640,G+50-16*abs(math.sin(u*6)),1.16,1,lh=(-100,-60),rh=(100,-64),mood='laugh',t=u); cupcake(c,186,G+40,1.1,u)
    c.restore(); bubble(c,'Working tonight?',470,470,(u-.35) if u<1.6 else 0,-60,88); bubble(c,'This one is for you.',500,470,(u-1.65) if u<3.0 else 0,-80,84); u>3.1 and moral(c,u-3.1,'Thank you for working.','Happy New Year!')
SH=[(4.4,d1),(4.9,d2),(5.3,d3),(4.9,d4),(4.9,d5),(8.2,d6)]
def audio(T,s):
    S=Song(T); ep=S.inst(4,vol=92,pan=58,rev=70); gt=S.inst(24,vol=92,pan=78); cb=S.inst(32,vol=104,pan=60,rev=20); gl=S.inst(9,vol=72,pan=84,rev=80); st=S.inst(48,vol=84,pan=48,rev=75); pi=S.inst(0,vol=100,pan=62); tp=S.inst(56,vol=78,pan=42,rev=70); cl=S.inst(71,vol=88,pan=70,rev=70); D=S.drum; b=.3
    def jazz(t0,t1,ch,v=60):
        i=0; t=t0
        while t<t1-.1: c=ch[(i//4)%len(ch)].split(); cb.n(t,c[0],b*.9,v+24) if i%2==0 else None; i%4 in(1,3) and ep.n(t,' '.join(c[1:]),b*.8,v-6); D.n(t,42,.1,34 if i%2 else 46); i%4==2 and D.n(t,37,.1,44); t+=b; i+=1
    J=['C2 E4 G4 B4','A1 E4 G4 C5','D2 F4 A4 C5','G1 F4 A4 B4']; jazz(.1,s[1],J); cl.seq(.1,'G4:2 C5 E5 D5:2 C5:1 A4 F4:2 A4 C5 B4:2',b,70)
    pi.arp(s[1]+.1,s[2]-.1,['A2 E3 C4 E4','F2 C3 A3 C4','D3 A3 D4 F4','E2 B2 G#3 D4'],.3,(0,1,2,3),4,56); cl.seq(s[1]+.4,'E5:3 C5:1 A4:4 F4:3 A4:1 G#4:4',b,66); [gl.n(s[1]+.36+.09*i,x,.4,60) for i,x in enumerate(('E6','A6'))]; gl.n(s[1]+2.7,'D6',.5,50)
    for i in range(3): D.n(s[2]+i*.9,76,.1,90); st.n(s[2]+i*.9,('C4 E4 G4','D4 F4 A4','E4 G4 C5')[i],.85,58+12*i); cb.n(s[2]+i*.9,('C2','D2','E2')[i],.8,84)
    h=s[2]+2.7; S.bell(h,'C5',96); st.n(h,'C4 E4 G4 C5',1.4,80); D.n(h,49,1,70); [S.thump(h+.3+i*.55,.14,80) for i in range(4)]; cl.seq(h+.5,'E5:2 D5:2 C5:2 A4:3',b,64); pi.n(h+1.4,'F3 A3 C4',1.3,50)
    st.n(s[3]+.1,'F4 A4',.9,50); gl.seq(s[3]+.35,'G5 C6 E6 G6',.1,76); t=s[3]+1.35; C4=['F2 A3 C4 F4','G2 B3 D4 G4','E2 B3 E4 G4','A2 C4 E4 A4','D2 A3 D4 F4','G2 B3 D4 F4']
    g=.24; 
    def up(t0,t1,ch,v):
        i=0; t=t0
        while t<t1-.1: c=ch[(i//8)%len(ch)].split(); i%4==0 and (cb.n(t,c[0],g*3,v+20),D.n(t,36,.1,80)); i%4==2 and D.n(t,38,.1,56); D.n(t,42,.1,40); gt.n(t,c[1:][i%3],g*2,v+6); i%8==0 and st.n(t,' '.join(c[1:]),g*8,v-4); t+=g; i+=1
    up(t,s[4],C4[:3]+C4[3:],66); tp.seq(t,'C5:2 F5:3 E5:1 F5:2 G5:4 D5:2 G5:2',g,72)
    K=['C2 G3 C4 E4','A2 A3 C4 E4','F2 A3 C4 F4','G2 G3 B3 D4']; up(s[4],T-1.3,K,68); tp.seq(s[4]+.1,'E5:3 F5:1 G5:4 E5:2 C5:2 A5:4 G5:2 F5:2 E5:4',g,76); cl.seq(s[4]+2.6,'C5:2 E5:2 D5:4 B4:2 G4:2',g,66); tp.seq(s[5]+.05,'G5:3 E5:1 C5:4 A4:2 C5:2 E5:4 F5:2 A5:2 G5:4 E5:2 G5:2 C6:8',g,80); [S.thump(s[4]+.4+i*.62,.12,85) for i in range(19) if s[4]+.4+i*.62<T-1.5]; S.steps(s[4]+.3,s[4]+1.25,.17,.09); gl.seq(s[5]+3.2,'C6 E6 G6 C7',.1,70); S.bell(s[5]+3.15,'C5',84); D.n(s[5]+3.15,49,1,60); pi.n(T-1.5,'C3 G3 E4 C5',1.4,74)
    return S.out()
if __name__=='__main__': main(SH,audio,'stick-nightshift.mp4')
