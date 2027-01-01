from things import *
F=Film('k-smile.mp4','ink'); G=1680
def knead(u): 
    def f(c): act(c,'human','anton',u,440,1560,1.3,face=1,pose=((60,70+14*math.sin(u*6)),(84,70-14*math.sin(u*6))),mood='calm',tilt=.12,wind=.05); c.rectangle(250,1290,420,60); fill(c,'8A5A38'); ell(c,545,1286,52,20); fill(c,'F4E8D0')
    return f
def nurse(c,u,x,y=1660,s=1.9,**k): return act(c,'human','ines',u,x,y,s,wind=k.pop('wind',.3),**k)
@F.shot(4.4,z=(1.0,1.10),at=(540,1000),cap=[('Every night,|he drew one smile.',.2,4.2)])
def _(c,u,d):
    wash(c,'gl',-300,-200,1700,2500,'1A2436','3E4E68',61); glow(c,300,1500,1300,'FFC66A',.45); fl=fbm
    put(c,once('dust',lambda:surf(np.ones((240,140,3),np.float32)*np.array([1,.98,.92],np.float32),fbm(140,240,62,5,5)*.42)),-60,-60,8.8); k=cl((u-.1)/2.9); smiley(c,540,1000,230,k,lw=34,a=.9); an=-math.pi/2+2*math.pi*cl(k/.5)
    hx_,hy=(540+230*math.cos(an),1000+230*math.sin(an)) if k<.5 else (540+(-80 if k<.6 else 80),930) if k<.7 else (540+133*math.cos(math.pi*(.88-.76*cl((k-.7)/.3))),1005+133*math.sin(math.pi*(.88-.76*cl((k-.7)/.3)))); q=ein(u-3.3,1); bighand(c,hx_+190+600*q,hy+150+300*q,math.pi+.66,WHO['anton']['skin'],WHO['anton']['coat'],.85,-1,.75)
