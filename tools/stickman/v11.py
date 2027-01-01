from things import *
F=Film('k-piano.mp4','ink'); G=1600
def playing(c,u,x=430,y=G,s=1.8,who='aurel',cover=0,snow_=0,**k):
    stool_(c,x-6,y+4,s*.95); p1,p2=6*math.sin(u*7),6*math.sin(u*5.3+1); act(c,'human',who,u,x,y,s,face=1,sit=1,pose=((78,44+p1),(92,42+p2)),mood=k.pop('mood','calm'),tilt=.06+.05*math.sin(u*1.6),lean=.06+.03*math.sin(u*1.6),wind=k.pop('wind',.5),coatlen=46,**k); upiano(c,x+s*172+20,y+4,s*.98,1,cover,snow_,t=u)
def perched(c,u,x,y,n,s=1.7,sing=1,seed=2,w=230):
    q=random.Random(seed)
    for i in range(n): bx=x+q.uniform(-.5,.5)*w if n>1 else x; bird_(c,bx,y-3*abs(math.sin(u*5+i)),s*(.8+.3*q.random()),-1 if q.random()<.6 else 1,0,u+i,i==0,sing*(math.sin(u*9+i*2)>.3))
def flying(c,u,n,x0,y0,vx,vy,seed=3,s=1.5,sp=420,robin=1):
    q=random.Random(seed)
    for i in range(n): bird_(c,x0+vx*u+q.uniform(-1,1)*sp,y0+vy*u+q.uniform(-1,1)*sp*.6+20*math.sin(u*3+i),s*(.7+.5*q.random()),1 if vx>=0 else -1,1,u+i*.13,robin and i==0)
@F.shot(4.6,z=(1.0,1.12),at=(540,1400),cap=[('Who plays the piano|in an empty field?',.2,4.4)])
def _(c,u,d): snowf(c,u); playing(c,u); 
@F.shot(4.8,z=(1.05,1.14),at=(560,1400),cap=[('Every winter morning,|he came.',.4,4.4)])
def _(c,u,d): snowf(c,u+6,('8A90A8','F0D8C0')); upiano(c,780,G+4,1.76,1,1-ez((u-3.0)/1.2),.8*(1-ez((u-3.0)/1.0)),t=u); stool_(c,440,G+4,1.7); act(c,'human','aurel',u,[(0,-60),(2.8,500)],G+10,1.8,pose=[(0,'hold'),(2.9,((60,0),(128,-60)))],mood='calm',lean=.08,tilt=.1,wind=.7); [(ell(c,-20+70*i,G+16+8*(i%2),18,6),fill(c,'8A98AC',.6)) for i in range(int(cl(u/2.8)*7))]
@F.shot(4.2,z=(1.05,1.25),at=(540,1150))
def _(c,u,d):
    wash(c,'kb',-300,-200,1700,2600,'4A3A30','7A5E4A',73); glow(c,300,500,900,'DCE6F0',.35); 
    for i in range(9): x=-60+i*140; miss=i in(2,6); dn=24*max(0,math.sin(u*4+i*1.7))*(not miss); shape(c,lambda c:rr(c,x,900+dn,134,900,10),'2E2420' if miss else 'EFE8D8',4)
    [shape(c,lambda c:rr(c,-60+i*140+96,900,80,500,8),'23202A',4) for i in(0,1,3,4,5,7)]; shape(c,lambda c:c.rectangle(-300,700,1700,206),'5A4030',6); bighand(c,360+10*math.sin(u*2),1290+22*math.sin(u*4),-1.2,WHO['aurel']['skin'],WHO['aurel']['coat'],.92,1,.35); bighand(c,830-10*math.sin(u*2.2),1330+22*math.sin(u*4+2),-1.75,WHO['aurel']['skin'],WHO['aurel']['coat'],.92,-1,.35)
