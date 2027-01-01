from things import *
F=Film('k-monday.mp4'); G=1650; W4=('gil','priya','knut','wanda')
def grey(c,a): tint(c,'5A6A5E',a)
def zwalk(u,x,i,sp=70): X=x+u*sp; p=X/40+i; return X,dict(lf=(40*math.sin(p),-max(0,10*math.cos(p))),rf=(-40*math.sin(p),-max(0,-10*math.cos(p))))
def bob(u,i=0,h=26): return h*abs(math.sin(u*math.pi*2/1.0*1.0+i*.3))
@F.shot(4.0,z=(1.05,1.2),at=(560,1350),cap=[('They came back|at 8 AM.',.2,3.9)])
def _(c,u,d):
    lane(c,u,'night',0,0,300,900); fog(c,u,.35); tint(c,'1A2A20',.25)
    for i,(w,x,y) in enumerate((('zwanda',60,1560),('zknut',420,1570),('zpriya',-160,1660),('zgil',250,1690),('zchief',640,1650))): X,f=zwalk(u,x,i); act(c,'fig',w,u+i,X,y,1.25,face=1,pose=ZP,mood='shame',lean=.12,tilt=.22*(-1)**i,**f)
    fog(c,u+4,.3); glow(c,540,1900,900,'9AD08A',.22)
@F.shot(4.4,z=(1.0,1.06),at=(540,1400),cap=[('First day|after the holidays.',.5,4.1)],shk=(.35,))
def _(c,u,d):
    office(c,u,clock='08:00'); k=ez((u-.3)/.1)
    for i,(w,x,y) in enumerate((('zwanda',150,1590),('zknut',420,1590),('zpriya',-10,1700),('zgil',330,1720))): X,f=zwalk(u,x,i,80); act(c,'fig',w,u+i,X,y,1.2,face=1,pose=((-50,116),(60,112)),mood='shame',lean=.16,tilt=.22*(-1)**i,**f)
    grey(c,.25); tint(c,'0A1210',.72*(1-k))
@F.shot(4.6,z=(1.0,1.1),at=(540,1350),say=[('Which floor?',380,520,.6,2.2,0,76),('...Bed.',700,540,2.4,4.4,40,90)])
def _(c,u,d):
    c.rectangle(-600,-600,2400,3000); fill(c,'5A6478'); rr(c,90,600,900,1130,10); out(c,'A8B4C4',12); [(c.rectangle(110+i*220,620,200,1000),fill(c,'FFFFFF',.10)) for i in range(4)]; rr(c,440,630,200,80,10); out(c,'1A2034',7); text(c,'%d'%(1+int(u*1.5)),60,540,622,'FF7A4A',1,900,ltr=True); c.rectangle(100,1640,880,90); fill(c,'6A7488')
    [act(c,'fig',w,u*.6+i,x,1690+(i%2)*16,1.15,face=f,mood='calm' if i!=1 or u>2.2 else 'shame',tilt=(.32+.05*math.sin(u*2+i))*q,lean=.07*q) for i,(w,x,f,q) in enumerate((('zwanda',230,1,1),('zknut',430,1,1),('zpriya',640,-1,1),('zgil',850,-1,1)))]; [text(c,'z',50+16*i,250+46*i,940-60*i-14*math.sin(u*2),'FFFFFF',.8,900,ltr=True) for i in range(3)]; grey(c,.2)
def gild(c,u,scr,txt,y=G,**k): swivel(c,330,y); sitp(c,k.pop('who','zgil'),u,330,y-6,1.2,1,**k); odesk(c,690,y,1,scr,txt)
@F.shot(5.6,z=(1.1,1.22),at=(600,1400),cap=[('Try 1',0,.85),('Try 2',1,1.85),('Try 3',2,2.9),('So he gave up.',3.3,5.4)])
def _(c,u,d):
    office(c,u,clock='08:12'); n=int(u/1.0); w=u<3.0; h=ez((u-3.1)/.4); tx=[('WRONG',50,'FFFFFF'),('PASSWORD',38,'FFFFFF')] if w and u%1>.35 else [('* * * *',56,'FFFFFF')] if w else [('zzzzzzz',50,'FFFFFF')] if u<4.3 else [('WELCOME',44,'FFFFFF'),('BACK!',54,'FFE9A8')]; gild(c,u,('E2574C' if u%1>.35 else '5BA0D8') if w else '5BA0D8' if u<4.3 else '3FA05A',tx,pose=((84,40),(120+6*math.sin(u*30)*(u%1<.35),36)),mood='shame' if w else 'calm',lean=.10+.38*h,tilt=.5*h); grey(c,.16)
