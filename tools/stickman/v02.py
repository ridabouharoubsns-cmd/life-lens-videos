from things import *
F=Film('k-door.mp4'); G=1610; RM='BFD0E0'
def hux(c,u,op=1,x=985,**k): act(c,'man','hux',u,x,G+20,1.15,face=-1,pose=k.pop('pose','push'),mood=k.pop('mood','strain'),lean=k.pop('lean',.30),wind=.6,rim=RM,lf=(-90,0),rf=(70,0),**k)
def runin(c,w,u,t0,d=1.3,s=1.05,x0=-120,**k):
    v=u-t0
    if 0<=v<d+.25: q=cl((v-d)/.25); act(c,'man',w,v,[(0,x0),(d,690)],G+14-20*q,s*(1-.12*q),run=1,pose=k.pop('pose','run'),mood=k.pop('mood','worry'),rim=RM,wind=.9,op=1,**k)
@F.shot(4.0,z=(1.25,1.42),at=(1250,1400),cap=[('Who is still out there?',.1,3.8)])
def _(c,u,d): shelter(c,u,1,.5,200); debris(c,u,16); hux(c,u,tilt=.06*math.sin(u*9)); windlines(c,u); u%1.9<.10 and tint(c,'E6EEFF',.4)
@F.shot(4.4,z=(1,1.08),at=(400,1400),cap=[('Ten minutes earlier',.1,1.7)],say=[('Storm! Run!',420,640,1.9,4.2,-60,90)])
def _(c,u,d):
    sky(c,'3A4658','9AA88A'); [(ell(c,(i*260+u*90)%1700-300,330+70*math.sin(i*2),300,90),fill(c,'2A3242',.5)) for i in range(7)]; twister(c,850-40*u,1440,u,.42+.05*u); [house2(c,x,1500,230,h,cc,'7A4A44',1,1) for x,h,cc in((90,250,'C9A884'),(380,210,'A9B59A'),(980,260,'B8A0A8'))]; c.rectangle(-400,1500,1900,1200); fill(c,'5E7A4E'); c.rectangle(-400,1580,1900,120); fill(c,'B8A484'); gust(c,u*2,.5)
    for i,(w,x) in enumerate((('cora',900),('ivo',720),('juno',560),('abel',400))): act(c,'man',w,u+i*.1,[(0,x),(4.4,x-620 if i else x-560)],G+50+12*(i%2),1.1,run=1,pose='run' if i!=3 else 'cheer',mood='shock' if i==3 else 'worry',face=-1,rim=RM,wind=.5)
    debris(c,u,8)
@F.shot(4.8,z=(1.1,1.2),at=(1300,1400),say=[('In! In! In!',800,700,.3,1.8,170,88),('Seven... eight... nine...',690,700,2.2,4.6,260,70)])
def _(c,u,d): shelter(c,u+4,1,.6,220); [runin(c,w,u,t) for w,t in(('abel',-.5),('cora',.5),('ivo',1.5),('juno',2.5),('dane',3.3))]; hux(c,u); debris(c,u,10); windlines(c,u,.25)
@F.shot(4.9,z=(1.12,1.2),at=(1250,1420),say=[("I'm too slow. Go without me.",420,660,.5,2.3,-60,62),('Take my arm.',690,700,2.5,4.5,240,80)])
def _(c,u,d):
    shelter(c,u+9,1,.68,200); act(c,'man','gran',u,[(0,120),(1.6,360),(3.0,500),(4.6,690)],G+20,1.1,lean=.16,pose=[(0,'hold'),(2.9,'reach')],mood=[(0,'sad'),(2.9,'joy')],rim=RM,wind=.8,hold=lambda c:basket_cat(c,u)); hux(c,u,pose=[(0,'push'),(2.4,((150,-16),(150,16)))],lean=[(0,.3),(2.5,.42)],mood=[(0,'strain'),(2.5,'brave')]); debris(c,u,12); windlines(c,u,.3)
