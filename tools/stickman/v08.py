from things import *
F=Film('k-bridge.mp4'); RM='FFE6B0'; GR=('ada','bron','lio','sude','noa'); E=1500
def m(c,w,u,x,y,s=1.1,**k): return act(c,'man',w,u,x,y,s,rim=RM,wind=k.pop('wind',.4),**k)
def kneel(c,u,x,y,s=1.25,w='kipn',mood='cry',f=1,**k): m(c,w,u,x,y,s,face=f,hip=92,lf=(-70,0),rf=(46,0),lean=k.pop('lean',.22),pose=k.pop('pose',((60,-40),(84,-56))),mood=mood,**k)
def br(c,u,st=0,draw=None,sag=90,sw=6,gone=(),mm='noon',lx=-500,rx=1600,cut=0,tl=0): sw=sw*math.sin(u*2.2); canyon(c,u,st,mm,lx,rx); ropebridge(c,u,lx,rx,sag,sw,gone,tl,cut); draw and draw(lambda x:deck(x,sag,sw,tl)); ropebridge(c,u,lx,rx,sag,sw,gone,tl,cut,1)
@F.shot(4.2,z=(1.15,1.35),at=(540,1420),cap=[("He couldn't move.",.2,2.0),('And the storm was coming.',2.2,4.1)])
def _(c,u,d): br(c,u,.30+.05*u,lambda D:kneel(c,u,540+2*math.sin(u*40),D(540)),sw=14,gone=(18,19)); fl=ein(u-.3,1.6); c.save(); c.translate(700,1560+900*fl); c.rotate(3*fl); rr(c,-25,-10,50,26,5); out(c,'A8704A',7); c.restore(); sandblow(c,u,.4)
@F.shot(4.8,z=(1.0,1.08),at=(700,1400),cap=[('Ten minutes earlier',.1,1.8)],say=[("Last bridge.|Then we're safe.",640,620,2.0,4.6,110,76)])
def _(c,u,d): canyon(c,u,.06+.02*u,'noon',820,1900); ropebridge(c,u,820,1700); ropebridge(c,u,820,1700,front=1); [m(c,w,u,[(0,x-260),(2.2,x)],E+20+12*(i%2),1.1,mood=mo,face=1,pose='stand') for i,(w,x,mo) in enumerate((('kip',130,'worry'),('sude',300,'smile'),('bron',450,'smile'),('lio',600,'smile')))]; m(c,'ada',u,760,E+40,1.15,face=-1,pose=[(0,'stand'),(1.8,((-50,120),(-100,-60)))],mood='brave'); c.move_to(0,0)
@F.shot(4.6,z=(1.05,1.15),at=(420,1420),say=[('Are you okay?',650,620,.4,2.0,60,76),('Me? Fine.|Totally fine.',330,600,2.3,4.4,-40,76)])
def _(c,u,d): canyon(c,u,.12,'noon',760,1900); ropebridge(c,u,760,1700); ropebridge(c,u,760,1700,front=1); m(c,'noa',u,600,E+50,1.3,face=-1,pose='hold',mood='worry'); m(c,'kip',u,330+3*math.sin(u*44),E+40,1.25,face=1,pose=[(0,'hold'),(2.2,'hips')],mood=[(0,'worry'),(2.2,'shock'),(2.7,'joy')]); m(c,'bron',u,[(0,820),(4.6,1300)],lambda:0 if 0 else deck(900),1.1,face=1) if 0 else None
@F.shot(4.4,z=(1.0,1.3),at=(540,900),cap=[('Then he looked down.',.3,3.9)])
def _(c,u,d):
    sky(c,'B5664A','5A2E4A'); [(c.move_to(540+q*(140+120*i),-100),c.line_to(540+q*(300+130*i),2100),c.line_to(540+q*1400,2100),c.line_to(540+q*1400,-100),c.close_path(),fill(c,mix('5A2E4A','D98A60',i/5))) for i in range(1,6) for q in(-1,1)]; c.move_to(470,-100); c.curve_to(620,500,430,1100,560,2100); stroke(c,'5FB4D8',60); [(c.move_to(470+30*math.sin(u*3+i),200*i+(u*80)%200),c.line_to(520+30*math.sin(u*3+i),200*i+(u*80)%200),c.set_source_rgba(1,1,1,.5),c.set_line_width(6),c.stroke()) for i in range(10)]
    [(rr(c,120,1180+i*170,840,120,10),out(c,('A8704A','B57C52','9A6440')[i%3],12)) for i in range(5)]; [(c.save(),c.translate(x,1380+10*math.sin(u*30)),c.rotate(a),rr(c,-62,-150,124,260,60),out(c,'F0C04A',12),c.restore()) for x,a in((430,-.06),(650,.06))]; sub(c,"Then he looked down.",u,.4,3.9) if 0 else None