@F.shot(4.8,z=(1.0,1.5),at=(760,1380),cap=[('Just a few emails.',.2,2.2)])
def _(c,u,d): office(c,u,clock='08:25'); gild(c,u,'F4F6FA',[('INBOX',44,'4A5268'),('%s'%format(int(4812*ez((u-.5)/2.6)),','),74,'E2574C')],pose='table',mood='shame' if u<1.5 else 'shock',tilt=.1); grey(c,.14)
@F.shot(5.0,z=(1.0,1.12),at=(640,1400),say=[('Coffee... coffee...',330,560,.3,2.3,0,76)],cap=[('One drop.',2.6,4.7)])
def _(c,u,d):
    office(c,u,clock='08:39'); rr(c,760,1420,300,230,10); out(c,'C9A27A',9); rr(c,800,1080,220,340,20); out(c,'2F3A55',10); rr(c,826,1110,168,70,8); fill(c,'E2574C' if u>3.2 else '5BD08A'); text(c,'EMPTY' if u>3.2 else 'READY',42,910,1100,'FFFFFF',1,900,ltr=True); rr(c,870,1200,80,40,6); out(c,'8A94A8',6); rr(c,872,1342,76,78,10); out(c,'FFFFFF',7); k=ein(u-2.3,.5); 2.0<u<2.85 and (ell(c,910,1250+90*k,9,14),fill(c,'5A3320')); [(act(c,'fig',w,u+i,x,G+20+(i%2)*40,1.15,face=1,pose=ZP,mood='shame' if u<3.3 else 'shock',tilt=.16*(-1)**i,lean=.1)) for i,(w,x) in enumerate((('zwanda',90),('zpriya',300),('zknut',520)))]; grey(c,.16)
@F.shot(3.2,z=(1.3,1.6),at=(560,1150),shk=(.2,.9,1.6))
def _(c,u,d): office(c,u,clock='08:39'); [act(c,'fig',w,u+i,x,1760,1.5,face=1,pose='head',mood='shock',tilt=.05*math.sin(u*30+i)) for i,(w,x) in enumerate((('zwanda',230),('zpriya',560),('zknut',880)))]; grey(c,.14); u>.15 and (c.save(),c.translate(560,700),c.scale(back(u-.15,.3),back(u-.15,.3)),text(c,'NOOOO!',140,0,-180,'FFD24A',1,900,ltr=True),c.restore())
@F.shot(5.0,z=(1.0,1.16),at=(540,1000),say=[('Any questions?',540,1420,.5,2.0,0,80)],cap=[('Yes. Where are|your trousers?',2.3,4.8)])
def _(c,u,d):
    office(c,u,clock='08:44'); rr(c,110,690,860,640,24); out(c,'20263A',14); c.save(); c.rectangle(136,716,808,588); c.clip(); c.rectangle(100,700,900,640); fill(c,'E8D8C0'); c.save(); k=ez((u-2.1)/.6); c.translate(0,-k*330); act(c,'fig','zchief',u,540,1710,1.75,face=1,pose='hips',mood='shame'); rr(c,430,1400,210,110,14); out(c,'F7A8C8',7); [(ell(c,460+50*i,1440+20*(i%2),12,12),fill(c,'FFFFFF')) for i in range(4)]; c.restore(); c.restore(); [act(c,'fig',w,u+i,x,1900,1.15,face=1,mood='shame',tilt=.1) for i,(w,x) in enumerate((('zwanda',180),('zgil',430),('zpriya',680),('zknut',920)))] if 0 else None; grey(c,.14)
@F.shot(4.4,z=(1.0,1.14),at=(540,1000),cap=[("And it was only 8:47.",1.0,4.2,900)])
def _(c,u,d): office(c,u,clock='08:47' if u%1<.6 else '08 47'); [(swivel(c,x,G+30*(i%2)),sitp(c,w,u*.5+i,x,G-6+30*(i%2),1.05,1,pose='sleep',mood='calm',tilt=.4,lean=.3)) for i,(w,x) in enumerate((('zwanda',180),('zgil',460),('zpriya',740)))]; grey(c,.24)
@F.shot(5.0,z=(1.05,1.15),at=(480,1400),cap=[('Then Mabel came in.',.4,4.6)])
def _(c,u,d): office(c,u,clock='08:48'); grey(c,.22); x=L(-260,430,eout(u,3)); cart(c,x+190,G+40); radio(c,x+250,G-196,.9,u,1); act(c,'fig','mabel',u,x,G+40-10*abs(math.sin(u*6)),1.25,face=1,pose=((96,40),(104,44)),mood='laugh',tilt=.10*math.sin(u*6),**(dict(lf=gait(x+300,1.1)['lf'],rf=gait(x+300,1.1)['rf']) if u<2.7 else {})); notes(c,x+260,1150,u,6,560)
@F.shot(4.4,z=(1.15,1.25),at=(500,1560))
def _(c,u,d):
    office(c,u,clock=''); 
    for i,(x,t0) in enumerate(((180,.3),(480,1.3),(780,2.2))): 
        a=max(0,math.sin(u*math.pi*4))*(u>t0); w=('zwanda','zgil','zpriya')[i]; swivel(c,x,G+20); act(c,'fig',w,u,x,G+14,1.25,face=1,sit=1,lf=(70,0),rf=(112,-26*a),pose='knees',mood='calm' if u<t0 else 'smile')
    grey(c,.2-.10*ez(u/4)); notes(c,900,1300,u,4,300)