def basket_cat(c,u): c.move_to(-34,8); c.curve_to(-34,-30,34,-30,34,8); stroke(c,INK,7); rr(c,-44,8,88,54,14); out(c,'C98A4E',7); ell(c,4,0,26,22); out(c,'5A5A66',6); [(c.move_to(4+q*20,-12),c.line_to(4+q*24,-34),c.line_to(4+q*6,-20),c.close_path(),out(c,'5A5A66',5)) for q in(-1,1)]; [(ell(c,4+q*9,-2,4,5),fill(c,'FFE680')) for q in(-1,1)]
@F.shot(4.6,z=(1.12,1.24),at=(1100,1420),say=[('My teddy!',340,760,.3,1.7,-40,84)])
def _(c,u,d):
    shelter(c,u+14,1,.8,160); k=ez((u-1.5)/.5); f=ez((u-2.2)/.5); tx=300-60*u; c.save(); c.translate(tx,G-10-40*abs(math.sin(u*6))); c.rotate(-u*3); teddy(c); c.restore(); px=L(L(640,420,ez(u/1.2)),560,ez((u-2.6)/.9)); lift=90*k*(1-ez((u-2.9)/.6))
    if u<1.5: act(c,'man','pem',u,px,G+20,1.15,face=-1,run=1,pose='reach',mood='shock',lean=.2,rim=RM,wind=.3,**stride(u,11,44))
    else: c.save(); c.translate(px,G+20-lift); c.rotate(-.5*k*(1-ez((u-2.9)/.6))); act(c,'man','pem',u,0,0,1.15,face=1,pose=((150,-20),(150,-6)),mood='shock',rim=RM,wind=.8,shadow=0,lf=(-60,-10),rf=(-20,-20)); c.restore()
    hux(c,u,x=L(985,900,k),pose=[(0,'push'),(1.3,((120,10),(170,10)))],mood=[(0,'strain'),(1.2,'shock'),(2.4,'strain')],lean=[(0,.3),(1.4,.48)]); debris(c,u,16); windlines(c,u,.35)
def teddy(c): [(ell(c,x,y,r,r),out(c,'B5793F',5)) for x,y,r in((-16,22,10),(16,22,10),(-24,0,9),(24,0,9),(0,6,22),(-15,-38,9),(15,-38,9),(0,-26,21))]; [(ell(c,q*7,-29,3,3),fill(c,INK)) for q in(-1,1)]; ell(c,0,-20,5,4); fill(c,INK)
@F.shot(4.2,z=(1.45,1.55),at=(1050,1420),say=[("Get inside. I've got it.",620,690,.5,3.9,160,66)])
def _(c,u,d): shelter(c,u+19,1,.8,140); act(c,'man','pem',u,[(0,560),(1.0,560),(2.2,690)],G+16,1.1,face=[(0,1),(2.2,1)],pose=[(0,'hold'),(1,'stand')],mood=[(0,'cry'),(1.2,'worry')],rim=RM,wind=.6) if u<2.6 else None; hux(c,u,pose=[(0,'push'),(.4,((120,16),(130,70)))],mood=[(0,'strain'),(.4,'tender'),(2.6,'strain')],x=940); debris(c,u,14); windlines(c,u,.3)
@F.shot(4.6,z=(1.5,1.7),at=(780,1390),cap=[('The lock was broken.',.3,2.0),('It only held from outside.',2.3,4.5)])
def _(c,u,d):
    op=1-ez((u-1.0)/.7); shelter(c,u+23,op,.9,60); lk=ein(u-.2,.8); u<1.2 and (c.save(),c.translate(800-20*lk,1390+230*lk),c.rotate(3*lk),ell(c,0,0,15,15),out(c,'E8C25A',6),c.rectangle(-5,0,10,30),out(c,'E8C25A',5),c.restore())
    act(c,'man','hux',u,L(960,705,ez((u-1)/.8)),G+20,1.15,face=-1,pose=[(0,'push'),(1.6,((-110,40),(110,40)))],mood=[(0,'shock'),(1,'strain'),(2.4,'brave')],lean=[(0,.3),(1.6,-.10)],rim=RM,wind=.7,lf=(-70,0),rf=(70,0)); debris(c,u,14); windlines(c,u,.35)
