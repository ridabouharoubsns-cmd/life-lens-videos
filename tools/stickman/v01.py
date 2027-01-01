from things import *
F=Film('k-alarms.mp4')
def topbed(c,u,ring=1,mood='calm',win=('3E4A8C','F6A57A'),arm=None,tx='6:00',lift=0): bedroom(c,u,'BDB4E0','7A5E6E',win,'6C5BB0'); sbed(c,500,1700,760); lie(c,'dex',200,1700,1.0,u,mood,bl='8A6BD0',arm=arm,lift=lift); smalltable(c,985,1700,170); clock_(c,975,1560,.95,tx,ring,u)
def botbed(c,u,ring=1,win=('3E4A8C','F6A57A'),empty=0,tx='6:00'): bedroom(c,u,'F2D9B0','9A6B42',win,'D9823B',0); sbed(c,500,1700,760,'8A5A3E'); (None if empty else lie(c,'walt',200,1700,1.0,u,'calm',bl='D98A5A')); smalltable(c,985,1700,170); clock_(c,975,1560,.95,tx,ring,u)
def zz(c,x,y,u,n=3): [text(c,'z',int(54+22*i),x+46*i+10*math.sin(u*2+i),y-76*i-14*math.sin(u*2),'FFFFFF',.9*(.5+.5*math.sin(u*2-i)),900,ltr=True) for i in range(n)]
@F.shot(4.0,z=(1,1),cap=[('Same street. Same alarm.',.0,3.7,850,76)])
def _(c,u,d):
    r=u>.9; panel(c,0,960,lambda c:topbed(c,u,r),900); panel(c,960,1920,lambda c:botbed(c,u,r),900); splitbar(c,960); (not r) and (zz(c,330,420,u),zz(c,330,1380,u+1))
@F.shot(4.2,z=(1,1),cap=[('One tiny difference.',1.6,3.9,850,76)])
def _(c,u,d):
    hit=ez((u-.35)/.3); panel(c,0,960,lambda c:topbed(c,u,u<.65,'hot' if .2<u<1.2 else 'calm',arm=(L(6,-30,hit),L(128,290,0))),900)
    def b(c):
        botbed(c,u,u<.5,empty=1); k=ez((u-.5)/.5); act(c,'fig','walt',u,[(0,300),(2.2,300),(3.9,900)],1700,1.15,pose=[(0,'up'),(1.2,'low'),(2.1,'stand')],mood=[(0,'hot'),(1.6,'smile')],sit=[(0,1),(1.9,1),(2.0,0)] if u>1.9 else 1,lean=[(0,0),(1.0,.25),(2.0,0)])
    panel(c,960,1920,b,900); splitbar(c,960); u>.8 and zz(c,330,420,u); bub(c,'Five more minutes...',520,150,u,.7,3.2,-190,62)
@F.shot(4.6,z=(1.05,1.15),at=(560,1350),cap=[('Day 1: one lamp post.',.3,4.3)])
def _(c,u,d): lane(c,u,'dawn',0,1,620,720); front(c,130,'D9823B',1-ez((u-.4)/.5)); act(c,'fig','walt',u,[(0,150),(2.6,640)],1590,1.15,pose=[(0,'stand'),(2.7,'knees')],mood=[(0,'smile'),(2.7,'hot')],lean=[(0,0),(2.7,.28)],face=1); u>3 and [puff(c,760,1120,u-3-i*.5,5,'FFFFFF',.6) for i in range(3)]
@F.shot(4.9,z=(1.0,1.06),at=(540,1100),say=[("That's it? One lamp post?",560,330,.5,2.5,120),('Tomorrow, two.',330,770,2.8,4.7,-60)])
def _(c,u,d):
    lane(c,u+4,'dawn',0,1,2000,3000); rr(c,560,430,470,1060,10); out(c,'B9A6DA',10); rr(c,640,560,300,330,12); out(c,'FFDF9A',12); c.save(); c.rectangle(646,566,288,318); c.clip(); act(c,'fig','dex',u,800,1190,1.15,face=-1,pose=[(0,'phone'),(.5,'point')],mood=[(0,'smile'),(.6,'laugh'),(2.8,'smile')]); c.restore(); rr(c,620,884,340,30,8); out(c,'F4EFE6',8)
    act(c,'fig','walt',u,250,1610,1.2,face=1,pose=[(0,'knees'),(1.4,'hips'),(2.8,'wave')],mood=[(0,'hot'),(1.5,'smile'),(2.8,'laugh')],lean=[(0,.2),(1.4,0)],look=.3,tilt=-.12)