@F.shot(4.8,z=(1.1,1.2),at=(520,1400),shk=(1.05,))
def _(c,u,d):
    office(c,u,clock='08:50'); k=u>1.0; swivel(c,300 if not k else 130,G); odesk(c,820,G,1,'3FA05A',[('4,812',60,'FFFFFF')]); (sitp(c,'zgil',u,300,G-6,1.2,1,pose='knees',mood='shock',tilt=.05*math.sin(u*12)) if not k else dancer(c,'gil',u,440,G+30,1.3,1)); k and [(ell(c,440+(120+300*(u-1))*math.cos(a),1350+(120+300*(u-1))*math.sin(a),16,16),fill(c,('F5C83A','F7A8C0','8FD07A')[int(a*3)%3],max(0,1-(u-1)/1.0))) for a in[i*.52 for i in range(12)]]; grey(c,.14*(1-k)); notes(c,800,1100,u,5,420)
def dancer(c,w,u,x,y,s=1.15,f=1,k=0):
    b=u*math.pi*4+k*.0; q=math.sin(b/2); h=abs(math.sin(b/2)); act(c,'fig',w,u,x+16*q,y-22*h,s,face=f,pose=((-80+60*q,-40-60*q),(80+60*q,-40+60*q)),mood='laugh',lean=.10*q,tilt=-.14*q,lf=(-44,-max(0,40*q)),rf=(44,-max(0,-40*q)))