@F.shot(4.2,z=(1.0,1.08),at=(540,1300),say=[('We made it!',540,520,.5,2.3,-120,86)])
def _(c,u,d):
    cellar(c,u); [act(c,'man',w,u,x,y,1.12,face=f,pose=p,mood=m,rim='FFC98A') for w,x,y,f,p,m in(('ivo',190,1640,1,'hug','tender'),('cora',330,1660,-1,'hug','joy'),('dane',900,1640,-1,'hips','smile'),('gran',740,1670,1,'hold','smile'),('abel',560,1690,1,'cheer','joy'),('pem',450,1730,1,'hold','worry'))]; lights(c,[(540,880,900,1)],.55,'120A1A')
@F.shot(5.0,z=(1.25,1.4),at=(480,1480),say=[('...eighteen... nineteen.',520,900,.3,2.5,-60,74),('But we are twenty.',520,900,2.8,4.9,-60,80)])
def _(c,u,d):
    cellar(c,u+5); [act(c,'man',w,u,x,1640,1.12,face=f,mood='smile',rim='FFC98A') for w,x,f in(('ivo',160,1),('gran',860,-1),('dane',1010,-1))]; act(c,'man','pem',u,470,1700,1.5,face=1,pose=[(0,'point'),(.6,'look'),(1.2,'point'),(1.8,'look'),(2.7,'chin')],mood=[(0,'smile'),(2.5,'worry')],rim='FFC98A',look=.5); lights(c,[(480,1300,760,1)],.55,'120A1A')
@F.shot(4.6,z=(1.15,1.3),at=(700,1400),shk=(1.2,2.6),cap=[('And the door kept shaking.',.4,4.3)])
def _(c,u,d): shelter(c,u+30,0,1.15,120); act(c,'man','hux',u,705+14*math.sin(u*2),G+24,1.2,face=-1,pose=((-120,30),(120,30)),mood=[(0,'strain'),(3,'sad')],lean=[(0,-.12),(2.6,-.04)],rim=RM,wind=1,ice=0,lf=(-90+24*ez((u-1.2)/.3),0),rf=(64,0),hip=[150][0]-30*ez((u-2.6)/.6)); debris(c,u*1.3,24); windlines(c,u*1.3,.5,22); rain(c,u*2,90); u%1.4<.1 and tint(c,'E6EEFF',.45)
@F.shot(4.8,z=(1.3,1.5),at=(500,1480),say=[("Who's missing?",700,900,.2,1.5,160,80),('The man at the door.',480,900,1.9,4.6,-30,80)])
def _(c,u,d):
    cellar(c,u+9); [act(c,'man',w,u,x,1640,1.12,face=f,mood=[(0,'smile'),(2.2,'shock')],rim='FFC98A',pose=[(0,'shrug'),(2.2,'head')]) for w,x,f in(('cora',200,1),('ivo',850,-1))]; act(c,'man','pem',u,480,1700,1.5,face=[(0,1),(1.0,-1),(1.7,1)],pose=[(0,'chin'),(1.8,'point')],mood=[(0,'worry'),(1.8,'cry')],rim='FFC98A'); lights(c,[(480,1300,760,1)],.55,'120A1A')
@F.shot(4.6,z=(1.05,1.16),at=(600,1420),say=[('Push!',330,900,.3,1.8,0,100),('All of us! Now!',450,860,2.2,4.3,0,84)])
def _(c,u,d):
    cellar(c,u+14); rr(c,760,1090,330,470,10); out(c,'8A929E',10); op=ez((u-2.9)/1.4); rr(c,790+60*op,1120,270,440,8); out(c,'A8553E',9); op>.05 and (c.rectangle(778,1120,70*op,440),fill(c,'C8DCEA')); p=ez((u-.3)/.4); ws=(('pem',650,1720,1.3),('cora',560,1660,1.12),('abel',450,1670,1.12),('ivo',330,1655,1.12),('gran',230,1700,1.12),('dane',100,1665,1.1))
    for i,(w,x,y,s) in enumerate(ws): n=0 if i==0 else 1.9+.1*i; act(c,'man',w,u,[(0,x-(260 if i else 0)),(n,x-(260 if i else 0)),(n+.5,x)] if i else x,y,s,face=1,pose=[(0,'stand'),(n+.3,((128,0),(140,14)))],mood=[(0,'worry'),(n+.3,'strain')],lean=[(0,0),(n+.3,.30+.04*math.sin(u*9+i))],rim='FFC98A')
    lights(c,[(560,1250,820,1)],.45,'120A1A')