@F.shot(5.4,z=(1,1))
def _(c,u,d):
    i=min(2,int(u/1.8)); v=u-i*1.8; day=(2,10,30)[i]; n=(2,10,30)[i]; panel(c,0,960,lambda c:topbed(c,u+i*3,v<.5,'calm',win=(('3E4A8C','F6A57A'),('8FC4F0','FFF0C0'),('5AB0E8','EAF7E4'))[i],tx=('6:45','7:10','7:30')[i]),900); zz(c,330,420,u)
    def b(c): sx=620*(n-1)+v*(190+130*i); lane(c,u,('dawn','gold','day')[i],sx,1); act(c,'fig','walt',u,480,1590,1.25,pose=[(0,'run')],mood='hot' if i==0 else 'smile',lean=.1+.05*i,lf=gait(v*(190+130*i)*1.6,1.2)['lf'],rf=gait(v*(190+130*i)*1.6,1.2)['rf'],face=1)
    panel(c,960,1920,b,880); splitbar(c,960); sub(c,f'Day {day}',u,i*1.8,i*1.8+1.65,900,90)
@F.shot(4.6,z=(1.0,1.1),at=(500,1400),cap=[('Day 47.',.2,1.8),('Nobody would blame him.',2.2,4.4)])
def _(c,u,d):
    bedroom(c,u,'B9A88A','7A5238',('3A465E','7C8A9C'),'B5602B',0); c.save(); c.rectangle(660,860,300,340); c.clip(); c.translate(0,300); rain(c,u*1.3,140); c.restore(); u%2.1<.12 and tint(c,'DDE6FF',.35); sbed(c,260,1640,620,'8A5A3E'); act(c,'fig','walt',u,430,1620,1.25,face=[(0,1)],pose=[(0,'hold'),(1.6,'low'),(3,'low')],mood=[(0,'smile'),(.8,'sad')],sit=1,tilt=[(0,-.1),(1.8,.14)],lean=[(0,0),(1.8,.16)],look=.5); tint(c,'1E2A4A',.22)
@F.shot(5.0,z=(1.06,1.16),at=(600,1350),say=[('Just one lamp post.',560,420,.7,2.9,-80)])
def _(c,u,d):
    lane(c,u+9,'rain',0,1,620,800); front(c,170,'D9823B',1); act(c,'fig','walt',u,[(0,210),(1.6,210),(4.4,760)],1595,1.2,face=1,pose=[(0,'hold'),(.3,((-50,120),(66,-20)))],mood=[(0,'sad'),(.6,'brave'),(3.4,'smile')],lean=[(0,0),(1.6,.12)],hold=lambda c:umbrella(c,'E2574C',ez((u-.2)/.4))); rain(c,u*1.4,170)
@F.shot(4.4,z=(1.04,1.1),at=(600,1350),cap=[('Meanwhile...',.1,1.5)],say=[('Wait! Waaait!',360,480,1.2,3.0,60)])
def _(c,u,d):
    lane(c,u+2,'day',0,0,2000,2500); x=560+ein(u-.9,2.4)*900; rr(c,x-60,1130,860,420,40); out(c,'E2A03A',10); [(rr(c,x+i*190,1180,150,150,14),out(c,'BFE3F2',8)) for i in range(4)]; [(ell(c,x+q,1560,58,58),out(c,'2A2A36',9),ell(c,x+q,1560,22,22),fill(c,'C9CCD6')) for q in(110,640)]; c.rectangle(x-60,1400,860,26); fill(c,'FFF3D6'); [puff(c,x-90,1560,u-1-i*.4,6,'8A8E98',.8) for i in range(4)]
    act(c,'fig','dex',u,[(0,-120),(2.7,430)],1690,1.25,run=1,pose=[(0,'cheer'),(2.8,'knees')],mood=[(0,'shock'),(2.8,'hot')],lean=[(0,.1),(2.8,.3)],face=1)