@F.shot(5.0,z=(1.0,1.08),at=(540,1400),cap=[('Nobody had planned this.',.4,4.5)])
def _(c,u,d): office(c,u,clock='08:52'); radio(c,540,G-110,1.0,u); rr(c,400,G-110,280,120,10); out(c,'C9A27A',8); [dancer(c,w,u,x,y,1.15,f,i) for i,(w,x,y,f) in enumerate((('wanda',150,G,1),('knut',900,G,-1),('priya',330,G+110,1),('gil',740,G+110,-1),('mabel',540,G+190,1)))]; fall(c,u,('F5C83A','F7A8C0','8FC4FF','FFFFFF'),40,300,16)
@F.shot(4.8,z=(1.06,1.2),at=(620,1380),shk=(.3,),say=[('...',820,560,1.2,2.6,80,110)])
def _(c,u,d): office(c,u,clock='08:53'); [act(c,'fig',w,0.1,x,y,1.15,face=1,pose='up',mood='shock',lf=(-44,-30),rf=(44,0)) for w,x,y in(('wanda',120,G),('knut',300,G+30),('gil',470,G+110))]; act(c,'fig','zchief' if u<3.2 else 'chief',u,880,G+40,1.25,face=-1,pose=[(0,'hips'),(3.3,'up')],mood=[(0,'angry'),(3.2,'laugh')]); radio(c,690,G+150,.8,u,u>3); u>3.2 and notes(c,700,1100,u,5,420)
@F.shot(5.4,z=(1.0,1.06),at=(540,1400),cap=[('Best meeting of the year.',.5,4.9)])
def _(c,u,d): office(c,u,clock='09:00'); dancer(c,'chief',u,540,G-20,1.25,1); [dancer(c,w,u,x,y,1.1,f,i) for i,(w,x,y,f) in enumerate((('wanda',140,G,1),('knut',930,G,-1),('priya',290,G+130,1),('gil',780,G+130,-1),('mabel',540,G+200,1)))]; fall(c,u,('F5C83A','F7A8C0','8FC4FF','FFFFFF'),50,300,16); notes(c,540,900,u,7,800)
@F.shot(7.0,z=(1.0,1.08),at=(540,1400),say=[('Same time tomorrow?',640,690,.5,2.5,0,74)],end=(2.9,'Every office','needs a Mabel.'))
def _(c,u,d): office(c,u,clock=None); act(c,'fig','mabel',u,[(0,620),(2.6,620),(7,1000)],G+60,1.3,face=[(0,-1),(2.6,1)],pose=[(0,'hips'),(.6,'wave'),(2.6,'stand')],mood='laugh'); cart(c,L(860,1240,cl((u-2.6)/4.4)),G+60); radio(c,L(920,1300,cl((u-2.6)/4.4)),G-176,.85,u,0); [(swivel(c,x,G+20),sitp(c,w,u+i,x,G+14,1.1,1,pose='cheer',mood='laugh')) for i,(w,x) in enumerate((('gil',170),('priya',390)))]
def music(T,s):
    B=Band(T,'E','min',.3); S=B.S; bn=S.inst(70,vol=108,pan=52,rev=40); pz=S.inst(45,vol=92,pan=72); th=S.inst(44,vol=84,pan=48,rev=80); pi=S.inst(0,vol=98,pan=58); ep=S.inst(4,vol=96,pan=66); cb=S.inst(33,vol=110,rev=10); br=S.inst(61,vol=100,pan=44,rev=50); gt=S.inst(27,vol=86,pan=80); cl=S.inst(71,vol=92,pan=40); og=S.inst(16,vol=72,pan=74)
    Z='1 - 1 b2|1 - 5 b5|1 - 1 b2|b3 2 1 -'; B.sec(.05,s[2],[1,1,2,1],b=.38,pad=(th,58),lead=(bn,Z,92,2),bass=(pz,(0,None,0,None),70)); S.thump(s[1]+.3,.3,200)
    B.sec(s[2]+.05,s[3],[1,4,5],b=.36,key='C',mode='maj',stab=(ep,(1,3),56,4),bass=(pz,(0,None,2,None),70),lead=(cl,'5 3 2 1|6:2 4:2|5:4',60,4)); [pi.n(s[3]+i+.35,'C3 C#3 F#3',.4,88) for i in range(3)]; [S.drum.n(s[3]+i+.05+j*.07,76,.05,44) for i in range(3) for j in range(4)]; cl.seq(s[3]+3.1,'E4 D#4 D4 C#4:3',.22,70); ep.seq(s[3]+4.3,'C5 E5 G5 C6:3',.11,84)
    [pz.n(s[4]+.5+i*.11,60+i//2,.1,70) for i in range(24)]; br.n(s[4]+3.2,'C3 F#3 C4',1.3,84); B.sec(s[5]+.05,s[5]+2.2,[1,2],b=.3,pad=(th,56),lead=(bn,Z,90,2)); pi.n(s[5]+2.75,'C7',.6,80); bn.seq(s[5]+3.2,'G2 F#2 F2 E2:3',.28,90)
    S.boom(s[6]+.15,.5); br.n(s[6]+.15,'E3 G3 Bb3 C#4',2.4,112); th.n(s[6]+.15,'E5 F5',2.6,80); B.sec(s[7]+.05,s[8],[1,4,2,5],b=.3,key='C',mode='maj',stab=(ep,(1,3),54,4),bass=(pz,(0,None,2,None),74),lead=(bn,'5:2 3:2|1:4|4 3 2 1|5:4',78,3)); [S.drum.n(s[8]+.1+i*.5,76,.05,54-3*(i%2)) for i in range(8)]; th.n(s[8]+1.0,'E3 B3',3,44)
    K=dict(key='G',mode='mix',b=.25); R='1:1.5 3:.5 5 6|5 3 1:2|4:1.5 6:.5 8 6|5:2 b3 3'; BB=(cb,(0,0,2,3,4,3,2,0),96)
    def groove(a,b,v=1,full=1): B.sec(a,b,[1,1,4,1,5,4,1,5],stab=(ep,(1,3),62*v,4),bass=(BB[0],BB[1],BB[2]*v),lead=(og if not full else br,R,(58 if not full else 78)*v,4),drum='four' if full else 'swing',**K); full and B.sec(a,b,[1,1,4,1,5,4,1,5],arp=(gt,(0,2,1,2),.5,54,4),**K)
    groove(s[9]+.05,s[10],.62,0); groove(s[10]+.05,s[11]+1.0,.75,0); groove(s[11]+1.0,s[13]+.25); S.thump(s[13]+.28,.5,160); pz.seq(s[13]+1.0,'E4 - Eb4 - D4:2',.28,60); groove(s[13]+3.2,s[15]); groove(s[15]+.05,T-2.0,.7,0); B.key='G'; B.mode='maj'; B.end(T-1.9,ep,3,78,1.8); S.drum.n(T-1.9,49,1,50); return S.out()
F.music=music
if __name__=='__main__': F.go()