@F.shot(5.0,z=(1.0,1.08),at=(480,1350),cap=[('4 AM. Always|the last one home.',.4,4.6)])
def _(c,u,d): bakery(c,u,1,'clear',knead(u),(1,None)); nurse(c,u,[(0,1050),(4.0,560),(5.4,430)],face=-1,mood=[(0,'sad')],tilt=.22,look=(.2,1),lean=.06)
@F.shot(4.6,z=(1.15,1.35),at=(470,1280))
def _(c,u,d): bakery(c,u+5,1,'clear',knead(u+3),(1,None)); nurse(c,u,280,1670,1.95,face=1,pose=[(0,'hold'),(1.8,'heart_')],mood=[(0,'sad'),(1.4,'calm'),(2.2,'joy')],tilt=[(0,.2),(1.3,0)],look=(.8,.1))
@F.shot(6.6,z=(1.0,1.05),at=(480,1350),cap=[('Rain. Snow. Spring.',.3,3.0),('They never said a word.',3.5,6.4)])
def _(c,u,d): i=min(2,int(u/2.2)); v=u-i*2.2; bakery(c,u,1,('rain','snow','leaf')[i],knead(u),(1,('umbrella','scarf','glasses')[i]),ground=('161E2E','A8B8CC','2A2E36')[i]); nurse(c,u,[(0,150),(2.2,330)] if 0 else 200+50*v,1670,1.9,face=1,pose='hold' if i!=0 else ((-30,110),(56,6)),mood=('calm','smile','joy')[i],look=(.8,.1),wind=.5,lf=(20*math.sin(v*5),0),rf=(-20*math.sin(v*5),0)); i==0 and parapluie(c,200+50*v+96,1670-470,1.4,.05,'B5483E')
@F.shot(5.2,z=(1.0,1.14),at=(520,1350),cap=[('So she took|the smile to work.',.5,4.9)])
def _(c,u,d): ward(c,u,0); hbed(c,'milo',60,1720,u,1,.6 if u<2.6 else 0,0 if u<2.6 else 1); shape(c,lambda c:rr(c,330,1390,200,74,30),'F8F8F4',4); smiley(c,430,1427,26,cl((u-.6)/1.9),col='2F4A66',lw=5); nurse(c,u,700,1700,1.95,face=-1,pose=((60,40),(118,40+5*math.sin(u*9)*(u<2.5))),mood='joy',lean=.12,tilt=.1,wind=.05)
@F.shot(4.6,z=(1.0,1.1),at=(480,1350),cap=[('Then one night,|the window was dark.',.4,4.4)])
def _(c,u,d): bakery(c,u,0,'rain',None,None); nurse(c,u,[(0,1000),(1.8,760)],face=-1,mood=[(0,'smile'),(1.6,'shock'),(2.8,'sad')],pose=[(0,'stand'),(2.0,'hold')],look=(.8,0))
@F.shot(4.2,z=(1.2,1.4),at=(430,1200),cap=[('And the next night.',.3,3.9)])
def _(c,u,d): bakery(c,u+5,0,'snow',None,None); shape(c,lambda c:rr(c,500,1060,150,70,6),'E8DCC4',4); text(c,'CLOSED',40,575,1062,'8A2E2A',1,900,ltr=True); line(c,[(520,1060),(575,1010),(630,1060)],3); nurse(c,u,260,1670,1.95,face=1,pose=((40,90),(104,-60)),mood='worry',look=(.9,0))
@F.shot(5.0,z=(1.0,1.14),at=(480,1350),cap=[('She had walked past|his door all week.',1.6,4.8)])
def _(c,u,d):
    wash(c,'cor',-300,-200,1700,1750,'3A4E5E','7A949C',66); wash(c,'corf',-300,1500,1700,700,'3A4E58','6A828A',67); line(c,[(-300,1500),(1400,1500)],8,'2A3A48'); pdoor(c,400,1560,0,260,620,'8FA8AC'); c.rectangle(330,1020,140,170); fill(c,'F4D898'); c.rectangle(330,1020,140,170); stroke(c,LN,5); c.save(); c.rectangle(330,1020,140,170); c.clip(); head(c,'anton',390,1140,.50,u,1,eye=.3,wind=0,brow=.8,tilt=-.2); c.restore(); shape(c,lambda c:rr(c,560,1060,96,96,8),'F2F4F2',4); text(c,'12',64,608,1052,'2A3A48',1,900,ltr=True)
    nurse(c,u,[(0,1150),(1.5,760)],1710,1.95,face=-1,pose=[(0,'hold'),(1.9,'chin')],mood=[(0,'calm'),(1.6,'shock')],wind=.1)