@F.shot(4.6,z=(1.2,1.4),at=(700,1120),cap=[('One bird stayed|to listen.',.8,4.3)])
def _(c,u,d): snowf(c,u+12); playing(c,u,mood='smile' if u>1.8 else 'calm',look=(.6,-.5)); k=ez(u/1.2); (flying(c,0,1,L(1150,770,k),L(700,G-620,k),0,0,sp=0,s=2.0) if k<1 else perched(c,u,770,G-604,1,2.0))
@F.shot(4.8,z=(1.0,1.08),at=(560,1400),say=[('There goes the crazy old man!',560,640,.5,3.4,-180,62)])
def _(c,u,d): snowf(c,u+18,col='B8C6D4'); playing(c,u,800,1560,1.05); perched(c,u,1000,1560-350,1,1.3); [act(c,'human',w,u,x,1680,1.45,face=1,pose=p,mood='laugh',wind=.4) for w,x,p in(('teo',200,'point'),('teb',360,'hug'))]; k=(u-2.2)/.7; 0<k<1 and (ell(c,L(420,790,k),L(1380,1330,k)-130*math.sin(math.pi*k),16,16),fill(c,'FFFFFF')); u>2.9 and [(ell(c,800+50*math.cos(a)*(u-2.9),1330+50*math.sin(a)*(u-2.9),7,7),fill(c,'FFFFFF',max(0,1-(u-2.9)))) for a in range(7)]
@F.shot(4.4,z=(1.0,1.1),at=(540,1400),cap=[('Nobody asked him why.',.4,4.0)])
def _(c,u,d): snowf(c,u+24,('5A6684','B8B4C4')); playing(c,u,mood='sad'); perched(c,u,770,G-604,1,1.9,0)
def oldroom(c,t): wash(c,'or',-300,-200,1700,1750,'A87A4A','EFD8A0',75); wash(c,'orf',-300,1500,1700,700,'7A5236','B88A5E',76); line(c,[(-300,1500),(1400,1500)],8,'5A3E2A'); c.save(); c.rectangle(130,720,300,420); c.clip(); psky(c,t,'9AC0D0','FBF0D0',8); c.restore(); c.rectangle(130,720,300,420); stroke(c,'6A4A34',20); line(c,[(280,720),(280,1140)],8,'6A4A34'); glow(c,280,900,800,'FFF0C0',.45)
@F.shot(5.4,z=(1.0,1.1),at=(540,1350),cap=[('There used to be a house here.',.3,2.5),('And she used to dance.',2.8,5.1)])
def _(c,u,d): oldroom(c,u); playing(c,u,560,1660,1.75,'aurely',mood='joy',wind=.05); a=math.sin(u*2.4); act(c,'human','mina',u,220+40*a,1700-10*abs(math.sin(u*4.8)),1.75,face=1 if math.cos(u*2.4)>0 else -1,pose=((-90,-40+30*a),(96,-60-30*a)),mood='joy',wind=1.1,lf=(-30,0),rf=(24+30*a,-20*abs(a)),tilt=.1*a); grade(c,'FFC870',.12)
@F.shot(5.0,z=(1.0,1.06),at=(540,1400),cap=[('The flood took the house.',.3,2.4),('The piano stayed.',2.7,4.8)])
def _(c,u,d):
    psky(c,u,'4A5468','8A94A0',2,14); pines_(c,1400,'4A5660',10,360,5,0,.7); k=ez((u-.5)/1.8); c.save(); c.translate(560-500*k,1560+90*k); c.rotate(-.35*k); cottage(c,0,0,1.3,0,u,0); c.restore()
    upiano(c,700,1660,1.3,1,0,t=u); [(c.move_to(-300,2600),[c.line_to(x,1560+50*i+18*math.sin(x*.012+u*3+i*2)) for x in range(-300,1500,20)],c.line_to(1500,2600),c.close_path(),fill(c,cc,.86)) for i,cc in enumerate(('6A7480','58636F','4A5560'))]; rain(c,u*1.2,140); grade(c,'1A2438',.14)