@F.shot(4.4,z=(1.05,1.2),at=(540,1420),shk=(1.0,),cap=[('Crack.',1.05,2.2)])
def _(c,u,d): br(c,u,.16,lambda D:(m(c,'kip',u,540,D(540)+4,1.25,face=1,pose='stand',mood='worry',lf=(-36,0),rf=(30,0)) if u<1.0 else m(c,'kipn',u,520,D(540)+4+70*math.exp(-3*(u-1))*abs(math.sin((u-1)*5)),1.25,face=1,pose=((-100,-60),(110,-70)),mood='shock',lf=(-50,0),rf=(44,90*min(1,(u-1)*4)))),gone=() if u<1 else (18,)); v=u-1.0; v>0 and (c.save(),c.translate(620+80*v,1200+120*v+500*v*v),c.rotate(v*4),hat_(c,'3F8FC9'),c.restore(),c.save(),c.translate(570,1560+700*v*v),c.rotate(v*3),rr(c,-25,-10,50,26,5),out(c,'A8704A',7),c.restore())
def hat_(c,col): ell(c,0,0,96,20); out(c,col,8); c.move_to(-50,-4); c.curve_to(-46,-70,46,-70,50,-4); c.close_path(); out(c,col,8)
@F.shot(4.6,z=(1.0,1.06),at=(700,1420),cap=[('The others had already|made it across.',.3,4.3)])
def _(c,u,d): br(c,u,.2,lambda D:kneel(c,u,170,D(170),1.0),lx=-700,rx=640); [m(c,w,u+i,x,E+16+30*(i%2),1.1,face=f,pose=p,mood='joy') for i,(w,x,f,p) in enumerate((('ada',740,1,'clap'),('bron',880,-1,'cheer'),('lio',1000,-1,'cheer'),('sude',820,1,'up')))]
@F.shot(5.4,z=(1.05,1.14),at=(700,1400),cap=[('Everyone had advice.',3.9,5.3)],say=[('Just walk!',330,420,.2,5.3,200,66),("Don't look down!",700,540,1.0,5.3,60,66),("It's easy!",480,670,1.8,5.3,260,66)])
def _(c,u,d): br(c,u,.24,None,lx=-700,rx=420); [m(c,w,u+i,x,E+16+34*(i%2),1.2,face=-1,pose=p,mood='talk') for i,(w,x,p) in enumerate((('bron',540,'point'),('ada',700,'cheer'),('lio',860,'point'),('sude',990,'cheer')))]
@F.shot(4.6,z=(1.25,1.4),at=(540,1420),cap=[('None of it helped.',.5,4.2)])
def _(c,u,d): br(c,u,.36+.02*u,lambda D:kneel(c,u,540+3*math.sin(u*42),D(540),1.3,pose=((-60,-50),(70,-56)),mood='cry',lean=.3),sw=16,gone=(18,)); sandblow(c,u,.4)
@F.shot(4.8,z=(1.05,1.18),at=(620,1440),say=[("We can't wait.",760,600,.3,2.0,60,74),("He doesn't need advice.",400,830,2.5,4.7,-20,70)])
def _(c,u,d): br(c,u,.3,None,lx=-700,rx=300); m(c,'bron',u,860,E+16,1.2,face=1,pose='point',mood='worry'); m(c,'ada',u,1000,E+30,1.15,face=-1,mood='worry'); m(c,'noa',u,[(0,620),(2.2,620),(3.0,500)],E+60,1.45,face=-1,pose=[(0,'hold'),(2.3,'hips')],mood=[(0,'worry'),(2.0,'brave')]); u>1.7 and (c.save(),c.translate(690,E+20+40*ein(u-1.7,.3)),rr(c,-50,-80,100,90,20),out(c,'8A5A3E',8),c.restore())
@F.shot(4.6,z=(1.1,1.2),at=(600,1420),cap=[('He needs company.',.3,3.0)])
def _(c,u,d): br(c,u,.40,lambda D:(kneel(c,u,300,D(300),1.15),m(c,'noa',u,[(0,1000),(4.2,520)],D(560)+4,1.3,face=-1,pose=((90,-20),(100,-30)),mood=[(0,'worry'),(2,'brave')],wind=.7)),sw=16,gone=(18,)); sandblow(c,u,.5)
@F.shot(6.4,z=(1.3,1.45),at=(520,1450),say=[("I'm scared too.",700,700,.3,2.0,20,76),('Then why come back?',380,620,2.3,4.0,-20,70),("It's half as heavy|with two.",660,660,4.2,6.3,40,70)])
def _(c,u,d): br(c,u,.46,lambda D:(kneel(c,u,410,D(410),1.2,mood=[(0,'cry'),(2.2,'sad'),(5,'tender')],pose=[(0,((60,-40),(84,-56))),(4.6,((40,60),(104,40)))],lean=[(0,.22),(4,.05)]),kneel(c,u,640,D(640),1.35,'noa',[(0,'worry'),(4,'tender')],-1,pose=((60,-40),(104,40)),lean=.05)),sw=12,gone=(18,)); sandblow(c,u,.5)
@F.shot(4.4,z=(1.1,1.2),at=(540,1420),shk=(1.5,1.8))
def _(c,u,d): k=ez((u-1.5)/.25); br(c,u,.55,lambda D:(m(c,'kipn',u,440,D(440)+4,1.2,face=1,pose=[(0,((40,60),(104,40))),(1.5,'up')],mood=[(0,'brave'),(1.5,'shock')],lean=-.2*k,wind=.8),m(c,'noa',u,650,D(650)+4,1.3,face=-1 if u<.5 else 1,pose=[(0,'hold'),(1.5,'up')],mood=[(0,'brave'),(1.5,'shock')],lean=.2*k,wind=.8)),sw=16,gone=(18,23,25) if k>.5 else (18,),cut=u>1.5,tl=.7*k); v=u-1.5; v>0 and [(c.move_to(q*900+540,1330),c.curve_to(540+q*(500+300*v),1400+300*v,540+q*(700+200*v),1700,540+q*(800+300*v),2000),stroke(c,INK,18),c.move_to(q*900+540,1330),c.curve_to(540+q*(500+300*v),1400+300*v,540+q*(700+200*v),1700,540+q*(800+300*v),2000),stroke(c,'DDB472',10)) for q in(-1,1)]; sandblow(c,u,.6); u>1.7 and (c.save(),c.translate(540,520),c.scale(back(u-1.7,.3),back(u-1.7,.3)),text(c,'SNAP!',190,0,-200,'FFD24A',1,900,ltr=True),c.restore())
CH_X=((170,'kipn'),(330,'noa'),(510,'ada'),(690,'lio'),(860,'sude'),(1040,'bron'))
def chain(c,u,D,x0=0,sp=0,mood='strain',n=6):
    for i,(x,w) in enumerate(CH_X[:n]): X=x*.9+40+x0+sp*u; m(c,w,u+i*.2,X,D(X)+4,1.12 if w!='noa' else 1.25,face=1,pose=((-104,24),(104,24)),mood=mood,wind=.9,lean=.10,lf=(26*math.sin(u*5+i),0),rf=(-26*math.sin(u*5+i),0))
