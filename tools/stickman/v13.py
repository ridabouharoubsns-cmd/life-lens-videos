from things import *
F=Film('k-train.mp4'); B0=1655
def sw(u): return 3*math.sin(u*7)+2*math.sin(u*11)
def ride(c,u,m='night'): c.translate(0,sw(u)); carriage(c,u,m)
def pas(c,who,u,x,f,s=1.1,**k): sitp(c,who,u,x,B0,s,f,**k)
def left(c,u,mv='smile',mb='smile',pv='knees',pb='knees',**k): pas(c,'vera',u,170,1,pose=pv,mood=mv,**k); sitp(c,'bibi',u+1,335,B0-62,1.15,1,pose=pb,mood=mb,hip=170)
@F.shot(4.4,z=(1.2,1.35),at=(700,1350),cap=[('He pretended to eat.',.3,4.2)])
def _(c,u,d): ride(c,u); pas(c,'ari',u,900,-1,1.25,pose=((70,40),(96,30-46*max(0,math.sin(u*4)))),mood=[(0,'smile'),(2.6,'sad')],look=.3); ttable(c); lunchbox(c,620,1376,1.1,1)
@F.shot(4.6,z=(1.0,1.08),at=(540,1300),cap=[('Night train. Eleven hours.',.3,4.3)])
def _(c,u,d):
    sky(c,'121A40','46588E'); stars(c,u,50); moon(c,800,420,70); [(c.move_to(-300,2000),[c.line_to(x,1260-120*math.sin((x+u*40)*.005+i*2)-60*i) for x in range(-300,1400,24)],c.line_to(1400,2000),c.close_path(),fill(c,cc)) for i,cc in enumerate(('3A4A7E','2A3868'))]; c.rectangle(-300,1560,1700,900); fill(c,'C8D4E8'); c.rectangle(-300,1548,1700,20); fill(c,'5A6484'); x=-(u*60)%900-900
    for i in range(4): X=1150-i*620-u*40+600; rr(c,X-590,1180,580,350,30); out(c,'B5483E',10); c.rectangle(X-590,1400,580,26); fill(c,'F5C83A'); [(rr(c,X-550+135*j,1240,105,120,14),out(c,'FFE2A0',7),glow(c,X-498+135*j,1300,150,'FFD98A',.35)) for j in range(4)]; [(ell(c,X+q,1540,36,36),out(c,'2A2A36',8)) for q in(-500,-400,-200,-100)]
    fall(c,u*2,('FFFFFF',),80,200,10); [(ell(c,1180-i*130-(u*300)%130,1100-i*16-20*math.sin(i+u*2),60+i*10,40+i*6),fill(c,'E8ECF4',.3)) for i in range(0)]
