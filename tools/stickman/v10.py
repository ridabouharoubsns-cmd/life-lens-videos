from things import *
F=Film('k-parking.mp4'); RD=1760
def drv(u,mood='smile',pose=((70,40),(96,36)),**k): return lambda c:act(c,'fig','stu',u,-30,-10,.92,face=1,sit=1,pose=pose,mood=mood,**k)
def table(c,u,mood='smile',pose='wave',w='nina'): act(c,'fig',w,u,420,1500,1.1,face=1,pose=pose,mood=mood); rr(c,500,1240,200,20,8); out(c,'FFFFFF',6); candle(c,600,1244,u)
CR=(('ravi',90,1),('granny',230,1),('pete',360,1),('kit',880,-1),('iris',990,-1))
def crowd(c,u,y=1592,mood='laugh',jump=0,n=5): [act(c,'fig',w,u+i,x,y-(30*abs(math.sin(u*8+i)) if jump else 0),1.02,face=f,pose='up' if jump else ('hold','clap')[i%2],mood=mood) for i,(w,x,f) in enumerate(CR[:n])]
def popcorn(c): c.move_to(-26,-30); c.line_to(26,-30); c.line_to(18,26); c.line_to(-18,26); c.close_path(); out(c,'E2574C',6); [(ell(c,-18+12*i,-36-8*(i%2),10,10),out(c,'FFF3C0',4)) for i in range(4)]
def bin_(c,x,y,a=0): c.save(); c.translate(x,y); c.rotate(a); rr(c,-46,-130,92,130,10); out(c,'5B8A6A',8); rr(c,-56,-150,112,26,10); out(c,'4A7458',7); c.restore()
@F.shot(4.2,z=(1.0,1.08),at=(560,1450),cap=[('Attempt number 19.',.1,4.0)])
def _(c,u,d): cityfront(c,u,'gold',1,lambda c:table(c,u,'laugh','cheer')); crowd(c,u); act(c,'fig','ravi',u,90,1592,1.02,pose='hold',mood='laugh',hold=popcorn); bin_(c,760,RD-20,1.35); minicar(c,560,RD-60+4*math.sin(u*30),1.35,-.30+.03*math.sin(u*26),drv(u,'hot')); [puff(c,360,RD-10,u-.3-i*.6,7,'C8CCD6',.8) for i in range(6)]
@F.shot(4.4,z=(1.05,1.4),at=(550,900),cap=[('Two hours earlier',.1,1.8),('A perfect spot.',2.1,4.2)])
def _(c,u,d): toproad(c); topcar(c,40,850,0,330,190,'5B8FB0'); topcar(c,1060,850,0,330,190,'6FAF7A'); topcar(c,L(-250,560,eout(u,1.8)),1180,0,190,130,'F28BB0',u>1.2); u>2.1 and (c.set_source_rgba(1,.95,.5,.5+.4*math.sin(u*9)),rr(c,232,762,640,180,20),c.set_line_width(12),c.set_dash([30,20]),c.stroke(),c.set_dash([]))
@F.shot(4.4,z=(1.1,1.2),at=(440,1300),say=[('Two seconds!',640,560,1.3,4.0,0,84)])
def _(c,u,d): cityfront(c,u,'day',1,lambda c:table(c,u,'smile','wave')); minicar(c,620,RD,1.3,0,drv(u,'laugh',((70,40),(110,-90+10*math.sin(u*9)))))
def tries(c,v,k):
    """top view; k = which way it goes wrong"""
    topcar(c,40,850,0,330,190,'5B8FB0'); topcar(c,1060,850,0,330,190,'6FAF7A'); q=ez(v/1.1); topcar(c,*[(L(600,420,q),L(1180,860,q),.9*q),(L(620,560,q),L(1180,770,q),-1.57*q),(L(560,760,q),L(1180,610,q),.5*q+3.0*ez((v-.6)/.5)),(L(700,500,q),L(1180,1010,q),-.35*q)][k],190,130,'F28BB0',1); v>1.05 and (c.save(),c.translate(560,1330),c.rotate(-.08),text(c,('CRUNCH','NOPE','HOW?!','SO CLOSE')[k],120,0,-130,'FFD24A',1,900,ltr=True),c.restore())