@F.shot(4.6,z=(1.0,1.1),at=(480,1350),cap=[('Day 200.',.2,2.6)])
def _(c,u,d):
    sky(c,'F2965A','FFE9B0'); glow(c,760,1050,760,'FFE3A0',.9); ell(c,760,1120,110,110); fill(c,'FFF6D0'); hills(c,'B98A6E'); c.rectangle(-300,1330,1700,140); fill(c,'E8A878'); [(ell(c,760+30*math.sin(u*2+i),1350+i*18,150-12*i,5),fill(c,'FFF6D0',.8)) for i in range(7)]; c.rectangle(-300,1460,1700,900); fill(c,'8A9A5A'); c.rectangle(-300,1540,1700,190); fill(c,'E0C090'); [tree(c,(x-u*260)%1700-250,1500,.62,u+x,0,'o',0) for x in(0,620,1180)]
    dog(c,250+20*math.sin(u),1700,.8,1,'stand',run=u*16+1,t=u,mouth=1); act(c,'fig','walt',u,520,1650,1.3,pose='run',mood='laugh',lean=.14,lf=gait(u*620,1.3)['lf'],rf=gait(u*620,1.3)['rf'],face=1); [(c.move_to(x,y),c.curve_to(x+12,y-16,x+18,y-10,x+24,y),c.curve_to(x+30,y-10,x+36,y-16,x+48,y),stroke(c,'6B4A4A',5)) for x,y in(((u*50+i*120)%1200-60,700+40*math.sin(i*3)) for i in range(4))]
def stairs(c,u):
    sky(c,'DCE6EA','F4EEE0'); c.move_to(-300,1900)
    for i in range(9): c.line_to(-200+i*170,1900-i*110); c.line_to(-200+(i+1)*170,1900-i*110)
    c.line_to(1500,2700); c.line_to(-300,2700); c.close_path(); out(c,'B8A48E',9); c.move_to(-200,1500); c.line_to(1400,465); stroke(c,INK,26); c.move_to(-200,1500); c.line_to(1400,465); stroke(c,'8A5230',14); [bar(c,-200+i*170+85,1900-i*110,-200+i*170+85,1426-i*110,8,'8A5230') for i in range(9)]; rr(c,90,380,330,120,16); out(c,'FFF6E4',8); text(c,'LIFT: BROKEN',44,255,394,'C2452D',1,900,ltr=True)
@F.shot(4.8,z=(1.0,1.08),at=(500,1300),say=[('Morning, Dex!',780,560,1.5,3.1,100),('How... old... is he?',420,640,3.2,4.7,-60)])
def _(c,u,d):
    stairs(c,u); act(c,'fig','dex',u,300,1572,1.1,face=1,pose=[(0,'pull'),(1,'knees')],mood='hot',lean=[(0,.2),(1,.34)],lf=(-60,0),rf=(110,-104)); k=cl(u/3.2); x=L(-160,1150,k); y=1900-(x+200)/170*110+40; act(c,'fig','walt',u,x,y+10,1.1,face=1,pose=((-60,110),(70,104)),mood='laugh' if u>1.4 else 'smile',lean=.1,lf=gait(x+200,1.1)['lf'],rf=gait(x+200,1.1)['rf'],hold=lambda c:bag_(c),hold2=lambda c:bag_(c)) if u<4 else None