@F.shot(5.2,z=(1.0,1.08),at=(540,1350),cap=[('Everyone unpacked dinner.',.3,2.6)],say=[('GRRRRR',760,800,3.0,5.0,120,80)])
def _(c,u,d): ride(c,u+5); left(c,u,'smile','laugh',pv=((70,50),(110,20)),pb='table'); pas(c,'tor',u,1010,-1,1.05,pose=((70,40),(96,-4+10*math.sin(u*5))),mood='laugh',hold=lambda c:sandwich(c,10,20,.55)); pas(c,'ari',u,830,-1,1.1,pose=((84,10),(104,10)),mood=[(0,'smile'),(2.9,'shame')],hold=lambda c:book(c,-10,-20,.9,1)); ttable(c); pie(c,440,1372,.9); lunchbox(c,650,1376,.75,0)
@F.shot(4.6,z=(1.05,1.15),at=(540,1400),cap=[('His last coins went|on the ticket.',.4,4.3)])
def _(c,u,d): metro(c,u); act(c,'fig','ari',u,[(0,120),(1.6,420)],1640,1.25,pose=[(0,'stand'),(1.7,'give')],mood=[(0,'smile'),(3,'sad')]); rr(c,720,1280,300,380,16); out(c,'3FA0A8',10); rr(c,760,1330,220,120,10); out(c,'1A2034',7); text(c,'HOME',60,870,1326,'FFD24A',1,900,ltr=True); k=ez((u-2.2)/.5); k>0 and (rr(c,800,1500,140,20,5),fill(c,INK),rr(c,810,1508,120,90*k,6),out(c,'FFF6E4',6)); [(ell(c,L(570,790,cl((u-1.8-.2*i)/.35)),1480-60*math.sin(math.pi*cl((u-1.8-.2*i)/.35)),14,14),out(c,'F5C83A',5)) for i in range(3) if 0<u-1.8-.2*i<.35]
@F.shot(5.4,z=(1.25,1.38),at=(200,1380),say=[('His book is|upside down.',430,620,.5,2.7,-60,74),('And his box|is empty.',430,620,3.0,5.2,-60,74)])
def _(c,u,d): ride(c,u+12); left(c,u,'smile' if u<1 else 'shock' if u<4 else 'sad','shock',pv=((60,90),(64,20)),pb=((80,-20),(90,-60)),look=[(0,.2),(1,-.2)]); ttable(c); pie(c,440,1372,.9)
@F.shot(5.4,z=(1.1,1.2),at=(700,1380),say=[('Hungry? Here. Buy something.',560,600,.4,2.5,-140,66),('No thanks. I ate already.',640,600,2.8,5.2,120,68)])
def _(c,u,d): ride(c,u+18); pas(c,'ari',u,880,-1,1.2,pose='hold',mood=[(0,'shock'),(1.4,'shame')],tilt=[(0,0),(1.4,.1)]); ttable(c); lunchbox(c,700,1376,.75,0); act(c,'fig','rolfe',u,[(0,160),(.5,470)],1720,1.3,face=1,pose='give',mood='smile',hold=lambda c:(ell(c,10,-6,20,20),out(c,'F5C83A',6)))
@F.shot(4.2,z=(1.25,1.4),at=(160,1350),cap=[('Vera had a better idea.',.4,3.9)])
def _(c,u,d): ride(c,u+24); wk=2.2<u<3.0; left(c,u,'kind' if not wk else 'laugh','smile',pv=[(0,'chin'),(2.0,'knees')],look=.3); ttable(c); pie(c,440,1372,.9); wk and [line_burst(c,210,1040,u-2.2)]
def line_burst(c,x,y,v): [(c.move_to(x+30*math.cos(a),y+30*math.sin(a)),c.line_to(x+(50+90*v)*math.cos(a),y+(50+90*v)*math.sin(a)),c.set_source_rgba(1,.85,.3,max(0,1-v/.7)),c.set_line_width(8),c.stroke()) for a in[i*.785 for i in range(8)]]
@F.shot(5.6,z=(1.08,1.18),at=(540,1380),say=[("Oh no. I made|too much pie again.",380,620,.4,2.9,-180,72),("Help me out, will you?",400,660,3.2,5.4,-200,74)])
def _(c,u,d): ride(c,u+29); left(c,u,[(0,'sad'),(2.9,'kind')],'laugh',pv=[(0,'head'),(2.6,((90,40),(150,44)))],pb='clap'); pas(c,'ari',u,860,-1,1.15,pose='hold',mood=[(0,'smile'),(1.2,'shock'),(4.4,'kind')]); ttable(c); pie(c,L(440,660,ez((u-3)/.9)),1372,1.0)
FOOD=(('tor',"My wife packs for ten.",.2),('conny',"This tea is getting cold.",2.3),('bibi',"I hate chocolate.",4.4))
@F.shot(7.0,z=(1.04,1.1),at=(540,1380),say=[("My wife packs for ten.",640,620,.2,2.1,180,70),("This tea is getting cold.",560,560,2.4,4.3,0,70),("I hate chocolate. Honest.",400,700,4.6,6.9,-100,70)])
def _(c,u,d):
    ride(c,u+36); act(c,'fig','conny',u,[(0,1300),(2.3,1300),(3.0,560)] if u<3.1 else 560,1640,1.12,face=-1 if u<3 else 1,pose='give',mood='kind') if u>2.2 else None; left(c,u,'laugh','kind' if u<4.5 else 'smile',pb=[(0,'clap'),(4.4,'give')]); pas(c,'tor',u,1010,-1,1.05,pose=[(0,((90,40),(150,44))),(2,'knees')],mood='laugh'); pas(c,'ari',u,860,-1,1.1,pose='hold',mood='shock' if u<3 else 'kind'); ttable(c); pie(c,690,1372,.8); u>.7 and sandwich(c,540,1372-60*(1-eout(u-.7,.3)),.85); u>3.0 and (rr(c,600,1326-60*(1-eout(u-3,.3)),44,48,8),out(c,'FFFFFF',6),smoke(c,622,1310,u,.6,4,'FFFFFF',140,30,.5)); u>5.0 and [(rr(c,390+i*30,1346-60*(1-eout(u-5,.3)),60,26,5),out(c,'7A4A2E',5)) for i in(0,1)]