@F.shot(6.6,z=(1.3,1.3),at=(560,900),cap=[('Try 1',0,1.5),('Try 2',1.65,3.1),('Try 3',3.3,4.8),('Try 4',4.95,6.4)],shk=(1.0,4.3))
def _(c,u,d): i=min(3,int(u/1.65)); toproad(c); tries(c,u-1.65*i,i)
@F.shot(4.8,z=(1.05,1.12),at=(560,1450),say=[('Left! LEFT!',280,560,.3,4.6,-60,80),('No! RIGHT!',760,640,1.2,4.6,90,80)],shk=(3.0,))
def _(c,u,d): cityfront(c,u,'day',1,lambda c:table(c,u,'smile','table')); act(c,'fig','ravi',u,160,1592,1.1,face=1,pose=((-120,-20+30*math.sin(u*9)),(60,80)),mood='shock'); act(c,'fig','granny',u,930,1592,1.1,face=-1,pose=((-120,-20+30*math.sin(u*8)),(60,80)),mood='angry'); k=ein(u-2.6,.45); bin_(c,300-40*k,RD-30,-1.2*ez((u-3.0)/.3)); minicar(c,620-170*k,RD,1.25,.05*math.sin(u*8),drv(u,'hot',tilt=.3*math.sin(u*6)))
@F.shot(4.6,z=(1.0,1.1),at=(560,1400),cap=[('Word got around.',.3,4.2)])
def _(c,u,d): cityfront(c,u,'gold',1,lambda c:table(c,u,'laugh','table')); crowd(c,u); [(c.save(),c.translate(x,1010+(1-back(u-t,.3))*120),c.scale(back(u-t,.3),back(u-t,.3)),bar(c,0,60,0,190,9,'C98A4E'),rr(c,-60,-70,120,130,12),out(c,'FFFFFF',8),text(c,s,110,0,-112,'E2574C',1,900,ltr=True),c.restore()) for x,s,t in((90,'2',1.0),(360,'1',1.4),(960,'3',1.8)) if u>t+.02]; minicar(c,600+60*math.sin(u*2.4),RD,1.25,.12*math.sin(u*2.4+1),drv(u,'hot'))
@F.shot(4.4,z=(1.12,1.2),at=(560,900),say=[('You could fit a bus in here.',470,330,.9,4.2,330,72)])
def _(c,u,d): toproad(c); topcar(c,-60,850,0,330,190,'5B8FB0'); topcar(c,1160,850,0,330,190,'6FAF7A'); topcar(c,600,1170,.25,190,130,'F28BB0'); w=L(0,820,ez((u-.1)/1)); rr(c,120,826,w,44,6); out(c,'F5C83A',6); [(c.move_to(140+i*40,830),c.line_to(140+i*40,850 if i%5 else 866),stroke(c,INK,5)) for i in range(int(w/40))]; act(c,'fig','kit',u,120+w*.97,690,1.0,face=-1,pose='low',mood='laugh',lean=.2)
@F.shot(5.0,z=(1.0,1.06),at=(540,1400),cap=[('So a bus did.',1.9,4.7)])
def _(c,u,d):
    cityfront(c,u,'gold',1,lambda c:table(c,u,'laugh','clap')); crowd(c,u,mood='laugh',jump=u>1.9,n=2); x=L(1700,110,eout(u-.1,1.6)); rr(c,x,1230,860,440,40); out(c,'3FA0D8',10); [(rr(c,x+40+i*170,1290,140,150,14),out(c,'BFE3F2',8)) for i in range(5)]; c.save(); c.rectangle(x+44,1294,132,142); c.clip(); act(c,'fig','granny',u,x+110,1660,1.15,face=-1,pose='hold',mood='laugh' if u>1.7 else 'calm'); c.restore(); [(ell(c,x+q,1690,62,62),out(c,'2A2A36',9),ell(c,x+q,1690,24,24),fill(c,'C9CCD6')) for q in(170,690)]; c.rectangle(x,1500,860,30); fill(c,'FFF3D6'); u>1.6 and minicar(c,980,RD+110,.9,0,drv(u,'shock'))
@F.shot(4.0,z=(1.5,1.62),at=(600,1500),say=[('HOOOONK',640,640,1.1,3.7,0,110)],shk=(1.05,))
def _(c,u,d): cityfront(c,u,'gold',1,lambda c:table(c,u)); minicar(c,600,RD,1.5,0,drv(u,'sad',lean=.15+.42*ein(u-.7,.35),tilt=.3*ez((u-.7)/.35)))
@F.shot(4.8,z=(1.0,1.5),at=(440,1200),cap=[('She was still there.',.4,4.5)])
def _(c,u,d): cityfront(c,u,'night',1,lambda c:table(c,u,'laugh' if u>1.5 else 'smile','cheer' if u>1.5 else 'chin')); minicar(c,880,RD+40,1.1,-.1,drv(u,'sad'))
@F.shot(6.0,z=(1.25,1.4),at=(560,950),cap=[('Then a pigeon|took over.',.3,2.8)])
def _(c,u,d):
    toproad(c); tint(c,'141A40',.30); topcar(c,40,850,0,330,190,'4A7690'); topcar(c,1060,850,0,330,190,'5A9066'); k=ez((u-1.6)/3.9); a=-.55*math.sin(math.pi*cl((u-1.6)/3.9)); topcar(c,L(760,560,k),L(1180,850,ez((u-2.2)/2.8)),a,190,130,'F28BB0',1); px=L(700,360,k); pigeon(c,px-60,L(1230,890,ez((u-2.2)/2.8)),1.3,-1,u,1 if 1.6<u<5.5 else 0); glow(c,560,1000,600,'FFE9A0',.18)