def bag_(c): c.move_to(-20,0); c.curve_to(-20,-26,20,-26,20,0); stroke(c,INK,6); rr(c,-40,0,80,90,10); out(c,'D9B07A',7); ell(c,-14,-6,18,16); out(c,'E2574C',5); ell(c,18,-8,14,20); out(c,'6CC25F',5)
@F.shot(4.6,z=(1.0,1.10),at=(600,1450),say=[("He's sixty-four.|What's my excuse?",600,640,.9,4.3,-280,70)])
def _(c,u,d): topbed(c,u,0,'sad',('0E1538','2A3468'),tx='23:40'); tint(c,'0E1538',.34); glow(c,975,1510,300,'FF7A5A',.30)
@F.shot(4.9,z=(1.0,1.08),at=(700,1500),cap=[('Day 365.',.1,1.5)],say=[('Knock knock.',760,1020,2.7,4.7,260,66)])
def _(c,u,d): r=.5<u<2.5; hv=ez((u-1)/.5); topbed(c,u,r,'hot' if u<2.6 else 'shock',arm=(L(6,-30,hv),L(128,290,0)),lift=.30*ez((u-2.7)/.35))
@F.shot(4.8,z=(1.06,1.16),at=(520,1350),say=[('One lamp post?',640,420,1.3,4.5,90,84)])
def _(c,u,d):
    lane(c,u+20,'dawn',0,1,620,1020); front(c,200,'6C5BB0',ez((u-.2)/.35)); act(c,'fig','walt',u,690,1600,1.25,face=-1,pose=[(0,'hips'),(1.2,'give')],mood=[(0,'smile'),(1.2,'laugh')],hold=(lambda c:[shoe_(c,-20+34*i,30+8*i) for i in(0,1)]) if u>1.1 else None); u>.35 and act(c,'fig','dex',u,250,1590,1.15,face=1,pose=[(0,'stand'),(1.6,'chin'),(3.2,'reach')],mood=[(0,'shock'),(1.8,'sad'),(3.2,'smile')],tilt=[(0,0),(1.8,.1)])
def shoe_(c,x,y): c.move_to(x-34,y); c.line_to(x-34,y-34); c.curve_to(x-10,y-30,x+10,y-16,x+36,y-12); c.line_to(x+38,y); c.close_path(); out(c,'F5C83A',6); c.rectangle(x-36,y,76,8); fill(c,'FFFFFF')
@F.shot(5.0,z=(1.04,1.14),at=(600,1350),say=[("I can't... feel... my legs.",430,430,2.3,3.6,60),('Tomorrow, two.',620,430,3.7,4.9,160)])
def _(c,u,d): lane(c,u+22,'dawn',0,1,620,720); act(c,'fig','dex',u,[(0,80),(2.2,500)],1590,1.2,pose=[(0,'stand'),(2.3,'knees')],mood=[(0,'smile'),(2.2,'hot')],lean=[(0,0),(2.3,.3)],face=1); act(c,'fig','walt',u,[(0,330),(2.2,880)],1620,1.2,pose=[(0,'stand'),(2.4,'hips'),(3.7,'wave')],mood=[(0,'smile'),(2.4,'laugh')],face=[(0,1),(2.3,-1)])
@F.shot(6.2,z=(1.0,1.06),at=(540,1400),end=(1.6,'Nobody starts big.','Just start.'))
def _(c,u,d):
    sx=3000+u*330; lane(c,u,'gold',sx,1); [act(c,'fig',w,u,x,y,1.3,pose='run',mood='laugh',lean=.13,lf=gait(u*560+o,1.3)['lf'],rf=gait(u*560+o,1.3)['rf'],face=1) for w,x,y,o in(('dex',330,1600,60),('walt',700,1640,0))]