@F.shot(5.0,z=(1.25,1.4),at=(800,1350),cap=[('Nobody said|the word "hungry".',.5,4.7)])
def _(c,u,d): ride(c,u+44); pas(c,'ari',u,860,-1,1.25,pose=((70,40),(96,10-50*max(0,math.sin(u*3.4)))),mood=[(0,'laugh'),(2.4,'kind')],hold=lambda c:pie(c,0,10,.5)); ttable(c); sandwich(c,560,1372,.85); lunchbox(c,690,1376,.7,1,1); t_=(u-2.2); t_>0 and (ell(c,812,1188+46*((t_*.6)%1),8,12),fill(c,'8FD0F4',.95))
@F.shot(5.4,z=(1.1,1.22),at=(260,1380),say=[('Grandma, that was|our last slice.',470,620,.7,2.9,-140,72),('I know, sweetheart.',360,660,3.2,5.2,-200,76)])
def _(c,u,d): ride(c,u+50); left(c,u,[(0,'calm'),(3.1,'kind')],'sad' if u<4 else 'kind',pv=[(0,'sleep'),(3.1,((110,60),(130,70)))],pb='hold',look=[(0,0),(3.1,.5)]); pas(c,'ari',0,960,-1,1.1,pose='sleep',mood='calm',tilt=.3,lean=-.05); ttable(c); ell(c,470,1368,70,14); out(c,'FFFFFF',6); tint(c,'0E1538',.34); glow(c,540,420,600,'FFD98A',.16)
@F.shot(4.8,z=(1.05,1.14),at=(500,1380),cap=[('He had heard them.',.4,4.4)])
def _(c,u,d): ride(c,u+56); left(c,0,'calm','calm',pv='sleep',pb='sleep',tilt=.24); k=ez((u-1.6)/.8); k>0 and (c.move_to(60,L(900,1400,k)),c.curve_to(160,L(860,1370,k),360,L(880,1390,k),440,L(920,1420,k)),c.line_to(460,L(1100,1640,k)),c.line_to(40,L(1100,1640,k)),c.close_path(),out(c,'D9B070',9)); act(c,'fig','ari',u,[(0,860),(1.2,560)],1660,1.15,face=-1,pose=[(0,'carry'),(1.4,((120,0),(150,20))),(2.8,'heart_')],mood='kind'); tint(c,'0E1538',.34)
@F.shot(5.2,z=(1.0,1.1),at=(540,1400),cap=[('Morning.',.2,1.6)],say=[('Mum!',330,640,1.0,2.5,-20,100)])
def _(c,u,d): country(c,u) if 0 else None; sky(c,'F2965A','FFE9B0'); glow(c,540,1100,800,'FFF0C0',.7); c.rectangle(-300,1060,1700,420); fill(c,'B5483E'); [(rr(c,-260+230*i,1120,170,190,16),out(c,'FFE9C0',8)) for i in range(7)]; c.rectangle(-300,1360,1700,24); fill(c,'F5C83A'); c.rectangle(-300,1480,1700,1100); fill(c,'E4DCD0'); c.rectangle(-300,1480,1700,24); fill(c,'F5C83A'); sign_(c,930,1560,['HOME'],70,h0=430); h=ez((u-2.3)/.4); act(c,'fig','ari',u,[(0,-60),(2.3,430)],1660,1.25,face=1,run=1,pose=[(0,'cheer'),(2.3,'hug')],mood=[(0,'laugh'),(2.5,'kind')]); act(c,'fig','mum',u,[(0,900),(2.3,640)],1660,1.25,face=-1,pose=[(0,'up'),(2.3,'hug')],mood=[(0,'laugh'),(2.5,'kind')]); h>.5 and [heart(c,535+30*math.sin(u*2+i*3),1060-170*((u*.5+i/2)%1),1.5,1-((u*.5+i/2)%1)) for i in(0,1)]
@F.shot(5.4,z=(1.15,1.28),at=(260,1380),cap=[('He had left a note.',.3,2.2)])
def _(c,u,d): ride(c,u+66,'morning'); left(c,u,[(0,'shock'),(2.6,'kind')],'laugh',pv=((80,30),(104,4)),hold=lambda c:None); ttable(c); k=ez((u-1.6)/.5); c.save(); c.translate(L(300,540,k),L(1280,800,k)); c.scale(L(.3,1,k),L(.3,1,k)); c.rotate(-.04); rr(c,-330,-190,660,360,12); out(c,'FFFDF2',9); [text(c,q,66,0,-176+104*i,'2F4A7A',1,800,ltr=True) for i,q in enumerate(('I know it was','your last slice.','Thank you.'))]; c.restore()
@F.shot(5.0,z=(1.0,1.08),at=(540,1380),cap=[('Ten years later',.2,2.0)])
def _(c,u,d): ride(c,u+72); pas(c,'lilo',u,300,1,1.15,pose='phone',mood=[(0,'calm'),(2.4,'shame')],hold=lambda c:phone(c,0)); pas(c,'arib',u,860,-1,1.2,pose=[(0,'knees'),(2.6,'chin')],mood=[(0,'smile'),(2.6,'shock'),(3.4,'kind')],look=.3); ttable(c); lunchbox(c,410,1376,.7,1,0,'E8A04A')
@F.shot(8.0,z=(1.0,1.1),at=(540,1380),say=[("Oh no. I made|too much pie again.",660,660,.4,3.0,160,78)],end=(3.5,'Help quietly.','Nobody should feel small.'))
def _(c,u,d): ride(c,u+78); pas(c,'lilo',u,300,1,1.15,pose=[(0,'phone'),(2.9,'hold')],mood=[(0,'shock'),(2.8,'laugh')]); pas(c,'arib',u,860,-1,1.2,pose=[(0,'head'),(2.2,((90,40),(150,44))),(4,'knees')],mood=[(0,'sad'),(2.0,'laugh')]); ttable(c); pie(c,L(680,440,ez((u-2.2)/.8)),1372,1.0)
def music(T,s):
    B=Band(T,'F','maj',.34); S=B.S; pi=S.inst(0,vol=102,pan=58,rev=75); cl=S.inst(71,vol=98,pan=72,rev=70); ac=S.inst(21,vol=84,pan=42,rev=60); cb=S.inst(32,vol=106,rev=15); gt=S.inst(24,vol=94,pan=80); st=S.inst(49,vol=90,pan=50,rev=85); vc=S.inst(42,vol=102,pan=64,rev=75); ce=S.inst(8,vol=90,pan=84,rev=75)
    def rails(a,b,v=.07):
        t=a
        while t<b: S.step(t,v,-.2); S.step(t+.13,v*.8,.2); t+=.86
    rails(.1,s[3]); rails(s[4],s[12]); rails(s[13],T-1,.05)
    M='5:2 3 5|6:2 5 3|4:2 5 6|5:4'; J=dict(bb=4,b=.34); B.sec(.1,s[1],[6,2,4,5],arp=(pi,(0,2,1,2),1,48),lead=(cl,'3:2 1 3|4:2 3 1|8:2 7 6|5:4',66,4),**J); B.sec(s[1]+.05,s[3],[1,6,2,5],arp=(gt,(0,2,1,3),.5,62,4),lead=(ac,M,70,4),bass=(cb,(0,2),80),drum='soft',**J); cb.n(s[2]+3.0,'F1 F#1',1.4,100)
    B.sec(s[3]+.05,s[4],[6,4,2,3],arp=(pi,(0,1,2,3),1,46),lead=(vc,'3:4|1:4|2:4|3:4',70,3),**J); ce.n(s[3]+2.0,'C6',.3,70); ce.n(s[3]+2.2,'A5',.3,66); ce.n(s[3]+2.4,'F5',.6,62); B.sec(s[4]+.05,s[5],[2,5,3,6],lead=(cl,'2 - 4 -|5 - 4 2|3 - 5 -|6 5 3 1',74,4),bass=(cb,(0,None,2,None),70),**J)
    B.sec(s[5]+.05,s[6],[6,7,6,3],arp=(pi,(0,None,1,None),1,48),lead=(vc,'1:4|7b:4|6:4|5:4',70,2),**J); B.sec(s[6]+.05,s[7],[2,5],arp=(pi,(0,1,2,3),.5,50),lead=(cl,'2 4 6 8|7 9 8:2',72,4),**J)
    B.sec(s[7]+.05,s[9],[1,6,2,5,1,4,2,5],arp=(gt,(0,2,1,3,2,1,2,1),.5,66,4),lead=(ac,M,82,4),bass=(cb,(0,2),88),pad=(st,42),drum='soft',grow=.3,**J); [ce.seq(s[8]+t,'F5 A5 C6',.09,70) for t in(.8,3.1,5.1)]
    B.sec(s[9]+.05,s[10],[4,1,2,5],arp=(pi,(0,1,2,3,4,3,2,1),.5,54),pad=(st,56),lead=(vc,'6:2 8:2|5:4|4:2 6:2|5:4',86,3),**J); B.sec(s[10]+.05,s[12],[6,4,1,5,2,4,1,5],arp=(pi,(0,2,1,2),1,44),pad=(st,40),lead=(cl,'3:3 1|8:2 6:2|5:4|2:4',64,4),bb=4,b=.4)
    B.sec(s[12]+.05,s[13],[1,5,6,4],arp=(gt,(0,2,1,3,2,1,2,1),.5,72,4),lead=(vc,'5:2 8:2|7:2 9:2|8:3 10|8:4',96,3),bass=(cb,(0,2),86),pad=(st,68),bb=4,b=.31); S.birds(s[12]+.4,48); B.sec(s[13]+.05,s[14],[4,1,2,5],arp=(pi,(0,1,2,3),.5,56),lead=(ce,M,70,5),pad=(st,46),**J)
    B.sec(s[14]+.05,s[15],[6,2],arp=(pi,(0,2,1,2),1,48),lead=(cl,'3:2 1 3|4:2 3 1',66,4),bb=4,b=.4); B.sec(s[15]+.05,T-1.8,[1,6,2,5],arp=(gt,(0,2,1,3,2,1,2,1),.5,70,4),lead=(ac,M,84,4),bass=(cb,(0,2),88),pad=(st,62),drum='soft',**J); B.end(T-1.8,pi,3,72,1.7); return S.out()
F.music=music
if __name__=='__main__': F.go()