@F.shot(5.0,z=(1.05,1.0),at=(540,1400),shk=(1.5,))
def _(c,u,d): cityfront(c,u,'night',1,lambda c:table(c,u,'shock' if u<1.5 else 'laugh','up')); [firework(c,x,y,u-t,FWC[i],1.1,20,i) for i,(x,y,t) in enumerate(((250,420,1.6),(800,380,2.1),(540,520,2.7),(280,500,3.4),(860,520,3.8)))]; crowd(c,u if u>1.5 else 0,mood='shock' if u<1.5 else 'laugh',jump=u>1.5); minicar(c,600,RD-10,1.3,0,drv(u,'shock' if u<1.7 else 'laugh','table' if u<1.7 else 'up')); pigeon(c,420,RD,1.3,1,u); sub(c,'...',u,.2,1.4) if 0 else None; u>1.55 and (c.save(),c.translate(540,560),c.scale(back(u-1.55,.3),back(u-1.55,.3)),text(c,'PARKED!',190,0,-200,'FFD24A',1,900,ltr=True),c.restore())
@F.shot(4.6,z=(1.05,1.3),at=(760,1300),cap=[('It was 11 PM.',2.0,4.3)])
def _(c,u,d): cityfront(c,u,'night',u<1.7,None); act(c,'fig','stu',u,[(0,-120),(1.6,640)],1592,1.15,face=1,pose=[(0,'stand'),(1.8,'sleep')],mood=[(0,'laugh'),(1.7,'shock'),(2.8,'sad')],hold=flw)
def flw(c): [(c.move_to(0,10),c.line_to(q*16,-50),stroke(c,'3F8E45',7),ell(c,q*18,-58,15,15),out(c,('E2574C','F7A8C0','F5C83A')[q+1],5)) for q in(-1,0,1)]
@F.shot(5.4,z=(1.1,1.2),at=(540,1420),say=[('I ordered to go.',700,560,.8,2.8,40,76),('Best show I have ever seen.',560,560,3.0,5.2,140,68)])
def _(c,u,d): cityfront(c,u,'night',0,None); act(c,'fig','stu',u,350,1610,1.25,face=1,pose=[(0,'sleep'),(3.2,'give')],mood=[(0,'shock'),(1.4,'shame'),(3.2,'laugh')],hold=flw); act(c,'fig','nina',u,[(0,1150),(.8,720)],1610,1.25,face=-1,pose='carry',mood=[(0,'smile'),(2.9,'laugh')],hold=lambda c:[(rr(c,-50,-60-62*i,110,58,8),out(c,'FFF6E4',7),c.rectangle(-50,-40-62*i,110,12),fill(c,'E2574C')) for i in(0,1)])
@F.shot(8.2,z=(1.0,1.0),at=(540,1300),end=(4.4,'Laugh at yourself.',"It's free. Parking isn't."))
def _(c,u,d):
    c.save(); k=ez((u-2.0)/1.0); zm(c,L(1.35,1.0,k),L(100,560,k),1450); cityfront(c,u,'night',0,None); bar(c,960,1600,960,1010,14,'8A94A4'); ell(c,960,950,96,96); out(c,'E2574C',9); ell(c,960,950,70,70); fill(c,'3F6FC0'); c.save(); c.translate(960,950); c.rotate(.78); rr(c,-78,-13,156,26,4); fill(c,'E2574C'); c.restore(); rr(c,830,1060,250,70,10); out(c,'FFFFFF',7); text(c,'NO PARKING',38,955,1058,'C2452D',1,900,ltr=True)
    minicar(c,520,RD,1.35); [act(c,'fig',w,u,x,RD-130,1.05,face=f,sit=1,pose='hold',mood=[(0,'laugh'),(3.0,'shock'),(4.6,'laugh')],look=[(0,.2),(2.9,.9)] if f>0 else -.2,hold=lambda c:(rr(c,-30,-36,70,40,6),out(c,'FFF6E4',6))) for w,x,f in(('stu',430,1),('nina',600,-1))]; pigeon(c,250,RD,1.3,1,u,0); c.restore()