@F.shot(4.4,z=(1.05,1.2),at=(360,1350),cap=[('No visitors. No smile.',.5,4.1)])
def _(c,u,d): ward(c,u,1); hbed(c,'anton',100,1720,u,.55+.1*math.sin(u),.9); shape(c,lambda c:rr(c,870,1480,170,20,4),'8A6A4A',3); bar(c,955,1500,955,1700,10,'8A6A4A'); tint(c,'101A30',.22)
@F.shot(4.6,z=(1.0,1.12),at=(640,1100),cap=[('Until 4 AM.',.4,2.2)])
def _(c,u,d): ward(c,u,1,lambda c:(c.save(),c.rectangle(600,720,400,460),c.clip(),smiley(c,800,960,110,cl((u-1.0)/2.6),lw=17),c.restore())); k=cl((u-1.0)/2.6); ell(c,0,0,0,0); c.save(); c.rectangle(612,732,376,436); c.clip(); head(c,'ines',940,1130,.9,u,-1,eye=1,smile=.8,wind=.05); c.restore(); c.new_path(); hbed(c,'anton',60,1720,u,.9 if u>1.4 else .5,.6,ez((u-3)/1)); 
@F.shot(4.4,z=(1.2,1.4),at=(360,1260))
def _(c,u,d): ward(c,u,1); glow(c,700,900,800,'FFE0A0',.35*ez(u)); k=ez((u-1)/1.2); wash(c,'pl',-300,1500,1700,900,'FFFFFF','DCE8E4',69); shape(c,lambda c:(c.move_to(60,2300),c.curve_to(110,1800,220,1670,310,1640),c.line_to(545,1640),c.curve_to(680,1690,790,1850,820,2300),c.close_path()),'A8C4CC',6); head(c,'anton',430,1250,2.4,on12(u),1,eye=1-.35*k,brow=.8*(1-k),smile=k,look=(.8,-.4),wind=0,tilt=-.1,tear=(u-1.6)/2)
@F.shot(5.6,z=(1.0,1.08),at=(560,1250),cap=[('The next night, everyone|she had cared for came.',.5,5.3)])
def _(c,u,d):
    wash(c,'cor',-300,-200,1700,1750,'3A4E5E','7A949C',66); wash(c,'corf',-300,1500,1700,700,'3A4E58','6A828A',67); c.rectangle(90,510,900,480); fill(c,'F0D8A0'); c.save(); c.rectangle(90,510,900,480); c.clip(); glow(c,540,800,700,'FFF6DC',.8); [smiley(c,x,y,r,cl((u-t)/1.1),e,'5A4634',r*.12) for x,y,r,t,e in((250,660,64,.1,None),(440,780,54,.7,'glasses'),(600,690,58,1.3,'hat'),(760,790,66,1.7,None),(890,640,46,2.3,'scarf'),(330,870,40,2.6,'hat'),(900,900,40,3.0,None))]; c.restore(); c.rectangle(90,510,900,480); stroke(c,'DCE4E4',24)
    for i,(w,x,s,f) in enumerate((('milo',230,1.45,1),('ines',470,1.95,1),('greta',700,1.75,1),('mira',900,1.5,1))): act(c,'human',w,u+i,x,1860+10*(i%2),s,face=f,pose=((20,110),(70+8*math.sin(u*6+i),-84)),mood='joy',wind=.05,look=(.5,-.8))