@F.shot(5.0,z=(1.0,1.1),at=(600,1400),cap=[('This time, nobody shouted.',.3,2.4),('They came back.',2.6,4.8)])
def _(c,u,d):
    def dr(D):
        m(c,'kipn',u,170,D(170)+4,1.12,pose=((-60,-40),(104,24)),mood='worry'); m(c,'noa',u,330,D(330)+4,1.25,pose=((-90,24),(104,0)),mood='brave')
        for i,(x,w) in enumerate(CH_X[2:]): t0=.4+.5*i; X=L(1500,x*.9+40,ez((u-t0)/1.5)); m(c,w,u+i,X,D(X)+4,1.12,face=-1,pose=((-104,24),(104,24)) if u>t0+1.4 else 'run',mood='brave',wind=.8,**(stride(u,12,40) if u<t0+1.5 else {}))
    br(c,u,.62,dr,sw=14,gone=(3,),cut=1,tl=.3); sandblow(c,u,.6)
@F.shot(5.2,z=(1.05,1.16),at=(540,1400),cap=[('One step. Then one more.',.5,4.8)],shk=(2.6,))
def _(c,u,d): br(c,u,.8,lambda D:chain(c,u,D,-60,26),sw=18,gone=(4,9) if u<2.6 else (4,5,6,9),cut=1,tl=.3); sandblow(c,u,.9,110); tint(c,'B87A48',.20)
@F.shot(4.4,z=(1.0,1.1),at=(640,1400),shk=(1.3,))
def _(c,u,d):
    f=ein(u-1.2,1.8); canyon(c,u,.9,'noon',-900,330); c.save(); c.translate(330,1500); c.rotate(-1.35*f); c.translate(-330,-1500); ropebridge(c,u,-700,330,20,0,(2,5,9)); c.restore(); j=eout(u-.5,.6); [m(c,w,u+i,x,E+40+26*(i%2),1.1,face=-1 if i else 1,pose='reach',mood='joy' if u>1.6 else 'strain') for i,(w,x) in enumerate((('noa',600),('ada',760),('bron',920),('lio',1030)))]; m(c,'kipn',u,L(230,470,j),E+30-190*math.sin(math.pi*j)*(j<1),1.15,pose='reach',mood='shock' if u<1.5 else 'joy',lf=(-60,-20*(j<1)),rf=(50,-30*(j<1))); sandblow(c,u,.7); tint(c,'B87A48',.12)