def music(T,s):
    B=Band(T,'F','maj',.2); S=B.S; tb=S.inst(58,vol=104,pan=44,rev=40); pz=S.inst(45,vol=96,pan=72); cl=S.inst(71,vol=98,pan=66,rev=50); pi=S.inst(3,vol=100,pan=56,rev=35); cb=S.inst(32,vol=110,rev=10); ac=S.inst(21,vol=88,pan=82,rev=45); gl=S.inst(9,vol=80,pan=84); st=S.inst(48,vol=88,pan=50,rev=70)
    R='8 5 6 5|3 5 1 -|2 4 6 4|5 7 9 -'; V=dict(bass=(cb,(0,2),96),stab=(pi,(1,3),70,4)); B.sec(.05,s[1],[1,1,2,5],lead=(cl,R,88,4),drum='four',**V); S.thump(.3,.4,110)
    J=dict(bb=4,b=.34); B.sec(s[1]+.1,s[3],[1,6,2,5],lead=(ac,'5:2 8 7|6:3 5|4:2 6 5|7:4',72,4),bass=(cb,(0,2),76),stab=(pz,(1,3),62,4),**J); gl.seq(s[1]+2.1,'C6 E6 G6 C7',.09,76)
    B.sec(s[3]+.05,s[4],[1,1,4,5],lead=(cl,R,90,4),drum='four',**V); [(tb.seq(s[3]+1.1+1.65*i,'F3 E3 Eb3:2',.13,92)) for i in range(4)]; B.sec(s[4]+.05,s[4]+3.0,[1,4],lead=(pz,'1 3 5 3|4 6 8 6',86,4),drum='four',**V); S.thump(s[4]+3.0,.5,150); tb.seq(s[4]+3.3,'C3 B2 Bb2 A2:3',.26,96)
    B.sec(s[5]+.05,s[6],[1,6,2,5],lead=(ac,R,82,4),drum='soft',**V); [pi.n(s[5]+t,'C6',.1,80) for t in(1.0,1.4,1.8)]; B.sec(s[6]+.05,s[7],[4,5],lead=(pz,'4 - 6 -|5 - 7 -',80,4),bass=(cb,(0,None),70),**J); tb.n(s[7]+.2,'F2 C3',1.5,84); S.rumble(s[7]+.1,1.6,.25); B.sec(s[7]+1.9,s[8],[1,4,5,1],lead=(cl,R,92,4),drum='four',pad=(st,54),**V)
    pz.seq(s[8]+.2,'E4 D#4 D4',.2,70); [tb.n(s[8]+1.1,x,2.4,90) for x in('F3','Gb3')]; B.sec(s[9]+.05,s[10],[6,2,5,1],lead=(cl,'3:2 1:2|6:2 4:2|5:2 7:2|8:4',66,4),arp=(pi,(0,1,2,1),1,46),bass=(cb,(0,),60),**J)
    B.sec(s[10]+.1,s[11],[1,1,4,4,5,5],bb=3,b=.33,lead=(pz,'1 2 3|3 2 1|4 5 6|6 5 4|5 6 7|7 7# 8',76,4),bass=(cb,(0,),66)); [S.drum.n(s[10]+2.4+i*.075,38,.05,16+i*.6) for i in range(66)]; S.drum.n(s[11]+1.5,49,1,90); st.n(s[11]+1.5,'F3 A3 C4 F4',.5,96); B.sec(s[11]+1.5,s[12],[1,4,5,1],lead=(tb,'8:2 5:2|6 8 6:2|7 9 7:2|8:4',100,3),drum='four',pad=(st,62),**V)
    B.sec(s[12]+.05,s[12]+1.7,[1,5],lead=(cl,R,80,4),**V); cl.seq(s[12]+1.9,'C5 B4 Bb4 A4:4',.32,72); B.sec(s[13]+.05,s[14]+2.9,[1,6,4,5],lead=(ac,'5:2 8 7|6:3 5|4:2 6 5|7:4',80,4),arp=(pi,(0,1,2,1),1,52),pad=(st,44),bass=(cb,(0,2),76),**J); tb.seq(s[14]+3.05,'C4 B3 Bb3 A3:3',.24,96); B.sec(s[14]+4.3,T-1.3,[1,4,5,1],lead=(cl,R,90,4),drum='four',pad=(st,46),**V); pi.n(T-1.2,'F3 A3 C4 F4',.3,90); pi.n(T-.8,'F2 F3',.6,96); return S.out()
F.music=music
if __name__=='__main__': F.go()