@F.shot(4.9,z=(1.3,1.5),at=(680,1400),shk=(.9,),cap=[('So nineteen people|held on to him.',1.2,4.7)])
def _(c,u,d):
    op=.55*ez((u-.2)/.5); shelter(c,u+40,op,1.2,60); pl=ez((u-1.9)/1.3); x=L(520,700,pl)
    act(c,'man','hux',u,x,G+24-10*pl,1.15*(1-.08*pl),face=-1,pose=[(0,((-120,30),(120,30))),(.5,((-60,-70),(110,-80)))],mood=[(0,'strain'),(.6,'shock'),(1.7,'cry')],lean=[(0,-.1),(.6,.25),(1.9,-.34)],rim=RM,wind=1,hip=130,lf=(-90,0),rf=(44,0))
    k=ez((u-.7)/.5)
    for i,(cc,y) in enumerate((('E8708A',1290),('6CC27A',1340),('F5A742',1470),('E0B04A',1390),('C98BD0',1440))): x1=L(800,x+36+12*(i%2),k); tube(c,[(850,y+20),((850+x1)/2,y+16*math.sin(u*9+i)),(x1,y)],26,cc,'FFC98A'); ST_hand(c,x1,y,math.pi,cc)
    debris(c,u*1.2,20); windlines(c,u*1.2,.5,20)
ST_hand=TU.hand
@F.shot(5.4,z=(1.15,1.32),at=(520,1480),say=[('Twenty.',660,900,2.9,5.2,110,120)])
def _(c,u,d):
    cellar(c,u+21); [act(c,'man',w,u,x,y,1.12,face=f,pose=p,mood=m,rim='FFC98A') for w,x,y,f,p,m in(('ivo',150,1640,1,'hold','tender'),('abel',930,1650,-1,'hold','joy'),('cora',800,1640,-1,'clap','joy'))]
    act(c,'man','hux',u,470,1700,1.15,face=1,sit=1,pose=[(0,'sleep'),(3.1,((70,60),(110,40)))],mood=[(0,'peace'),(1.5,'shock'),(3.0,'cry')],rim='FFC98A',body=blanket('E8A04A',1.1),look=.5); act(c,'man','gran',u,300,1690,1.12,face=1,pose='reach',mood='tender',rim='FFC98A'); act(c,'man','pem',u,[(0,800),(1.2,680)],1730,1.4,face=-1,pose=[(0,'stand'),(2.8,'give'),(3.6,'hug')],mood=[(0,'smile'),(2.8,'joy')],rim='FFC98A'); lights(c,[(520,1250,820,1)],.45,'120A1A')
@F.shot(6.6,z=(1.0,1.1),at=(640,1400),say=[('After you.',830,760,.5,2.3,60,90)],end=(2.4,'Always count the one','who holds the door.'))
def _(c,u,d):
    shelter(c,u,1,0,cols=('6A9AD8','FFE2B0')); glow(c,250,1100,700,'FFE9B0',.9); [act(c,'man',w,u,x,y,1.05,face=f,pose=p,mood='joy',rim='FFE9B0') for w,x,y,f,p in(('ivo',120,1650,1,'cheer'),('cora',270,1680,1,'clap'),('abel',1010,1690,-1,'push'))]; act(c,'man','hux',u,[(0,690),(.9,690),(2.6,500)],G+50,1.15,face=-1,mood=[(0,'shock'),(1,'cry'),(2.2,'joy')],pose=[(0,'heart_'),(2.6,'stand')],rim='FFE9B0'); act(c,'man','pem',u,[(0,860),(1.2,860),(2.7,690)],G+90,1.25,face=-1,pose=[(0,'point'),(1.3,'reach')],mood='joy',rim='FFE9B0')