@F.shot(6.0,z=(1.0,1.0),at=(540,1400),cap=[('The second winter: five.',.2,1.9),('The fourth: twenty.',2.2,3.9),('The seventh: too many to count.',4.2,5.9)])
def _(c,u,d): i=min(2,int(u/2)); v=u-2*i; c.save(); zoom_=1.0+.05*v/2; zm(c,zoom_,600,1300); snowf(c,u+30,(('7E8CA4','D4DCE4'),('9A90A8','F4DCC4'),('8AA0B8','F0EEE4'))[i],sn=40); playing(c,u,mood='joy'); perched(c,u,770,G-604,(5,8,10)[i],1.6); i>0 and perched(c,u,860,G+40,(0,9,12)[i],1.5,1,7,500); i==2 and (perched(c,u,240,G+60,12,1.5,1,9,460),flying(c,v,12,300,760,120,-10,sp=520)); c.restore()
@F.shot(4.8,z=(1.0,1.12),at=(540,1400),cap=[("Then one winter,|he didn't come.",.5,4.5)])
def _(c,u,d): snowf(c,u+40,('6A7690','C0C8D4'),sn=110); upiano(c,620,G+4,1.76,1,1,1,t=u*.5); stool_(c,300,G+4,1.7); shape(c,lambda c:(c.move_to(220,G-182),c.curve_to(250,G-230,350,G-230,380,G-182),c.close_path()),'EEF2F6',3); perched(c,u,690,G-660,5,1.7,0); perched(c,u,300,G-216,3,1.6,0,5,110)
def sickroom(c,t,night=0): wash(c,('sr',night),-300,-200,1700,1750,'3E3A40' if night else '7A7068','6E5E54' if night else 'CDBFA8',77); wash(c,('srf',night),-300,1500,1700,700,'2E2624' if night else '5E4A3C','5A4638' if night else '947A60',78); line(c,[(-300,1500),(1400,1500)],8,'3A2C26'); c.save(); c.rectangle(600,700,400,460); c.clip(); psky(c,t,'8A98B0','DCE4EA',6); fall(c,t,('FFFFFF',),40,100,8); c.restore(); c.rectangle(600,700,400,460); stroke(c,'4A3628',22); line(c,[(800,700),(800,1160)],9,'4A3628')
def abed(c,u,eye=1,brow=.6,smile=0,hands=0): 
    hbed(c,'aurel',40,1720,u,eye,brow,smile,-.28); shape(c,lambda c:(c.move_to(250,1420),c.curve_to(400,1370,640,1420,770,1480),c.line_to(776,1610),c.line_to(232,1610),c.close_path()),RED,5)
    for i,x in enumerate((420,520)): q=10*math.sin(u*(7-i)+i)*hands; taper(c,[(300+40*i,1430),(x-60,1400),(x,1404+q)],[26,22,18],'C8CCD6',4); ihand(c,x,1404+q,.2,WHO['aurel']['skin'],2)