def music(T,s):
    B=Band(T,'C','maj',.27); S=B.S; mb=S.inst(12,vol=100,pan=50); pz=S.inst(45,vol=92,pan=78); cb=S.inst(32,vol=104,rev=20); cl=S.inst(71,vol=92,pan=74,rev=65); gt=S.inst(24,vol=96,pan=44); st=S.inst(48,vol=84,pan=56,rev=75); pi=S.inst(0,vol=96,pan=60); fl=S.inst(73,vol=90,pan=76,rev=70)
    [S.drum.n(.9+i*.14,76,.06,64) for i in range(22)]; pi.n(.05,'C4 E4',1,50); mb.seq(1.0,'E4:2 C5:2 G4:2 A4:2 E4:2 C5:2 B4:4',.17,70); S.thump(s[1]+.6,.3); cl.seq(s[1]+.8,'G4:3 E4:1 C4:6',.22,64)
    M='5 8 5 6 5:2 3:2|4 6 4 5 4:2 2:2|3 5 3 4 3:2 1:2|2 3 4 2 5:4'; B.sec(s[1]+1.7,s[5],[1,4,1,5],arp=(mb,(0,2,1,2),.5,54,4),bass=(cb,(0,None,2,None),80),lead=(cl,M,70,4),drum='soft')
    B.sec(s[4],s[5],[1,4,2,5],b=.225,bass=(cb,(0,2,3,2),86),arp=(gt,(0,1,2,3),.5,64,4),lead=(mb,'8 9 10 8 12:2 10:2|11 10 9 8 9:2 6:2|9 8 9 11 10:2 8:2|9:2 7:2 5:4',84,4),drum='four')
    S.wind(s[5],s[7],.05,500); B.sec(s[5]+.2,s[7],[6,4,2,5],b=.42,arp=(pi,(0,1,2,3),1,50),pad=(st,44),lead=(cl,'3:3 1|8:2 6:2|4:3 2|7:3 -',64,4)); pi.seq(s[6]+.7,'C5 E5 G5:3',.22,60)
    B.sec(s[7],s[8],[2,5],b=.2,bass=(cb,(0,2,0,2),92),arp=(pz,(0,2,1,3),.5,84,4),drum='four'); cl.seq(s[7]+2.9,'E4 D#4 D4 C#4:4',.26,76)
    B.sec(s[8],s[9],[1,5,6,4],b=.24,arp=(gt,(0,1,2,3,2,1,2,1),.5,66,4),pad=(st,54),bass=(cb,(0,2),80),lead=(fl,'5:2 8:2|7 8 9:2|10:3 8|6:2 8:2',84,5),drum='soft',grow=.3); S.birds(s[8]+.6,50)
    B.sec(s[9],s[10],[1,4,5,1],arp=(pz,(0,2,1,2),.5,78,4),bass=(cb,(0,None,2,None),84),lead=(cl,'1 - 3 - 5 - 3 -|4 - 6 - 8:4|7 5 4 2 5:4|3:2 1:6',74,4)); pi.seq(s[10]+.4,'A3:3 E4:1 F4:4 D4:3 B3:1 E4:6',.33,58); st.n(s[10]+.4,'A2 E3 A3',4,40)
    [S.drum.n(s[11]+.55+i*.14,76,.06,64) for i in range(14)]; [(S.thump(s[11]+t,.30,130)) for t in(2.75,3.0,3.9,4.15)]; st.n(s[11]+3.0,'D4 F4 G4',1.8,46)
    B.sec(s[12],s[14],[1,6,4,5],b=.3,arp=(gt,(0,1,2,3),.5,62,4),pad=(st,50),lead=(cl,M,72,4),bass=(cb,(0,2),72)); S.steps(s[13]+.1,s[13]+2.2,.3,.08)
    B.sec(s[14],T-1.7,[1,5,6,4],b=.24,arp=(gt,(0,1,2,3,2,1,2,1),.5,72,4),pad=(st,66),bass=(cb,(0,2,0,2),88),lead=(fl,'5:2 8:2|7 8 9:2|10:3 8|6:2 8:2',92,5),drum='four'); B.end(T-1.7,pi,3,72,1.6); st.n(T-1.7,'C4 E4 G4 C5',1.6,70); return S.out()
F.music=music
if __name__=='__main__': F.go()