@F.shot(6.2,z=(1.05,1.18),at=(540,1450),say=[('You lost your hat.',360,620,.4,2.2,-40,72),('Take mine.',640,760,2.6,4.6,60,80)])
def _(c,u,d):
    canyon(c,u,0,'night',-900,-400); c.rectangle(-500,1500,2100,1200); out(c,'5A3A4A',8); glow(c,540,1560,900,'FF9A4A',.55+.06*math.sin(u*9)); [bar(c,480+q*30,1640,600-q*30,1610,18,'6B4530') for q in(-1,1)]; 
    for r,cc in((1,'F0803A'),(.6,'FFD27A')): c.move_to(540-60*r,1620); c.curve_to(540-90*r,1520,530+14*math.sin(u*9),1480,540+8*math.sin(u*7),1620-210*r); c.curve_to(560,1500,540+92*r,1530,540+60*r,1620); c.close_path(); out(c,cc,6)
    g=u>3.2; m(c,'bron',u,120,1590,1.05,face=1,sit=1,pose='knees',mood='joy',wind=0); m(c,'kipnoa' if g else 'kipn',u,310,1640,1.15,face=1,sit=1,pose='knees',mood=[(0,'sad'),(3.2,'shock'),(4.0,'joy')],wind=0); m(c,'noa' if not g else 'noan',u,[(0,760),(2.4,760),(3.1,560)] if u<3.2 else 560,1690,1.3,face=-1,pose=[(0,'hold'),(2.5,'up'),(3.3,'clap')],mood='joy',wind=0); m(c,'ada',u,960,1620,1.1,face=-1,sit=1,pose='knees',mood='tender',wind=0)