@F.shot(4.6,z=(1.0,1.1),at=(440,1400),cap=[('His legs would not|carry him there.',.4,4.3)])
def _(c,u,d): sickroom(c,u); abed(c,u,.8,1); 
@F.shot(5.2,z=(1.0,1.1),at=(560,1400),cap=[('But the birds still waited.',.3,2.6)])
def _(c,u,d): snowf(c,u+48,('6A7690','C0C8D4'),sn=90); upiano(c,700,G+4,1.6,1,1,1,t=u*.5); perched(c,u,760,G-600,7,1.6,0); perched(c,u,560,G+70,8,1.5,0,7,420); act(c,'human','teo',u,[(0,-100),(2.4,230)],1660,1.5,pose=[(0,'hold'),(2.8,'chin')],mood=[(0,'calm'),(2.5,'shock'),(3.8,'sad')],wind=.7)
@F.shot(4.6,z=(1.1,1.3),at=(540,1250),cap=[('He pressed one key.',.4,2.4)])
def _(c,u,d): snowf(c,u+54,sn=60); upiano(c,760,G+4,1.76,1,1-ez((u-.1)/.5),.3,t=u); act(c,'human','teo',u,400,G+14,1.6,face=1,pose=[(0,'hold'),(1.2,((40,90),(126,-2)))],mood=[(0,'worry'),(2,'shock'),(3,'smile')],lean=.08,wind=.5); u>1.5 and [(c.new_sub_path(),c.arc(600,1250,(u-1.5-i*.35)*420,0,2*math.pi),c.set_source_rgba(.98,.94,.84,max(0,.6-(u-1.5-i*.35)*.4)),c.set_line_width(6),c.stroke()) for i in range(3) if u-1.5-i*.35>0]; perched(c,u,830,G-604,5,1.7,0) if u<1.7 else flying(c,u-1.7,16,800,980,-160,-260,sp=260)
@F.shot(4.6,z=(1.0,1.06),at=(540,1200))
def _(c,u,d): psky(c,u,'7E8CA4','F0E0D0',6,34); [(c.move_to(-300,2200),[c.line_to(x,1500+60*i-60*math.sin(x*.004+i*2+u*.3)) for x in range(-300,1500,16)],c.line_to(1500,2200),c.close_path(),fill(c,cc)) for i,cc in enumerate(('B4C2D0','C8D4DE','DCE4EA'))]; cottage(c,800-60*u,1560,.55,1,u); flying(c,u,34,640-20*u,820,60,16,seed=8,sp=470,s=1.9); sub(c,'They knew where he lived.',u,.4,4.2,y=215,style='ink') if 0 else None
@F.shot(5.6,z=(1.0,1.18),at=(620,1200),cap=[('They had learned his song.',1.2,5.0)])
def _(c,u,d): sickroom(c,u+9); k=ez(u/1.6); c.save(); c.rectangle(560,600,500,600); c.clip(); [bird_(c,L(1100+i*60,630+i*44,ez((u-.1*i)/1.4)),1156-(0 if i%2 else 2),1.7,-1,u<.1*i+1.4,u+i,i==0,math.sin(u*9+i*2)>0) for i in range(9)]; c.restore(); abed(c,u,1 if u>1.0 else .4,.8 if u<2 else 0,ez((u-2)/1)); u>1.8 and [note_(c,620-90*((u*.5+i/3)%1)*3,1050-220*((u*.5+i/3)%1)+30*math.sin(i*3+u*2),1-((u*.5+i/3)%1)) for i in range(3)]
def note_(c,x,y,a): ell(c,x,y,13,9); fill(c,'F4E4C0',a); c.move_to(x+12,y); c.line_to(x+12,y-54); c.curve_to(x+20,y-40,x+34,y-40,x+32,y-22); c.set_source_rgba(.96,.89,.75,a); c.set_line_width(5); c.stroke()
@F.shot(5.0,z=(1.15,1.35),at=(480,1280),cap=[('And his hands remembered.',.6,4.6)])
def _(c,u,d): sickroom(c,u+15); abed(c,u,.25,0,1,1); [bird_(c,640+i*44,1156,1.7,-1,0,u+i,i==0,math.sin(u*9+i*2)>0) for i in range(8)]; [note_(c,600-90*((u*.5+i/4)%1)*3,1100-260*((u*.5+i/4)%1),1-((u*.5+i/4)%1)) for i in range(4)]
@F.shot(5.4,z=(1.0,1.08),at=(540,1400),cap=[('The boys who laughed|brought the piano home.',.5,5.0)])
def _(c,u,d): snowf(c,u+60,('8A90A8','F0D8C0'),sn=70); x=L(560,690,u/d); shape(c,lambda c:(c.move_to(x-190,G+30),c.line_to(x+220,G+30),c.curve_to(x+260,G+30,x+270,G,x+260,G-20),c.line_to(x+244,G-20),c.line_to(x-190,G+8),c.close_path()),'6E4E3A',4); upiano(c,x+20,G+10,1.45,1,.5,.0,t=u*2); line(c,[(x+250,G-10),(x+420,G-150)],6,'B89A70'); [act(c,'human',w,u,X,1650,1.5,face=1,pose=p,mood='strain',lean=l,wind=.5,lf=(24*math.sin(u*5+i),0),rf=(-24*math.sin(u*5+i),0)) for i,(w,X,p,l) in enumerate((('teb',x-300,'push',.28),('baki',x-420,'push',.3)))]; act(c,'human','teo',u,x+430,1650,1.5,face=1,pose=((-60,60),(-40,70)),mood='strain',lean=.3,wind=.5,lf=(24*math.sin(u*5),0),rf=(-24*math.sin(u*5),0)) if x<620 else act(c,'human','teo',u,x+400,1650,1.5,face=1,pose=((-60,60),(-40,70)),mood='strain',lean=.3,wind=.5,lf=(24*math.sin(u*5),0),rf=(-24*math.sin(u*5),0)); flying(c,u,10,300,800,60,0,sp=420)
@F.shot(5.6,z=(1.0,1.12),at=(560,1350),cap=[('"Teach me?"',1.4,4.6)])
def _(c,u,d): sickroom(c,u+22); glow(c,800,900,900,'FFF0D0',.35); playing(c,u,400,1700,1.75,mood='joy',wind=.05); act(c,'human','teo',u,[(0,1200),(.9,960)],1720,1.5,face=-1,pose=[(0,'hold'),(1.2,'heart_'),(3.6,((70,30),(110,10+10*math.sin(u*6))))],mood=[(0,'shame' if 0 else 'worry'),(3,'joy')],wind=.05) ; [bird_(c,640+i*52,1156,1.6,-1,0,u+i,i==0,math.sin(u*9+i*2)>0) for i in range(5)]
@F.shot(8.4,z=(1.12,1.0),at=(560,1400),end=(2.9,'Play, even if nobody listens.','Someone is learning the tune.'))
def _(c,u,d): snowf(c,u+70,('7A86A8','F4D8B8'),sn=50); glow(c,300,1000,800,'FFE0B0',.5); cottage(c,520,1610,1.5,1,u); c.save(); c.rectangle(288,1254,150,170); c.clip(); act(c,'human','aurel',u,300,1610,.9,face=1,sit=1,pose='table',mood='joy',wind=0); act(c,'human','teo',u,405,1640,.8,face=-1,pose='table',mood='joy',wind=0); c.restore(); perched(c,u,520,905,1,1.9); [bird_(c,520+q*(40+i*48),890+(40+i*48)*.67,1.6,-q,0,u+i,0,math.sin(u*9+i)>0) for i in range(1,8) for q in(-1,1)]; flying(c,u,9,200,700,120,-300,sp=380,robin=0)
def music(T,s):
    B=Band(T,'E','min',.42); S=B.S; pi=S.inst(0,vol=112,pan=58,rev=95); st=S.inst(49,vol=94,pan=48,rev=90); vc=S.inst(42,vol=102,pan=78,rev=80); fl=S.inst(73,vol=92,pan=74,rev=90); hp=S.inst(46,vol=92,pan=40,rev=85); oc=S.inst(79,vol=78,pan=84,rev=95)
    W='5:2 8|7 5:2|6:2 4|5:3|3:2 5|4 3:2|2:2 3|1:3'; Wl='5:2 8|7 5:2|6:2 4|5:3'; W2='3:2 5|4 3:2|2:2 3|1:3'; C1=[1,3,4,1,6,4,5,1]; K=dict(bb=3,b=.42); A=(pi,(0,2,1),1,46,2)
    def waltz(a_,b_,inst=pi,v=72,oc_=4,low=1,ch=C1,mel=W,**k): B.sec(a_,b_,ch,arp=A if low else None,lead=(inst,mel,v,oc_),**{**K,**k})
    S.wind(0,s[2],.035,360); waltz(.15,s[2],v=74); waltz(s[2]+.05,s[5],v=78); S.thump(s[4]+2.95,.18,200); [oc.n(s[3]+1.3+i*.2,x,.14,54) for i,x in enumerate(('B6','D7','B6'))]
    waltz(s[5]+.05,s[6],v=56,ch=[6,4,5,1],mel=W2,b=.5); waltz(s[6]+.05,s[7],v=90,key='G',mode='maj',b=.34,ch=[1,4,5,1],pad=(st,46)); S.rumble(s[7]+.3,4,.3); S.wind(s[7],s[8],.06,500); vc.seq(s[7]+.1,'E3:2 D3:2 C3:2 B2:4',.45,90); st.pad(s[7]+.1,s[8],['E3 G3 B3','C3 E3 A3'],2.4,58)
    waltz(s[8]+.05,s[9],v=86,pad=(st,50),b=.34,grow=.4); [oc.n(s[8]+.4+i*.55,('B6','D7','E7','G7')[i%4],.12,40+i*2) for i in range(10)]
    S.wind(s[9],s[10],.06,380); pi.seq(s[9]+.6,'B4:3 - G4:3',.5,44); st.n(s[9]+.3,'E3 B3',4,38); vc.seq(s[10]+.1,'E3:3 D3:3 C3:4',.45,76); st.pad(s[10],s[11],['C3 G3 C4','A2 E3 C4'],2.3,44); S.wind(s[11],s[12],.05,360); hp.seq(s[11]+.5,'B4 - E5 - G5 - B5:3',.35,50)
    pi.n(s[12]+1.5,'B4',3,86); pi.n(s[12]+2.9,'E5',2,70); [S.birds(s[12]+2+i*.5,46) for i in range(2)]; B.sec(s[13]+.05,s[14],[6,7,1],bb=4,b=.36,arp=(hp,(0,1,2,3,4,3,2,1),.5,66,3),pad=(st,64),lead=(fl,'3:2 5:2|4:2 6:2|8:4',84,5),grow=.3)
    B.sec(s[14]+1.0,s[15],C1,lead=(oc,W,82,5),pad=(st,42),**K); B.sec(s[14]+1.0,s[15],C1,lead=(fl,W,70,5),**K); waltz(s[15]+.05,s[16],inst=fl,v=82,oc_=5,low=1,pad=(st,50)); B.sec(s[15]+.05,s[16],C1,lead=(oc,W,64,5),**K)
    waltz(s[16]+.05,s[17],key='G',mode='maj',inst=vc,v=92,oc_=3,b=.32,pad=(st,60),ch=[1,4,5,1]); S.steps(s[16]+.2,s[17]-.3,.36,.06); waltz(s[17]+.05,s[18],key='G',mode='maj',v=84,pad=(st,46),ch=[1,4,2,5]); waltz(s[18]+.05,T-2.0,key='G',mode='maj',v=92,pad=(st,66),ch=[1,4,5,1,6,4,5,1],b=.38); B.sec(s[18]+.05,T-2.0,[1,4,5,1,6,4,5,1],key='G',mode='maj',bb=3,b=.38,lead=(fl,W,78,5)); B.key='G'; B.mode='maj'; B.end(T-1.9,pi,3,66,1.8); return S.out()
F.music=music
if __name__=='__main__': F.go()