@F.shot(4.6,z=(1.0,1.12),at=(420,1300))
def _(c,u,d): ward(c,u,0,lambda c:[smiley(c,x,y,r,1,e,'FFFFFF') for x,y,r,e in((690,830,46,None),(820,920,40,'glasses'),(920,810,38,'hat'),(720,1050,44,None),(900,1060,46,'scarf'))]); glow(c,800,950,900,'FFE3A0',.5); hbed(c,'anton',60,1720,u,.9,0,1,tilt=-.05); nurse(c,u,900,1720,1.9,face=-1,pose='hold',mood='joy',wind=.05)
@F.shot(6.0,z=(1.0,1.14),at=(560,1350),say=[('Good morning.',640,620,.9,2.9,140,80),('Good night.',330,640,3.3,5.8,-20,80)])
def _(c,u,d): bakery(c,u,1,'leaf',None,(1,'hat'),open_=1); act(c,'human','anton',u,850,1560,1.7,face=-1,pose=[(0,'hold'),(.8,'give')],mood='joy',wind=.1,hold=lambda c:(shape(c,lambda c:c.rectangle(-16,-26,60,44),'E8DCC4',2),[ell(c,-4+18*i,-30,13,11) or fill(c,'C98A4E') for i in range(3)])); nurse(c,u,[(0,120),(1.0,420)],1690,1.9,face=1,pose=[(0,'stand'),(1.2,'heart_'),(3.1,'give')],mood='joy')
@F.shot(6.6,z=(1.05,1.18),at=(500,1180),end=(1.7,'Leave a smile behind.','Someone needs it.'))
def _(c,u,d): bakery(c,u+3,1,'clear',None,None); smiley(c,360,1200,54,1,None); smiley(c,500,1200,54,cl((u-.1)/1.5),None,'FFE9A0'); nurse(c,u,[(0,700),(1.7,700),(5.4,1150)],1680,1.9,face=[(0,-1),(1.7,1)],pose=[(0,((10,110),(96,-20))),(1.6,'stand')],mood='joy')
def music(T,s):
    B=Band(T,'G','maj',.34); S=B.S; pi=S.inst(0,vol=102,pan=58,rev=85); ce=S.inst(8,vol=96,pan=80,rev=80); gt=S.inst(24,vol=94,pan=42,rev=60); ob=S.inst(68,vol=92,pan=70,rev=80); vc=S.inst(42,vol=100,pan=76,rev=75); st=S.inst(49,vol=92,pan=48,rev=85); vb=S.inst(11,vol=92,pan=64,rev=80)
    W='5:2 3|6:2 5|3:3|2:3|5:2 3|6:2 8|7:3|5:3'; ce.seq(.3,'D5 G5 B5 D6 B5 G5 D5:2 B5:2',.28,70); pi.n(.1,'G2 D3',4,54); pi.n(3.2,'G3 B3 D4',1.3,60)
    B.sec(s[1]+.05,s[3],[1,4,1,5],bb=3,b=.42,arp=(pi,(0,2,1,2),.75,50),lead=(vb,W,74,4),bass=(pi,(0,),58)); S.steps(s[1]+.1,s[1]+4,.5,.07)
    B.sec(s[3]+.05,s[4],[1,6,4,5,1,5],bb=3,b=.36,arp=(gt,(0,1,2,3,2,1),.5,70,3),lead=(ob,W,80,4),pad=(st,44),bass=(vc,(0,),66)); B.sec(s[4]+.05,s[5],[4,5,3,6,2],bb=3,b=.34,arp=(gt,(0,1,2,3,2,1),.5,70,3),lead=(ce,'6 8 10|9:3|7 5 7|8:3|6:3',76,5),pad=(st,50))
    B.sec(s[5]+.2,s[7],[6,4,6,3],bb=3,b=.5,arp=(pi,(0,None,2,None,1,None),.5,44),lead=(vc,'3:3|1:3|8:2 7|5:3',76,3)); S.wind(s[5],s[7],.03,380); st.n(s[7]+1.6,'E3 G3 C4',2.8,54); pi.seq(s[7]+1.7,'E4:2 G4 C5:3',.3,60); B.sec(s[8]+.1,s[9],[6,4],bb=4,b=.5,arp=(pi,(0,2,1,2),1,42),lead=(vc,'3:4|1:4',74,3))
    ce.seq(s[9]+1.0,'D5 G5 B5 D6 B5 G5 D5:2 B5:2',.28,70); st.pad(s[9]+2.4,s[10],['G3 B3 D4'],2.2,48); B.sec(s[10]+.05,s[11],[4,5,1],bb=4,b=.38,arp=(pi,(0,1,2,3,4,3,2,1),.5,56),pad=(st,56),lead=(vc,'6:2 8:2|7:3 5|8:4',88,3))
    B.sec(s[11]+.05,s[13],[1,5,6,4],bb=3,b=.34,arp=(gt,(0,1,2,3,2,1),.5,74,3),pad=(st,60),lead=(ob,'5:2 8|7:2 9|8:2 10|8 6 8',90,4),bass=(vc,(0,),80),grow=.4)
    B.sec(s[13]+.05,s[14],[1,4,1,5],bb=3,b=.42,arp=(pi,(0,2,1,2),.75,58),lead=(vb,W,80,4),bass=(vc,(0,),66)); S.birds(s[13]+.5,44); B.sec(s[14]+.05,T-1.8,[1,6,4,5],bb=3,b=.38,arp=(pi,(0,1,2,3,2,1),.5,60),pad=(st,64),lead=(ce,W,78,5),bass=(vc,(0,),74)); B.end(T-1.8,pi,3,64,1.7); return S.out()
F.music=music
if __name__=='__main__': F.go()