def music(T,s):
    B=Band(T,'D','min',.34); S=B.S; st=S.inst(49,vol=100,pan=50,rev=85); vc=S.inst(42,vol=105,pan=78,rev=70); pi=S.inst(0,vol=100,pan=60,rev=75); hn=S.inst(60,vol=98,pan=38,rev=80); tk=S.inst(116,vol=110,rev=50); hp=S.inst(46,vol=92,pan=84,rev=80); fl=S.inst(73,vol=86,pan=74,rev=85); bs=S.inst(43,vol=104,pan=54)
    S.wind(0,s[7],.07,480); S.boom(.05,.4); B.sec(.05,s[1],[1,1],b=.25,arp=(vc,(0,1,2,1),.5,92,2),pad=(st,66),bass=(tk,(0,None,0,0),92)); 
    M='1:2 3 5:3 4:2|6:3 5 4:4|3:2 5 7:3 6:2|5:4 #4:4'; B.sec(s[1]+.05,s[5],[1,6,3,5],b=.25,bb=8,mode='harm',arp=(vc,(0,1,2,1),.5,80,2),lead=(hn,M,86,4),bass=(tk,(0,None,0,None,0,None,0,0),88),pad=(st,54),grow=.25)
    st.n(s[4]+1.5,'G#4 D5',1.3,90); S.boom(s[4]+1.5,.35); pi.seq(s[5]+.5,'D4 F4 A4:3',.3,66); st.pad(s[5]+.2,s[6],['D3 F3 A3','Bb2 D3 F3'],2,50)
    S.thump(s[6]+.9,.3,160); S.boom(s[6]+1.7,.5); vc.seq(s[6]+2.2,'D3:2 C3:2 Bb2:4',.3,90)
    B.sec(s[7]+.2,s[8],[4,1],key='F',mode='maj',b=.3,bb=6,arp=(pi,(0,1,2,3,2,1),1,58),pad=(st,46)); [pi.n(s[8]+.3+i*.55,x,.6,62) for i,x in enumerate(('F4','G4','A4','Bb4'))]; st.n(s[8]+2.8,'E3 Bb3',2.1,48)
    S.wind(s[9],s[10],.12,520); B.sec(s[9]+.05,s[10],[1,6],b=.25,bb=8,arp=(vc,(0,1,2,1),.5,96,2),bass=(tk,(0,None,0,0,0,None,0,0),100),pad=(st,72)); [S.boom(s[9]+t,.5) for t in(1.2,2.6)]
    pi.seq(s[10]+.3,'A4:3 G4:1 F4:3 E4:3',.3,54); st.n(s[10]+1.9,'D3 G3 Bb3',2.6,54); vc.n(s[10]+1.9,'G2',2.6,70)
    S.wind(s[11],s[13],.06,480); B.sec(s[11]+.05,s[13],[6,7,1,3,6,7,1,5],b=.24,bb=5,arp=(vc,(0,1,2,1),.5,92,2),lead=(hn,'1:3 2:2|2:3 4:2|3:3 4:2|5:5|6:3 5:2|4:3 5:2|8:5|7:5',98,4),bass=(tk,(0,0,0),98),pad=(st,70),grow=.3)
    t=s[13]; S.boom(t,.3); pi.seq(t+.9,'F4:2 A4:2 C5:4',.3,58); st.pad(t+1.4,s[14],['Bb2 F3 D4','C3 G3 E4'],2,50); pi.n(t+2.9,'F3 C4 A4 F5',2.4,84); hp.seq(t+2.9,'F4 A4 C5 F5 A5',.1,70)
    B.sec(s[14],T-1.8,[1,5,6,4],key='F',mode='maj',b=.28,bb=4,arp=(hp,(0,1,2,3,4,3,2,1),.5,68,3),pad=(st,74),lead=(fl,'5:2 8:2|7 8 9:2|8:3 6|6 5 4:2',92,5),bass=(vc,(0,),84)); S.birds(s[14]+.8,54); B.end(T-1.8,pi,3,70,1.6); [st.n(T-1.8,'F3 A3 C4 F4',1.7,70)]; return S.out()
F.music=music
if __name__=='__main__': F.go()