CAST['noan']=dict(CAST['noa'],top='buns',hair='5A2A3A')
@F.shot(6.8,z=(1.0,1.1),at=(520,1420),end=(2.5,"Don't shout from the other side.",'Go back for them.'))
def _(c,u,d): br(c,u,0,lambda D:(m(c,'kipnoa',u,[(0,680),(6.8,820)],D(750)+4,1.2,face=1,pose=((-110,24),(70,30)),mood='joy',wind=.2),m(c,'juno',u,[(0,480),(6.8,620)],D(550)+4,1.25,face=1,pose=((-50,110),(110,10)),mood=[(0,'worry'),(3,'smile')],wind=.2),m(c,'noan',u,[(0,250),(6.8,390)],D(320)+4,1.25,face=1,pose='cheer',mood='joy',wind=.2)),mm='dusk',lx=-200,rx=1500,sw=4); flock(c,300+u*60,620,1.1,u,6)
def music(T,s):
    B=Band(T,'D','dor',.3); S=B.S; gt=S.inst(25,vol=100,pan=44,rev=60); gt2=S.inst(24,vol=92,pan=80,rev=60); vc=S.inst(42,vol=104,pan=70,rev=70); st=S.inst(49,vol=94,pan=50,rev=80); hn=S.inst(60,vol=100,pan=38,rev=80); tk=S.inst(116,vol=110,rev=50); fl=S.inst(75,vol=86,pan=74,rev=85); pi=S.inst(0,vol=96,pan=58,rev=75); wd=S.inst(115,vol=90,pan=60,rev=40)
    S.wind(0,s[1],.07,420); B.sec(.05,s[1],[1,7],b=.27,bb=8,arp=(vc,(0,1,2,1),.5,86,2),pad=(st,58),bass=(tk,(0,None,0,0),86))
    R='1:2 3 4|5:3 4|3:2 1 7b|1:4'; B.sec(s[1]+.05,s[3],[1,4,7,1],bb=4,b=.3,arp=(gt,(0,2,1,3,2,1,2,1),.5,74,3),lead=(fl,R,82,5),bass=(vc,(0,None),70),drum='soft'); wd.n(s[2]+2.3,'C5 G5',.1,60)
    th=s[3]; st.n(th+.2,'D3 Eb3 A3',3.9,60); pi.seq(th+.4,'A5:2 Eb5:2 D5:2 A4:4',.36,52); S.wind(th,s[5],.06,500); [wd.n(s[4]+t,'C4',.1,70) for t in(.2,.55,.8)]; S.thump(s[4]+1.0,.5,180); tk.n(s[4]+1.0,'D2',.5,110); st.n(s[4]+1.05,'G#4 D5',1.5,84); fl.seq(s[4]+1.3,'D6 C6 A5 G5 F5 D5 C5 A4',.28,64)
    B.sec(s[5]+.05,s[6],[1,4],bb=4,b=.3,arp=(gt,(0,2,1,3,2,1,2,1),.5,70,3),lead=(fl,R,76,5)); B.sec(s[6]+.05,s[7],[1,2,1,2],bb=4,b=.34,arp=(gt2,(0,2,1,2),.5,72,4),bass=(vc,(0,0,2,0),84)); [wd.n(s[6]+t,'E5 B5',.1,74) for t in(.2,1.0,1.8)]
    S.wind(s[7],s[16],.06,460); vc.seq(s[7]+.2,'D3:3 C3:1 A2:4 F2:3 A2:3',.34,86); pi.seq(s[7]+.4,'F5:2 E5:2 D5:4',.34,46); B.sec(s[8]+2.0,s[9],[6,7],bb=4,b=.34,arp=(pi,(0,1,2,3),.5,54),pad=(st,44))
    B.sec(s[9]+.05,s[11],[1,4,6,7],bb=6,b=.4,arp=(gt2,(0,1,2,3,2,1),1,70,3),pad=(st,50),lead=(vc,'5:3 4:3|4:3 3:2 1|6:3 5:3|7:6',86,3))
    B.sec(s[11]+.05,s[11]+1.45,[6],bb=4,b=.34,arp=(pi,(0,1,2,3),.5,54),pad=(st,50)); S.thump(s[11]+1.5,.6,200); S.boom(s[11]+1.5,.5); st.n(s[11]+1.55,'D4 G#4 D5',2.7,100); B.sec(s[11]+1.6,s[12],[1],bb=12,b=.24,arp=(vc,(0,1,2,1),.5,92,2),bass=(tk,(0,None,0,0,0,None),96))
    B.sec(s[12]+.05,s[15],[1,4,6,7,1,4,6,5],bb=6,b=.27,arp=(vc,(0,1,2,1),.5,92,2),lead=(hn,'1:2 3 5:3|4:3 6:3|8:3 6 5 4|7:6|8:2 7 5:3|6:3 8:3|10:3 8:3|9:6',104,4),pad=(st,70),bass=(tk,(0,None,0),92),grow=.4); S.boom(s[14]+1.3,.5); S.rumble(s[14]+1.4,2.4,.35)
    B.sec(s[15]+.1,s[16],[1,6,3,7],key='F',mode='maj',bb=4,b=.38,arp=(gt2,(0,1,2,3,2,1,2,1),.5,68,3),lead=(fl,'5:2 3|6:2 5|3 2 1:2|2:4',70,5)); B.sec(s[16]+.05,T-1.8,[1,5,6,4],key='F',mode='maj',bb=4,b=.3,arp=(gt,(0,2,1,3,2,1,2,1),.5,76,3),pad=(st,68),lead=(hn,'5:2 8:2|7:2 9:2|8:3 10|6:2 8:2',92,4),bass=(vc,(0,),80),drum='soft'); B.key='F'; B.mode='maj'; B.end(T-1.8,gt,3,80,1.7); st.n(T-1.8,'F3 A3 C4 F4',1.7,66); return S.out()
F.music=music
if __name__=='__main__': F.go()
