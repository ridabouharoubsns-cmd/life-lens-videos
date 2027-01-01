"""Props, places and people for the kit.py videos (2 January 2027 onwards). Import after kit: from things import *"""
from kit import *
P.update(walt=dict(top='D9823B',cut='hoodie',trim='2F5D8A',hair='short',haircol='E6E3DC',beard='E6E3DC',hat='none',shoe='F2F2E8',skin='F0C9A2'),
 dex=dict(top='6C5BB0',cut='plain',hair='spiky',haircol='2E2230',hat='none',shoe='3FA0A8',skin='D9A273'))
def panel(c,y0,y1,f,oy,z=1,ox=0):
    """part of the picture (screen y0..y1) with its own scene; oy = scene y at the top"""
    c.save(); c.rectangle(0,y0,1080,y1-y0); c.clip(); c.translate(0,y0); c.scale(z,z); c.translate(-ox,-oy); f(c); c.restore()
def splitbar(c,y,col='FFF3D6'): c.rectangle(0,y-9,1080,18); fill(c,col); c.rectangle(0,y-13,1080,4); fill(c,INK); c.rectangle(0,y+9,1080,4); fill(c,INK)
def sbed(c,x,y,w=700,col='B5743F',pil='FFFFFF'):
    """bed from the side, head end on the left, y = ground"""
    rr(c,x-w/2-34,y-330,40,330,14); out(c,col,8); rr(c,x+w/2-6,y-210,34,210,12); out(c,col,8); rr(c,x-w/2,y-120,w,60,10); out(c,col,8); rr(c,x-w/2+4,y-176,w-8,62,24); out(c,'F4EFE6',7); rr(c,x-w/2+10,y-236,180,74,32); out(c,pil,7)
def lie(c,who,x,y,s,u,mood='calm',k='fig',bl='5B7FC9',w=560,t=None,lift=0,arm=None):
    """asleep in sbed: x = pillow side, y = ground; lift 0..1 sits up"""
    c.save(); c.rectangle(x-400,y-900,400+395*s,1000); c.clip(); c.translate(x+430*s,y-196); c.rotate(-math.pi/2+.08+lift*1.0); (fig if k=='fig' else man)(c,who,0,0,s,1,mood=mood,t=(t if t is not None else u),lh=(0,130),rh=arm or (6,128),lf=(-10,0),rf=(10,0)); c.restore()
    b=5*math.sin(u*2.2); c.move_to(x+150*s,y-130); c.curve_to(x+150*s,y-262-b,x+230*s,y-286-b,x+330*s,y-268-b); c.curve_to(x+480*s,y-256,x+w*.9,y-270,x+w,y-236); c.line_to(x+w+6,y-96); c.line_to(x+150*s,y-96); c.close_path(); out(c,bl,8); c.move_to(x+150*s,y-176); c.curve_to(x+260*s,y-190,x+420*s,y-170,x+w,y-180); c.set_source_rgba(1,1,1,.25); c.set_line_width(14); c.stroke()
def clock_(c,x,y,s=1,tx='6:00',ring=0,u=0):
    c.save(); c.translate(x+ring*6*math.sin(u*60),y); c.rotate(ring*.07*math.sin(u*47)); c.scale(s,s); rr(c,-96,-104,192,104,22); out(c,'2A2F45',8); rr(c,-80,-90,160,76,12); fill(c,'141828'); text(c,tx,62,0,-106,'FF7A5A',1,900,ltr=True); c.restore()
    if ring: [(c.new_sub_path(),c.arc(x,y-52*s,s*(130+34*i+10*math.sin(u*30)),a,a+.9),c.set_source_rgba(1,.8,.3,.9-.3*i),c.set_line_width(9),c.stroke()) for i in range(2) for a in(-.45,math.pi-.45)]
def bedroom(c,t,wall='CFC6E8',floor='8E6B5A',win=('5A6AA8','F2B48A'),curt='8A5BB5',pic=1):
    c.rectangle(-600,-600,2400,2200); fill(c,wall); [(c.rectangle(-600+i*120,-600,46,2200),fill(c,'FFFFFF',.10)) for i in range(20)]; c.rectangle(-600,1470,2400,1200); fill(c,floor); [(c.rectangle(-600,1470+i*84,2400,5),fill(c,'000000',.13)) for i in range(8)]; c.rectangle(-600,1448,2400,24); fill(c,'FFFFFF',.55)
    c.save(); c.rectangle(660,860,300,340); c.clip(); vgrad(c,*win,860,1200); c.restore(); c.rectangle(660,860,300,340); stroke(c,INK,26); c.rectangle(660,860,300,340); stroke(c,'FFF6E4',14); c.move_to(810,860); c.line_to(810,1200); stroke(c,'FFF6E4',10)
    for q in(-1,1): X=810+q*190; c.move_to(X-46,830); c.line_to(X+46,830); c.line_to(X+(34 if q<0 else 46),1240); c.line_to(X-(46 if q<0 else 34),1240); c.close_path(); out(c,curt,7)
    bar(c,590,830,1030,830,10,'8A5230')
    if pic: rr(c,180,900,200,150,8); out(c,'F4E6C8',9); c.move_to(196,1030); c.line_to(256,950); c.line_to(300,1000); c.line_to(326,974); c.line_to(366,1030); c.close_path(); fill(c,'7FA58C')
LSKY=dict(dawn=('3E4A8C','F6A57A'),day=('6FBCE8','EEF6E4'),rain=('5C6C84','A9B8C4'),night=('131C46','3E4E86'),gold=('F2965A','FFE9B0'))
def lane(c,t,m='dawn',sx=0,num=1,gap=620,first=620,hc=('E8B48A','C98FA0','9DB59A','E0C07A','A9B5D0')):
    """long street that scrolls by sx: houses, pavement at GY, lamp posts with numbers"""
    sky(c,*LSKY[m]); (m=='night' and stars(c,t,40)); m in('dawn','gold') and (glow(c,800,1120,620,'FFD9A0',.75),ell(c,800,1180-30*(m=='gold'),86,86),fill(c,'FFF0C0'))
    for i in range(int((sx*.5)//330)-2,int((sx*.5)//330)+6):
        x=i*330-sx*.5; q=random.Random(i); h=q.randint(330,560); cc=mix(hc[i%len(hc)],LSKY[m][0],.25 if m in('day','gold') else .5); c.rectangle(x,1440-h,312,h+40); out(c,cc,7); c.move_to(x-14,1444-h); c.line_to(x+156,1330-h); c.line_to(x+326,1444-h); c.close_path(); out(c,mix('B5563F',LSKY[m][0],.3),7)
        for a in(0,1):
            for b in range(h//190): lit=m in('dawn','night','rain') and q.random()<.35; rr(c,x+50+a*130,1500-h+b*170,76,92,6); out(c,'FFDF9A' if lit else mix('BFE3F2',LSKY[m][0],.35),6)
    c.rectangle(-500,1470,2100,150); fill(c,mix('C9BFB4',LSKY[m][0],.25)); c.rectangle(-500,1620,2100,26); fill(c,mix('E8E0D4',LSKY[m][0],.25)); c.rectangle(-500,1646,2100,1000); fill(c,mix('5A5E6E',LSKY[m][0],.25)); [(c.rectangle(j*260-(sx%260)-260,1780,140,18),fill(c,'FFF3D6',.7)) for j in range(8)]; [(c.move_to(j*180-(sx%180)-180,1470),c.line_to(j*180-(sx%180)-220,1620),c.set_source_rgba(0,0,0,.12),c.set_line_width(5),c.stroke()) for j in range(10)]
    for i in range(0,400):
        x=first+i*gap-sx
        if x>1500: break
        if x>-300:
            on=m in('dawn','night','rain'); on and glow(c,x,930,330,'FFD98A',.5); bar(c,x,1510,x,960,15,'3A4060'); rr(c,x-40,880,80,90,18); out(c,'FFEBA8' if on else 'E6EEF2',8); c.move_to(x-54,884); c.line_to(x,840); c.line_to(x+54,884); c.close_path(); out(c,'3A4060',7)
            if num: rr(c,x-36,1180,72,72,14); out(c,'FFF6E4',6); text(c,str(i+1),50 if i<99 else 36,x,1166 if i<99 else 1176,INK,1,900,ltr=True)
def front(c,x,col='3FA0A8',op=0,n=None): rr(c,x-190,920,380,560,10); out(c,'E9D3B4',9); door(c,x,1500,op,190,430,col,n); rr(c,x-150,1480,300,44,8); out(c,'B8AFA6',7)
# ---- storm shelter (v02)
CAST.update(hux=dict(col='6F8FC4',top='flat',size=1.22),pem=dict(col='F5A742',top='puffs',hair='5A2A1E',size=.66),gran=dict(col='C98BD0',top='bun',size=.86),abel=dict(col='6CC27A',top='tuft',hair='2B1B1A'),cora=dict(col='E8708A',top='braid',hair='3A201A',size=.95),ivo=dict(col='E0B04A',top='bearded',hair='6A4A2E'),juno=dict(col='5CC4C0',top='buns',hair='7A2E1E',size=.74))
def twister(c,x,y,t,s=1,col='3E4658'):
    for i in range(26): k=i/25; w=(30+300*k**1.6)*s; X=x+60*s*math.sin(t*2.2+k*4)*(1-k*.5); ell(c,X,y-760*s*k,w,34*s+20*k); fill(c,mix(col,'8A93A4',.30*k+.18*math.sin(t*9+i*1.3)),.62)
    for i in range(16): a=t*5+i*1.9; r=(90+26*i%150)*s; rr(c,x+r*math.cos(a)-8,y-40*s-(i*34%300)*s+20*math.sin(a),18,12,3); fill(c,'20242E',.8)
def debris(c,t,n=14,a=1,sp=900):
    q=random.Random(3)
    for i in range(n): z=.5+q.random(); x=1300-((q.random()*1500+t*sp*z)%1600); y=500+q.random()*1150+40*math.sin(t*5+i); c.save(); c.translate(x,y); c.rotate(t*6*z+i); (ell(c,0,0,16*z,7*z),fill(c,('6A8A3E','4E6A34','8A6A3E')[i%3],a)) if i%3 else (c.rectangle(-26*z,-5,52*z,10),fill(c,'7A5A3E',a)); c.restore()
def windlines(c,t,a=.35,n=16):
    for i in range(n): y=360+i*87+20*math.sin(i*3); x=1400-((t*1500*(.7+.1*(i%5))+i*331)%1900); c.move_to(x,y); c.curve_to(x+90,y-14,x+170,y+14,x+280,y); c.set_source_rgba(.85,.92,.95,a); c.set_line_width(5); c.set_line_cap(1); c.stroke()
def shelter(c,t,op=1,tw_=.55,tx=250,cols=('232A3A','6E7A62')):
    """hill with a heavy steel door; opening x 560..850, ground 1600; op 1 open .. 0 shut"""
    sky(c,*cols); tw_ and [(ell(c,(i*260+t*60)%1700-300,330+70*math.sin(i*2),300,90),fill(c,'1A202E',.5)) for i in range(7)]; tw_ and twister(c,tx+30*math.sin(t),1480,t,tw_)
    c.move_to(-400,1520); c.curve_to(200,1480,420,1400,520,1180); c.curve_to(640,1000,900,1000,1080,1120); c.line_to(1700,1240); c.line_to(1700,2700); c.line_to(-400,2700); c.close_path(); out(c,'4E6A4A',9); c.rectangle(-500,1590,2300,1200); fill(c,'3E4E40'); c.move_to(-500,1590); c.line_to(1800,1590); stroke(c,INK,7)
    rr(c,505,1100,400,500,16); out(c,'8A929E',10); c.rectangle(560,1160,290,440); out(c,'12151E',8); glow(c,705,1400,260,'FFC46A',.45*op)
    if op<.98: w=290*(1-op*.9); c.move_to(850,1160); c.line_to(850-w,1160-20*op); c.line_to(850-w,1600+20*op); c.line_to(850,1600); c.close_path(); out(c,'A8553E',9); [(c.move_to(850-w*.1,y),c.line_to(850-w*.9,y),c.set_source_rgba(0,0,0,.3),c.set_line_width(8),c.stroke()) for y in(1260,1380,1500)]; ell(c,850-w*.84,1390,13,13); out(c,'E8C25A',6)
    else: c.move_to(852,1160); c.line_to(1000,1120); c.line_to(1000,1660); c.line_to(852,1600); c.close_path(); out(c,'A8553E',9); [(c.move_to(866,y+6),c.line_to(988,y-8),c.set_source_rgba(0,0,0,.3),c.set_line_width(8),c.stroke()) for y in(1260,1380,1500)]; ell(c,976,1390,10,15); out(c,'E8C25A',6)
def cellar(c,t):
    sky(c,'4A3E4A','6A5650'); r=random.Random(5)
    for j in range(20): [(rr(c,-400+i*170+(j%2)*85,-100+j*82,160,72,8),fill(c,mix('6E5652','8A6E62',r.random()),.8)) for i in range(12)]
    c.rectangle(-400,1540,1900,1000); fill(c,'4A3A38'); c.rectangle(-400,1520,1900,24); fill(c,'2E2426'); bar(c,540,-300,540,760,5,'2E2426'); sw=.10*math.sin(t*2.3); c.save(); c.translate(540,760); c.rotate(sw); lantern(c,t,1.7); c.restore()
# ---- painted cat and the clockmaker (v03)
WHO.update(emil=dict(skin='D9B196',hair='C9C4BA',coat='4E5E4A',legs='2E2C30',boot='33261F',hl=.15,beard='D6D2C8'),mira=dict(skin='D2A788',hair='3A2420',coat='8A4A52',legs='3A3440',boot='33261F',hl=.9),post=dict(skin='C99C7E',hair='2A2420',coat='34507A',legs='2A3044',boot='1E1C22',hl=.05),
 baki=dict(skin='B98560',hair='1E1A18',coat='7A6248',legs='2E2C30',boot='33261F',hl=.1,beard='1E1A18'))
CAT=dict(body='7C828C',dark='4A505C',chest='ECE8E0',collar='E0A92E',eye='E8B83A')
def chead(c,x,y,s,t,a=0,mood='calm',mouth=0,col=None,ear=0):
    """cat head three-quarter side, about 60 units wide, facing right"""
    K=col or CAT; lw=2.2 if s<2.4 else 5/s; c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s)
    for q,x0 in((0,-16),(1,8)): shape(c,lambda c:(c.move_to(x0-9,-16),c.curve_to(x0-10-4*ear,-32,x0-6-10*ear,-40+10*ear,x0-2-12*ear,-44+14*ear),c.curve_to(x0+8,-36,x0+12,-26,x0+13,-16),c.close_path()),K['body'] if q else K['dark'],lw)
    shape(c,lambda c:(c.move_to(-28,0),c.curve_to(-30,-22,-8,-28,6,-26),c.curve_to(22,-24,32,-12,33,0),c.curve_to(36,6,36,12,30,15),c.curve_to(18,24,-6,26,-18,20),c.curve_to(-26,14,-28,8,-28,0),c.close_path()),K['body'],lw)
    c.save(); c.move_to(14,3); c.curve_to(22,-2,32,0,34,6); c.curve_to(36,12,30,16,24,17); c.curve_to(14,21,2,20,2,13); c.curve_to(4,7,8,5,14,3); c.close_path(); fill(c,K['chest']); c.restore(); [line(c,[(-14+8*i,-25+abs(i-1)),(-13+8*i,-15)],lw*1.3,K['dark']) for i in range(3)]
    if mood=='sleep' or (t*.23)%1>.97: line(c,[(6,-4),(10,0),(16,0),(20,-4)],lw)
    elif mood=='happy': line(c,[(5,-2),(9,-8),(16,-8),(20,-2)],lw)
    else: shape(c,lambda c:(c.move_to(3,-3),c.curve_to(7,-12-2*(mood=='alert'),17,-13-2*(mood=='alert'),21,-4),c.curve_to(16,3,8,4,3,-3),c.close_path()),K['eye'],lw*.8); ell(c,13,-5,2.2 if mood!='alert' else 4,6); fill(c,'0C0A0C'); ell(c,15,-8,1.5,1.6); fill(c,'FFFFFF')
    shape(c,lambda c:(c.move_to(28,3),c.line_to(35,3),c.line_to(32,7),c.close_path()),'C98A8A',lw*.6); line(c,[(32,7),(31,11),(27,13),(22,11)],lw*.7)
    if mouth>.05: shape(c,lambda c:(c.move_to(24,12),c.curve_to(28,13,31,12,33,10),c.curve_to(34,16+6*mouth,28,20+7*mouth,24,12),c.close_path()),'8A3A40',lw*.7)
    [line(c,[(20,9+3*i),(4,4+7*i)],lw*.35,'F4F2EC',.9) for i in range(3)]; [line(c,[(32,10+2*i),(48,4+7*i)],lw*.35,'F4F2EC',.9) for i in range(3)]; c.restore()
def cat_(c,x,y,s=1,f=1,pose='stand',p=0,t=0,head=(0,0),ha=0,mood='calm',mouth=0,tail=0,col=None,shadow=1,tone=0,ear=0,paw=None):
    """cat from the side, shoulder 66 high; pose stand | walk | run | sit | lie | up (standing on hind legs, paws up); paw = front paw target"""
    K=dict(col or CAT); 
    if tone: K={a:b and mix(b,'1A2440',tone) for a,b in K.items()}
    c.save(); c.translate(x,y); 
    if shadow: ell(c,0,2,62*s,7*s); fill(c,'0A0E16',.28)
    c.scale(f*s,s); lw=2.2; D2=mix(K['body'],'14161E',.30); H_,S_,nk=(-38,-58),(32,-58),(50,-84); g=lambda q,a,h:(a*math.sin(p+q),-max(0,h*math.cos(p+q)))
    if pose in('stand','walk'): A,h=(0,0) if pose=='stand' else (18,11); fl,fr,bl,br=[(x0+g(q,A,h)[0],g(q,A,h)[1]) for x0,q in((30,0),(38,math.pi),(-44,math.pi),(-36,0))]
    elif pose=='run': k=math.sin(p); b=10*abs(math.cos(p)); H_=(-38+5*k,-54-b); S_=(36-4*k,-56-b); nk=(62,-76-b); fl=(46+44*k,-10); fr=(36+36*math.sin(p-.5),-6); bl=(-40-44*k,-6); br=(-32-38*math.sin(p-.5),-6)
    elif pose=='sit': H_,S_,nk=(-22,-24),(14,-66),(26,-92+1.2*math.sin(t*2)); fl,fr,bl,br=(18,0),(26,0),(-2,0),(6,0)
    elif pose=='lie': H_,S_,nk=(-40,-20),(18,-22),(40,-36+1.2*math.sin(t*1.6)); fl,fr,bl,br=(50,-3),(60,-2),(-20,-2),(-10,0)
    elif pose=='up': H_,S_,nk=(-16,-34),(20,-92),(34,-122); fl,fr,bl,br=(62,-110),(66,-98),(-22,0),(-10,0)
    if paw: fr=paw
    w=math.sin(t*2.6)*8; T=(H_[0]-10,H_[1]-4); tl=dict(sit=[T,(T[0]-20,-6),(6,-3+w*.2),(34,-5)],lie=[T,(T[0]-24,-8),(-30,0),(14,-1)],run=[T,(T[0]-26,T[1]-10),(T[0]-54,T[1]-4+w),(T[0]-78,T[1]-12)]).get(pose,[T,(T[0]-20,T[1]-8),(T[0]-26+w*.4,T[1]-38),(T[0]-14+w,T[1]-66)])
    taper(c,tl,[8,7.5,7,4.5],K['dark'],lw)
    def fore(P,c1,dx=0): a=(S_[0]-2+dx,S_[1]+10); m=(L(a[0],P[0],.5)-4,L(a[1],P[1],.5)); (taper(c,[a,m,(P[0]-2,P[1]-5)],[9.5,6.5,5.5],c1,lw),shape(c,lambda c:(c.move_to(P[0]-7,P[1]-8),c.curve_to(P[0]+3,P[1]-11,P[0]+12,P[1]-7,P[0]+12,P[1]),c.line_to(P[0]-7,P[1]),c.close_path()),K['chest'],lw*.9))
    def hind(P,c1,dx=0):
        a=(H_[0]+dx,H_[1]+2)
        if pose in('sit','lie'): taper(c,[a,(H_[0]+16+dx,-20),(H_[0]+12+dx,-7)],[15,13,8],c1,lw)
        else: taper(c,[a,(L(a[0],P[0],.4)+10,L(a[1],P[1],.42)),(L(a[0],P[0],.75)-6,L(a[1],P[1],.72)),(P[0]-2,P[1]-5)],[13,9,5.5,5],c1,lw)
        shape(c,lambda c:(c.move_to(P[0]-7,P[1]-7),c.curve_to(P[0]+3,P[1]-10,P[0]+12,P[1]-6,P[0]+12,P[1]),c.line_to(P[0]-7,P[1]),c.close_path()),K['chest'],lw*.9)
    nk=(nk[0]+head[0],nk[1]+head[1]); hind(bl,D2,-3); fore(fl,D2,-4); M=((H_[0]+S_[0])/2,(H_[1]+S_[1])/2+2); taper(c,[(H_[0]-10,H_[1]),(H_[0]+6,H_[1]),M,(S_[0]-4,S_[1]+2),(S_[0]+10,S_[1]-1)],[12,18,18,20,14],K['body'],lw); c.save(); ell(c,S_[0]+9,S_[1]+10,8,13); fill(c,K['chest']); c.restore()
    [line(c,[(M[0]-16+14*i,M[1]-17),(M[0]-13+14*i,M[1]-3)],3.6,K['dark'],.8) for i in range(3)]; taper(c,[(S_[0]+2,S_[1]-4),((S_[0]+nk[0])/2+2,(S_[1]+nk[1])/2),(nk[0]-6,nk[1]+6)],[14,12,11],K['body'],lw); hind(br,K['body']); fore(fr,K['body'])
    K['collar'] and (line(c,[(nk[0]-18,nk[1]+14),(nk[0]-6,nk[1]+24),(nk[0]+8,nk[1]+22)],5.5,K['collar']),ell(c,nk[0]+1,nk[1]+28,4.5,4.5),fill(c,'F8DA7A')); chead(c,nk[0]+2,nk[1],1.0,t,ha,mood,mouth,K,ear); c.restore()
def pclock(c,x,y,r,t,k=0,col='8A5A3A',kind=0):
    """painted wall clock"""
    if kind==1: shape(c,lambda c:(c.move_to(x-r*1.1,y-r),c.line_to(x,y-r*1.9),c.line_to(x+r*1.1,y-r),c.line_to(x+r*1.1,y+r*1.1),c.line_to(x-r*1.1,y+r*1.1),c.close_path()),col,3)
    elif kind==2: shape(c,lambda c:rr(c,x-r*1.15,y-r*1.2,r*2.3,r*4.2,8),col,3); q=.25*math.sin(t*3+x); line(c,[(x,y+r),(x+r*1.6*math.sin(q),y+r*2.5)],3,'E0B860'); ell(c,x+r*1.6*math.sin(q),y+r*2.5,r*.28,r*.28); fill(c,'E0B860')
    else: ell(c,x,y,r*1.18,r*1.18); fill(c,col); ell(c,x,y,r*1.18,r*1.18); stroke(c,LN,3)
    ell(c,x,y,r,r); fill(c,'EFE6CF'); ell(c,x,y,r,r); stroke(c,LN,2.4); [line(c,[(x+r*.82*math.sin(a),y-r*.82*math.cos(a)),(x+r*.94*math.sin(a),y-r*.94*math.cos(a))],2) for a in[math.pi/6*i for i in range(12)]]; a=t*.5+k; line(c,[(x,y),(x+r*.7*math.sin(a),y-r*.7*math.cos(a))],3.2); line(c,[(x,y),(x+r*.45*math.sin(k*1.7),y-r*.45*math.cos(k*1.7))],4.4)
def workshop(c,t,night=0,win='snow',dy=110):
    def bg(c):
        wash(c,('wsw',night),-300,-200,1700,1750,'2E2A30' if night else '5E4E3C','5A4838' if night else 'B89A70',16); wash(c,('wsf',night),-300,1500,1700,700,'241E1E' if night else '4E3A2C','4E3A2C' if night else '8A6A4A',19); [line(c,[(-300,1540+i*62),(1400,1540+i*62)],2.4,LN,.35) for i in range(9)]; line(c,[(-300,1500),(1400,1500)],9,'2A201C')
    bg(c)
    for i,(x,y,r,kd) in enumerate(((120,520,58,0),(300,470,44,1),(470,560,66,0),(150,760,46,2),(330,720,52,0),(500,790,40,1),(900,470,62,1),(1010,660,42,0),(720,500,40,2))): pclock(c,x,y+dy,r,t,i*.9,('8A5A3A','6E4632','A0703E')[i%3],kd)
    night and tint(c,'141A30',.34)
def pdoor(c,x,y,op=0,w=230,h=520,col='4E6A62',lit='8CA0B8'):
    shape(c,lambda c:rr(c,x-w/2-22,y-h-22,w+44,h+22,4),'3A2A22',4); c.rectangle(x-w/2,y-h,w,h); fill(c,lit if op>.03 else col)
    return shape(c,lambda c:(c.move_to(x-w/2,y-h),c.line_to(x-w/2+w*(1-.85*op),y-h),c.line_to(x-w/2+w*(1-.85*op),y+18*op),c.line_to(x-w/2,y),c.close_path()),col,5)
def bench_(c,x0,x1,y): 
    for x in(x0+30,x1-30): shape(c,lambda c:c.rectangle(x-16,y,32,300),'4E3628',3)
    shape(c,lambda c:rr(c,x0,y-26,x1-x0,34,5),'7A5638',5)
def snowstreet(c,t,lit=1,fire=0):
    """night street in the snow with the clock shop (door x 760, upstairs window x 760 y 820)"""
    def bg(c): town(c,0); c.rectangle(-300,1480,1700,900); fill(c,'8496B0'); r=random.Random(4); [(ell(c,r.uniform(-200,1200),1500+i*13,r.uniform(60,160),8+i*.2),fill(c,'C4D0DE',.35)) for i in range(46)]
    still(c,'sst',bg); wash(c,'shop',520,560,490,950,'3E4452','6A6A72',23); shape(c,lambda c:(c.move_to(480,580),c.line_to(765,340),c.line_to(1050,580),c.close_path()),'D8E0EA',5); line(c,[(520,560),(520,1510)],4); line(c,[(1010,560),(1010,1510)],4)
    up='FFB04A' if fire else 'F4CF86'; (lit or fire) and glow(c,765,800,420,up,.35+.15*fire*math.sin(t*9)); shape(c,lambda c:c.rectangle(680,700,170,200),up if lit or fire else '28303E',6); line(c,[(765,700),(765,900)],5); line(c,[(680,800),(850,800)],5); shape(c,lambda c:c.rectangle(560,1170,150,210),'F4CF86' if lit else '28303E',6); pclock(c,635,1275,44,t*.2,1); shape(c,lambda c:rr(c,560,1010,410,90,6),'E0A92E',4); text(c,'CLOCKS',62,765,1000,'2A2018',1,900,ltr=True)

def seat_(c,x,y,s=1,col='7A3E36'):
    """painted armchair facing right, seat height 150*s"""
    c.save(); c.translate(x,y); c.scale(s,s); shape(c,lambda c:(c.move_to(-95,0),c.line_to(-110,-300),c.curve_to(-110,-345,-45,-345,-42,-300),c.line_to(-38,-118),c.line_to(80,-118),c.line_to(84,0),c.close_path()),col,5); shape(c,lambda c:rr(c,-60,-128,146,40,14),mix(col,'FFFFFF',.14),4); [shape(c,lambda c:c.rectangle(q,-4,16,26),'2E201A',3) for q in(-88,62)]; c.restore()
# ---- the worst guard dog (v04)
P.update(otis=dict(top='E0703A',cut='plain',hair='curly',haircol='2B1B1A',hat='none',glasses=1,shoe='2F5D8A',skin='A8754A',size=1.02),bea=dict(top='3FA07A',cut='dress',trim='FFE27A',hair='bun',haircol='3A201A',hat='none',shoe='E2574C',skin='C98F62'),
 mort=dict(top='8A9A5A',cut='plain',hair='none',hat='cap',beard='C9C4BA',shoe='5A3A28',skin='F3CBA0'),nell=dict(top='F7C8D8',cut='plain',hair='pigtails',haircol='2B1B1A',trim='FFD94A',hat='none',shoe='FFFFFF',skin='B87A4E',size=.5))
BIG=('8E96A8','6E7688','4A5064')
def livingroom(c,t,night=0,wall='F2C9A0',floor='A8704A',win=1):
    c.rectangle(-600,-600,2400,2200); fill(c,wall); [(ell(c,-540+i*120+(j%2)*60,-500+j*120,13,13),fill(c,'FFFFFF',.28)) for i in range(20) for j in range(17)]; c.rectangle(-600,1470,2400,1300); fill(c,floor); [(c.rectangle(-600,1470+i*84,2400,5),fill(c,'000000',.13)) for i in range(9)]; c.rectangle(-600,1446,2400,26); fill(c,'FFF6E4')
    if win: c.save(); c.rectangle(90,820,300,360); c.clip(); vgrad(c,*(('131C46','43588E') if night else ('7FC8F0','EAF7E4')),820,1180); (night and (stars(c,t,1),moon(c,300,900,34))) or cloud(c,(t*12+150)%600,960,.5); c.restore(); c.rectangle(90,820,300,360); stroke(c,INK,26); c.rectangle(90,820,300,360); stroke(c,'FFFDF4',14); c.move_to(240,820); c.line_to(240,1180); stroke(c,'FFFDF4',9)
    rr(c,-400,1650,1900,26,8); fill(c,'000000',.05); ell(c,560,1680,520,60); fill(c,'D9605A',.55); ell(c,560,1680,420,44); fill(c,'F2A08A',.5)
def crib(c,x,y,front=1,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    if not front: rr(c,-170,-170,340,70,20); out(c,'FFFFFF',7); rr(c,-180,-330,360,24,8); out(c,'E8C9A0',7); [bar(c,-160+40*i,-310,-160+40*i,-170,7,'E8C9A0') for i in range(9)]
    else: rr(c,-190,-280,380,26,8); out(c,'F4DDB8',7); rr(c,-190,-90,380,30,8); out(c,'F4DDB8',7); [bar(c,-170+42.5*i,-258,-170+42.5*i,-90,8,'F4DDB8') for i in range(9)]; [(bar(c,q*180,-300,q*180,-10,18,'E8C9A0'),ell(c,q*180,0,14,14),out(c,'8A5230',6)) for q in(-1,1)]
    c.restore()
def sofa(c,x,y,col='5B8FB0'): rr(c,x-300,y-330,600,260,50); out(c,col,9); rr(c,x-270,y-170,540,110,30); out(c,mix(col,'FFFFFF',.18),8); [(rr(c,x+q*300-50,y-240,100,220,40),out(c,col,9)) for q in(-1,1)]; [bar(c,x+q*240,y-20,x+q*240,y,16,'6B4530') for q in(-1,1)]
def leaf1(c,x,y,a=0,s=1): c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); c.move_to(-40,0); c.curve_to(-20,-34,24,-30,44,0); c.curve_to(24,26,-20,26,-40,0); out(c,'E08A3A',6); c.move_to(-54,4); c.line_to(30,0); stroke(c,'9A4E22',5); c.restore()
def shiver(u,a=4,f=46): return a*math.sin(u*f)
# ---- the night baker (v05)
WHO.update(anton=dict(skin='D9AE90',hair='4A4038',coat='E4DCC8',legs='4A4A55',boot='2E2420',hl=.05,beard='5A4E44'),ines=dict(skin='C99474',hair='241A1C',coat='2F7A78',legs='D4DCE0',boot='E6E8EA',hl=.55),milo=dict(skin='D9AE90',hair='B5622B',coat='8FB0C8',legs='8FB0C8',boot='E6E8EA',hl=.1),
 greta=dict(skin='DDB79C',hair='D8D4CC',coat='9A86A8',legs='9A86A8',boot='C0B8C8',hl=.3))
def smiley(c,x,y,r,k=1,ex=None,col='FFFFFF',lw=None,a=.95):
    """smile drawn with a finger, k 0..1 = how far; ex hat | umbrella | glasses | scarf"""
    lw=lw or r*.13; c.save(); c.set_line_cap(1); c.set_source_rgba(*hx(col),a); c.set_line_width(lw); q=cl(k/.5); q>0 and (c.new_sub_path(),c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*q),c.stroke())
    for i,sx in enumerate((-1,1)): cl((k-.5-.1*i)/.1)>0 and (c.move_to(x+sx*r*.35,y-r*.35),c.line_to(x+sx*r*.35,y-r*.35+r*.24*cl((k-.5-.1*i)/.1)),c.stroke())
    q=cl((k-.7)/.3); q>0 and (c.new_sub_path(),c.arc_negative(x,y+r*.02,r*.58,math.pi*.88,math.pi*(.88-.76*q)),c.stroke())
    if k>=1 and ex=='hat': c.move_to(x-r*.9,y-r*.9); c.line_to(x+r*.9,y-r*.9); c.stroke(); c.rectangle(x-r*.5,y-r*1.6,r,r*.7); c.stroke()
    if k>=1 and ex=='umbrella': c.new_sub_path(); c.arc(x,y-r*1.3,r*1.1,math.pi,2*math.pi); c.close_path(); c.stroke()
    if k>=1 and ex=='glasses': [(c.new_sub_path(),c.arc(x+q*r*.36,y-r*.24,r*.26,0,2*math.pi),c.stroke()) for q in(-1,1)]; c.move_to(x-r*.1,y-r*.24); c.line_to(x+r*.1,y-r*.24); c.stroke()
    if k>=1 and ex=='scarf': c.move_to(x-r*.8,y+r*1.1); c.curve_to(x-r*.3,y+r*1.35,x+r*.3,y+r*1.35,x+r*.8,y+r*1.1); c.stroke(); c.move_to(x+r*.5,y+r*1.25); c.line_to(x+r*.7,y+r*1.9); c.stroke()
    c.restore()
def bakery(c,t,lit=1,wx='clear',inside=None,sm=(1,None),sky_=('0E1526','33435E'),ground='161E2E',open_=0):
    """bakery front on a narrow street; window x 250..650, y 980..1340; door x 830"""
    def bg(c): psky(c,0,*sky_,2,8,contrast=1.3); wash(c,('bl',ground),-320,520,460,1000,'1C2638','3A465E',51); wash(c,('br',ground),960,620,500,900,'202B3E','3E4A62',52); wash(c,('bm',ground),130,420,850,1100,'4A3E44','7A6A68',53); c.move_to(90,430); c.line_to(555,170); c.line_to(1020,430); c.close_path(); fill(c,'2A2630'); wash(c,('bg',ground),-300,1500,1700,900,ground,mix(ground,'FFFFFF',.28),54); r=random.Random(3); [(ell(c,r.uniform(-100,1180),1520+i*9,r.uniform(20,46),7+i*.16),c.set_source_rgba(*hx('0E1422'),.22),c.set_line_width(3),c.stroke()) for i in range(70)]
    still(c,('bak',ground,sky_),bg); panes(c,((250,560,110,150),(700,560,110,150),(-60,800,80,120),(1040,880,70,110)),t,0)
    lit and glow(c,450,1180,760,'FFC66A',.55); c.save(); c.rectangle(250,980,420,360); c.clip(); c.rectangle(250,980,420,360); fill(c,'E8B868' if lit else '20283A'); 
    if lit: glow(c,460,1060,300,'FFF0C0',.7); [line(c,[(250,y),(670,y)],9,'8A5A38') for y in(1090,)]; [(ell(c,290+62*i,1070,30,17),fill(c,'B5743F'),ell(c,290+62*i,1066,22,9),fill(c,'D9A060')) for i in range(7)]; inside and inside(c)
    c.restore(); c.rectangle(250,980,420,360); stroke(c,'2E1E1A',20); sm and smiley(c,560,1190,52,sm[0],sm[1]); [(c.move_to(212+i*82,930),c.line_to(212+(i+1)*82,930),c.line_to(206+(i+1)*84,1000),c.line_to(206+i*84,1000),c.close_path(),fill(c,('B5483E','E8DCC4')[i%2])) for i in range(6)]; shape(c,lambda c:rr(c,250,830,420,84,6),'2E2A30',4); text(c,'BAKERY',64,460,818,'F2C46A' if lit else '8A8478',1,900,ltr=True); pdoor(c,830,1510,open_,190,440,'6A3E30','FFD98A'); c.rectangle(-300,1502,1700,8); fill(c,'0E1422',.6)
    if wx=='rain': rain(c,t,150)
    if wx=='snow': fall(c,t,('FFFFFF',),110,150,10)
    if wx=='leaf': fall(c,t,('F4C0D0','F8DCE4','E8A0B8'),34,150,12)
def ward(c,t,night=1,sm=None):
    """hospital room, window x 620..1000"""
    wash(c,('wd',night),-300,-200,1700,1750,'3A4E5E' if night else '9AB4B8','6A8490' if night else 'DCE8E4',56); wash(c,('wdf',night),-300,1500,1700,700,'2A3A48' if night else '8AA0A4','4A6070' if night else 'BCCCCA',57); line(c,[(-300,1500),(1400,1500)],8,'2A3A48'); c.save(); c.rectangle(600,720,400,460); c.clip(); psky(c,t,*(('0E1526','33435E') if night else ('F0B080','FFF0D0')),seed=2); night and rain(c,t,60); c.set_source_rgba(.85,.92,.96,.16); c.paint(); sm and sm(c); c.restore(); c.rectangle(600,720,400,460); stroke(c,'DCE4E4',24); line(c,[(600,1180),(1000,1180)],10,'2A3A48')
def hbed(c,who,x,y,u,eye=1,brow=.5,smile=0,tilt=-.3,cast=0):
    """hospital bed, head on the left, x = left end"""
    shape(c,lambda c:rr(c,x,y-470,34,470,10),'C8D4D8',4); shape(c,lambda c:rr(c,x+20,y-170,700,60,8),'A8B8BE',4); shape(c,lambda c:rr(c,x+24,y-230,690,70,26),'F2F4F2',4); shape(c,lambda c:(c.move_to(x+40,y-230),c.line_to(x+60,y-400),c.curve_to(x+70,y-430,x+120,y-430,x+150,y-400),c.line_to(x+230,y-230),c.close_path()),'FFFFFF',4); [line(c,[(q,y-110),(q,y)],12,'A8B8BE') for q in(x+70,x+680)]
    c.save(); c.translate(x+170,y-400); c.rotate(tilt); head(c,who,0,0,.62,u,1,eye=eye,wind=0,brow=brow,smile=smile,look=(.5,0)); c.restore(); b=4*math.sin(u*1.8); shape(c,lambda c:(c.move_to(x+170,y-170),c.curve_to(x+160,y-330-b,x+260,y-330-b,x+380,y-300-b),c.curve_to(x+560,y-280,x+660,y-290,x+716,y-240),c.line_to(x+722,y-120),c.line_to(x+172,y-120),c.close_path()),'8FB4C0',5)
# ---- one chair (v06)
P.update(remy=dict(top='3F8FC9',cut='overall',trim='F0A030',hair='curly',haircol='8A3A1E',hat='none',shoe='E2574C',skin='F3CBA0',size=.92),odile=dict(top='F2C14E',cut='dress',trim='B5485E',hair='bun',haircol='F4F4F4',hat='none',glasses=1,shoe='7A4A3A',skin='E9BD8E',size=.92),
 finch=dict(top='5A6070',cut='suit',trim='8A2E3A',hair='short',haircol='4A4A52',hat='none',glasses=1,shoe='1E1A1C',skin='F0C9A2',size=1.1),tula=dict(top='8A5BB5',cut='hoodie',trim='F7C8D8',hair='long',haircol='1E1A24',hat='none',shoe='FFFFFF',skin='D9A273',size=.9),
 pete=dict(top='D9423D',cut='plain',hat='cap',beard='5A3A22',shoe='2B2F4A',skin='C98F62'))
def ochair(c,x,y,s=1,col='B5743F',f=1,wob=0,kind=0,patch=0):
    """wooden chair facing f, seat at 118*s"""
    c.save(); c.translate(x,y); c.rotate(wob); c.scale(s*f,s)
    if kind==1: rr(c,-74,-330,40,230,18); out(c,col,8); rr(c,-76,-140,160,50,22); out(c,mix(col,'FFFFFF',.15),8); bar(c,0,-90,0,-14,20,'8A8E98'); bar(c,-60,-6,60,-6,14,'8A8E98')
    elif kind==2: c.move_to(-90,-270); c.line_to(60,-10); c.move_to(70,-150); c.line_to(-70,-6); stroke(c,INK,22); c.move_to(-90,-270); c.line_to(60,-10); c.move_to(70,-150); c.line_to(-70,-6); stroke(c,'E8C9A0',12); c.move_to(-86,-262); c.curve_to(-60,-90,0,-90,72,-148); c.line_to(66,-128); c.curve_to(0,-60,-70,-70,-98,-250); c.close_path(); out(c,col,7)
    else:
        bar(c,54,-110,62,0,13,col); bar(c,-44,-110,-52,0,13,mix(col,'000000',.2)); bar(c,-62,-110,-76,-320,14,col); bar(c,-62,-110,-66,0,14,col); [bar(c,-70,q,-60+8,q+2,1,col) for q in()]; rr(c,-84,-318,22,120,8); out(c,mix(col,'FFFFFF',.15),7); rr(c,-76,-130,150,24,8); out(c,mix(col,'FFFFFF',.10),8)
        if patch: c.save(); c.translate(60,-60); c.rotate(.05); rr(c,-16,-16,32,30,5); out(c,'D9D9DC',6); c.restore(); c.move_to(-70,-250); c.line_to(-88,-270); c.move_to(-88,-250); c.line_to(-70,-270); stroke(c,'E8E4DC',7)
    c.restore()
CSKY2=dict(grey=('8A96A4','D0D6DA'),day=('6FBCE8','F2F4E0'),rain=('5C6878','A0ACB6'),night=('1A2250','5A5A96'),gold=('F29A5A','FFE6B0'))
def corner(c,t,m='grey',k=0,lights_=0,name=0):
    """empty street corner that becomes a cafe; k 0 ruin .. 1 painted"""
    sky(c,*CSKY2[m]); m=='night' and stars(c,t,30); dim={'night':.35,'rain':.15,'grey':.06}.get(m,0); M=lambda a:mix(a,'1E2440',dim)
    for x,h,cc in((-120,760,'A8A4B8'),(930,640,'B8A898')): c.rectangle(x,1500-h,300,h); out(c,M(cc),8); [(rr(c,x+40+110*i,1560-h+150*j,70,90,6),out(c,M('FFE2A0' if m=='night' else 'C8D8E0'),6)) for i in(0,1) for j in range(3)]
    w=mix('A09A94','F2D9A8',k); c.rectangle(140,820,800,690); out(c,M(w),10); q=random.Random(6); [(rr(c,160+q.randint(0,700),840+q.randint(0,600),60,26,4),fill(c,M('7E7872'),.5*(1-k))) for _ in range(26)]
    rr(c,200,1040,330,300,8); out(c,M(mix('4A4E58','BFE3F2',k)),10)
    if k<.5: [(c.save(),c.translate(365,1120+80*i),c.rotate((-.08,.06,-.04)[i]),rr(c,-190,-20,380,40,4),out(c,M('9A7A56'),7),c.restore()) for i in range(3)]
    else: c.move_to(365,1040); c.line_to(365,1340); stroke(c,M('FFF6E4'),10); glow(c,365,1200,260,'FFE0A0',.5*(m in('night','gold')))
    c.save(); door(c,780,1500,0,200,420,M(mix('6A625C','3FA0A8',k))); c.restore()
    if k>.4: [(c.move_to(120+i*84,930),c.line_to(204+i*84,930),c.line_to(210+i*86,1020),c.curve_to(190+i*86,1044,140+i*86,1044,118+i*86,1020),c.close_path(),out(c,M(('E2574C','FFF6E4')[i%2]),6)) for i in range(10)]
    if name: rr(c,230,800,620,112,16); out(c,M('2F5D5A'),8); text(c,'ONE CHAIR CAFE',66,540,794,'FFE9A8',1,900,ltr=True)
    c.rectangle(-500,1500,2100,1100); fill(c,M('C4BCB0')); c.move_to(-500,1500); c.line_to(1600,1500); stroke(c,INK,7); [(c.move_to(j*190-100,1500),c.line_to(j*190-190,1900),c.set_source_rgba(0,0,0,.10),c.set_line_width(5),c.stroke()) for j in range(9)]
    if lights_: lightstring(c,-40,820,1120,820,t,80,11)
    if m=='rain': rain(c,t,140)
def sign_(c,x,y,ls,sz=46,w=None,col='FFF6E4',ink=INK,h0=230): w=w or max(tw(l,sz) for l in ls)+50; h=sz*1.25*len(ls)+30; bar(c,x,y,x,y-h0,12,'8A5A38'); rr(c,x-w/2,y-h0-h,w,h,14); out(c,col,8); [text(c,l,sz,x,y-h0-h+4+sz*1.25*i,ink,1,900,ltr=True) for i,l in enumerate(ls)]
def teapot(c,x,y,s=1,col='5B8FB0'): c.save(); c.translate(x,y); c.scale(s,s); c.move_to(40,-40); c.line_to(80,-64); stroke(c,INK,24); c.move_to(40,-40); c.line_to(78,-62); stroke(c,col,12); ell(c,-50,-36,24,24); stroke(c,INK,18); ell(c,-50,-36,24,24); stroke(c,col,8); ell(c,0,-36,50,38); out(c,col,7); ell(c,0,-78,11,9); out(c,'F5C83A',5); c.restore()
def sitp(c,who,u,x,y,s=1,f=1,**k): act(c,'fig',who,u,x,y,s,face=f,sit=1,**k)
# ---- first day back (v07)
P.update(gil=dict(top='E86A5A',cut='suit',trim='2F8F83',hair='short',haircol='6A3A1E',hat='none',shoe='2B2F4A',skin='F3CBA0'),priya=dict(top='3F9F8F',cut='dress',trim='F5C83A',hair='long',haircol='1E1614',hat='none',shoe='7A3B5A',skin='C98F62'),
 knut=dict(top='5B74C9',cut='suit',trim='F0A030',hair='spiky',haircol='E8C46A',hat='none',glasses=1,shoe='2B2F4A',skin='F9DEC0'),wanda=dict(top='8A5BB5',cut='dress',trim='FFF3D6',hair='curly',haircol='C0452B',hat='none',shoe='2B2F4A',skin='F0C9A2'),
 mabel=dict(top='F5B82E',cut='apron',trim='3FA0D8',hair='bun',haircol='B9BECB',hat='none',shoe='E2574C',skin='8A5A3A',size=.94),chief=dict(top='2F3B57',cut='suit',trim='E2574C',hair='short',haircol='9A9AA4',beard='9A9AA4',hat='none',shoe='F28BB0',skin='E9BD8E',size=1.1))
for _w in('gil','priya','knut','wanda','chief'): P['z'+_w]=dict(P[_w],skin='A8C08E',top=mix(P[_w]['top'],'6E7A70',.45))
ZP=((118,-4),(146,12))
def office(c,t,m='day',clock='08:47',desks=1,plant=1):
    c.rectangle(-600,-600,2400,2200); fill(c,'D4DDE6'); c.rectangle(-600,1450,2400,1200); fill(c,'8A98AC'); [(c.move_to(-600+i*220,1450),c.line_to(-800+i*260,2300),c.set_source_rgba(0,0,0,.08),c.set_line_width(5),c.stroke()) for i in range(13)]
    c.save(); c.rectangle(40,760,1000,420); c.clip(); vgrad(c,*(('8FB4D8','F6D8B0') if m=='day' else ('4A5A8C','E8A078')),760,1180); q=random.Random(5); [(c.rectangle(x,1180-h,90,h),fill(c,mix('7C90AC','C8D4E0',q.random()))) for x in range(40,1040,96) for h in(q.randint(90,300),)]; c.restore(); c.rectangle(40,760,1000,420); stroke(c,INK,24); c.rectangle(40,760,1000,420); stroke(c,'F4F6F8',13); [(c.move_to(40+250*i,760),c.line_to(40+250*i,1180),stroke(c,'F4F6F8',10)) for i in(1,2,3)]
    [(rr(c,x-130,470,260,34,10),out(c,'FFFDF0',7),glow(c,x,520,300,'FFFFFF',.35)) for x in(240,840)]; clock and (rr(c,420,560,240,116,16),out(c,'20263A',8),text(c,clock,70,540,546,'FF6A4A',1,900,ltr=True))
def odesk(c,x,y,f=1,scr='5BA0D8',txt=None,w=430):
    """desk with a computer; the screen faces -f"""
    [bar(c,x+q*w*.42,y,x+q*w*.42,y-170,14,'6A7488') for q in(-1,1)]; rr(c,x-w/2,y-194,w,28,8); out(c,'F0E4D0',8); c.save(); c.translate(x+f*70,y-196); bar(c,0,0,0,-40,14,'4A5268'); rr(c,-120,-240,240,200,14); out(c,'2A3044',8); rr(c,-104,-224,208,160,6); fill(c,scr); txt and [text(c,l,z,0,-214+46*i,cc,1,900,ltr=True) for i,(l,z,cc) in enumerate(txt)]; c.restore(); rr(c,x-f*120-70,y-212,140,18,6); out(c,'C8CED8',6)
def swivel(c,x,y,col='E0704A'): bar(c,x,y-8,x,y-110,16,'4A5268'); bar(c,x-56,y,x+56,y,13,'4A5268'); rr(c,x-76,y-138,150,30,12); out(c,col,8); rr(c,x-104,y-340,34,220,14); out(c,col,8)
def radio(c,x,y,s=1,t=0,on=1):
    c.save(); c.translate(x,y-(6*abs(math.sin(t*9)) if on else 0)); c.scale(s,s); bar(c,40,-130,86,-216,6,'8A8E98'); rr(c,-96,-130,192,130,20); out(c,'E2574C',8); [(ell(c,q*50,-54,34+(3*math.sin(t*18) if on else 0),34),out(c,'2A2F45',7),ell(c,q*50,-54,14,14),fill(c,'8A94A8')) for q in(-1,1)]; rr(c,-50,-120,100,24,6); out(c,'FFE9A8',5); c.restore()
def cart(c,x,y): [(ell(c,x+q*80,y-14,18,18),out(c,'2A2F45',7)) for q in(-1,1)]; rr(c,x-120,y-70,240,34,8); out(c,'5B9AC8',8); rr(c,x-110,y-230,90,160,12); out(c,'F5C83A',8); bar(c,x-120,y-60,x-120,y-310,12,'8A94A8'); bar(c,x+112,y-60,x+112,y-230,12,'8A94A8'); rr(c,x-10,y-236,130,26,6); out(c,'8A94A8',6); bar(c,x-70,y-230,x-40,y-430,9,'C98A4E')
# ---- canyon bridge (v08)
def _shat(c,k,t,w,i): ell(c,0,-34,96,20); out(c,k['hat'],8); c.move_to(-50,-38); c.curve_to(-46,-104,46,-104,50,-38); c.close_path(); out(c,k['hat'],8); c.move_to(-50,-50); c.line_to(50,-50); stroke(c,mix(k['hat'],'201838',.45),11)
TU.TOPF.update(shat=_shat)
CAST.update(kip=dict(col='F0C04A',top='shat',hat='3F8FC9',size=1.06),kipn=dict(col='F0C04A',top='tuft',hair='7A3B22',size=1.06),ada=dict(col='4FAE8A',top='shat',hat='F4EFE2',size=1.02),noa=dict(col='F27A9A',top='shat',hat='F5C83A',size=.70),bron=dict(col='8A7AD0',top='shat',hat='B5483E',size=1.16),lio=dict(col='5CB8E0',top='shat',hat='E08A3A'),sude=dict(col='E88A5A',top='shat',hat='7AC46A',size=.95),kipnoa=dict(col='F0C04A',top='shat',hat='F5C83A',size=1.06))
def deck(x,sag=70,sw=0,tl=0): return 1500+sag*(1-min(1,((x-540)/760)**2))+sw*math.sin(x*.006+sw*.02)+tl*(x-540)*.1
def canyon(c,t,st=0,m='noon',lx=-170,rx=1250):
    """deep canyon with a cliff on both sides; st 0..1 = sandstorm comes from the left; lx / rx = cliff edges"""
    sky(c,*(('3FA0E0','FFE9C0') if m=='noon' else ('E8603A','FFD08A') if m=='dusk' else ('1A2050','5A4A8A'))); m=='night' and stars(c,t,50); m!='night' and sun(c,800,380,70,t,'FFE08A',0)
    for i,(y,cc) in enumerate(((1250,'D9A080'),(1340,'C07E62'))):
        cc=mix(cc,'2A2450',.55 if m=='night' else 0); c.move_to(-400,2600); x=-400
        for j in range(9): h=(60,190,120,240,90,170,210,80,150)[(j+i*3)%9]; c.line_to(x,y-h); c.line_to(x+190,y-h); x+=230; c.line_to(x-20,y)
        c.line_to(1700,2600); c.close_path(); fill(c,cc)
    p=C.LinearGradient(0,1400,0,2300); p.add_color_stop_rgba(0,*hx('A85A48'),0); p.add_color_stop_rgba(.35,*hx('7A3E50'),.9); p.add_color_stop_rgba(1,*hx('2E1E4A'),1); c.set_source(p); c.rectangle(-500,1380,2200,1300); c.fill()
    if st>0:
        X=L(-900,1500,st)
        for i in range(34): q=random.Random(i); yy=300+i*52; w=q.randint(190,330); ell(c,X-420+150*q.random()+30*math.sin(t*2+i),yy%1900+200,w*1.9,w*.8); fill(c,mix('C98A4E','8A5230',q.random()),.55)
        p=C.LinearGradient(X-500,0,X+350,0); p.add_color_stop_rgba(0,*hx('B87A48'),.55); p.add_color_stop_rgba(1,*hx('B87A48'),0); c.set_source(p); c.rectangle(-600,-300,2400,2900); c.fill()
    for s,e in((-1,lx),(1,rx)):
        c.move_to(e,1500); q=random.Random(s+5); y=1500; x=e
        while y<2500: y+=90; x=e+s*q.randint(0,60); c.line_to(x,y)
        c.line_to(e+s*1400,2500); c.line_to(e+s*1400,1500); c.close_path(); cc=mix('C8744E','2A2450',.5 if m=='night' else 0); out(c,cc,9); c.move_to(e+s*16,1516); c.line_to(e+s*1400,1516); c.set_source_rgba(1,.85,.6,.5); c.set_line_width(20); c.stroke()
def ropebridge(c,t,x0=-170,x1=1250,sag=70,sw=0,gone=(),tl=0,cut=0,front=0):
    """planks and ropes; gone = missing plank numbers; cut 1 = near rope snapped"""
    d=lambda x:deck(x,sag,sw,tl); N=int((x1-x0)/58)
    if not front:
        c.move_to(x0,d(x0)-170); [c.line_to(x,d(x)-190) for x in range(int(x0),int(x1)+20,20)]; stroke(c,INK,16); c.move_to(x0,d(x0)-170); [c.line_to(x,d(x)-190) for x in range(int(x0),int(x1)+20,20)]; stroke(c,'C9A064',8)
        for i in range(N+1):
            x=x0+i*58; i%2==0 and bar(c,x,d(x)-190,x,d(x),5,'C9A064')
            if i not in gone: c.save(); c.translate(x+28,d(x+28)+4); c.rotate((d(x+58)-d(x))/58); rr(c,-25,-10,50,26,5); out(c,('A8704A','B57C52','9A6440')[i%3],7); c.restore()
    elif not cut:
        c.move_to(x0,d(x0)-150); [c.line_to(x,d(x)-164) for x in range(int(x0),int(x1)+20,20)]; stroke(c,INK,18); c.move_to(x0,d(x0)-150); [c.line_to(x,d(x)-164) for x in range(int(x0),int(x1)+20,20)]; stroke(c,'DDB472',10); [bar(c,x0+i*116+20,d(x0+i*116)-164,x0+i*116+20,d(x0+i*116)+14,6,'DDB472') for i in range(N//2+1)]
def sandblow(c,t,a=.5,n=60):
    q=random.Random(9); c.set_line_cap(1)
    for i in range(n): z=.5+q.random(); x=(q.random()*1500+t*1500*z)%1500-200; y=q.random()*1900+20*math.sin(t*6+i); c.move_to(x,y); c.line_to(x+60*z,y-4); c.set_source_rgba(.98,.84,.6,a*z*.7); c.set_line_width(4*z); c.stroke()
# ---- the quiet one (v09)
P.update(fern=dict(top='5E9A7A',cut='hoodie',trim='F2E4C4',hair='long',haircol='B5622B',hat='none',glasses=1,shoe='F2F2E8',skin='F9DEC0'),abe=dict(top='4C6FB5',cut='plain',hair='short',haircol='1E1614',hat='none',shoe='E2574C',skin='8A5A3A',size=1.02),
 yara=dict(top='E8506A',cut='dress',trim='F5C83A',hair='curly',haircol='2B1B1A',hat='none',shoe='F5C83A',skin='D9A273'))
def battery(c,x,y,p,s=1,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-90,-44,180,88,16); out(c,'FFFFFF',8); rr(c,92,-18,16,36,5); out(c,'FFFFFF',7); w=164*cl(p); w>6 and (rr(c,-82,-36,w,72,10),fill(c,'E2574C' if p<.25 else 'F5B82E' if p<.55 else '5BC06A')); text(c,f'{int(round(p*100))}%',50,0,-54,INK,1,900,ltr=True); c.restore()
def balloon(c,x,y,col,t,i=0): x+=10*math.sin(t*1.5+i); c.move_to(x,y+70); c.curve_to(x+14,y+150,x-14,y+220,x,y+300); stroke(c,INK,4); ell(c,x,y,56,68); out(c,col,7); ell(c,x-18,y-24,12,18); fill(c,'FFFFFF',.5)
def partyroom(c,t,loud=1):
    livingroom(c,t,1,'8A6BB5','5A4470'); lightstring(c,-60,640,1140,640,t,90,10); [balloon(c,x,y,cc,t,i) for i,(x,y,cc) in enumerate(((90,620,'F5C83A'),(980,660,'E2574C'),(900,560,'3FA0D8')))]
    if loud: [glow(c,540+420*math.sin(t*1.6+i*2.1),1000+200*math.cos(t*1.1+i),420,cc,.22) for i,cc in enumerate(('FF7FA8','7FE0FF','FFD24A'))]
def ccat(c,x,y,s=1,f=1,t=0,col='E0A04A',mood='happy',lie_=0):
    """classic cat, sitting or lying"""
    c.save(); c.translate(x,y); c.scale(s*f,s); q=8*math.sin(t*2)
    c.move_to(-60,-20); c.curve_to(-120,-20,-130,-90+q,-96,-110+q); stroke(c,INK,30); c.move_to(-60,-20); c.curve_to(-120,-20,-130,-90+q,-96,-110+q); stroke(c,col,17)
    if lie_: ell(c,-10,-42,86,44); out(c,col,8); hx_,hy=66,-70
    else: c.move_to(-66,0); c.curve_to(-80,-90,-20,-140,20,-140); c.curve_to(50,-120,56,-40,50,0); c.close_path(); out(c,col,8); ell(c,26,-8,24,13); out(c,'FFF6E4',6); hx_,hy=26,-172
    c.save(); c.translate(hx_,hy); [(c.move_to(e-22,-34),c.line_to(e-10,-82),c.line_to(e+18,-44),c.close_path(),out(c,col,7)) for e in(-26,30)]; ell(c,0,0,60,50); out(c,col,8); [(c.move_to(-16+16*i,-46),c.line_to(-14+14*i,-28),stroke(c,mix(col,'5A2A10',.5),7)) for i in(0,1,2)]
    if mood=='happy': [(c.move_to(e-12,-4),c.curve_to(e-6,-16,e+6,-16,e+12,-4),stroke(c,INK,6)) for e in(-14,28)]
    else: [(ell(c,e,-6,9,12),fill(c,INK),ell(c,e+3,-10,3,4),fill(c,'FFFFFF')) for e in(-14,28)]
    ell(c,8,10,7,5); fill(c,'E07A8A'); c.move_to(8,14); c.curve_to(4,26,-8,26,-10,18); c.move_to(8,14); c.curve_to(12,26,24,26,26,18); stroke(c,INK,5); [(c.move_to(8+e*26,12+6*i),c.line_to(8+e*70,6+12*i),c.set_source_rgba(.14,.1,.12,.8),c.set_line_width(4),c.stroke()) for e in(-1,1) for i in(0,1)]; c.restore(); c.restore()
# ---- the worst parker (v10)
P.update(stu=dict(top='F5C83A',cut='suit',trim='E2574C',hair='curly',haircol='C0622B',hat='none',shoe='2B2F4A',skin='F9DEC0'),nina=dict(top='3FA0A8',cut='dress',trim='F7C8D8',hair='bun',haircol='2B1B1A',hat='none',shoe='E2574C',skin='C98F62'),
 granny=dict(top='8A5BB5',cut='plain',hair='bun',haircol='F4F4F4',hat='none',glasses=1,shoe='2B2F4A',skin='F0C9A2',size=.9),ravi=dict(top='5BA06A',cut='plain',hair='none',hat='straw',beard='2B1B1A',shoe='6B4A33',skin='B57F56'),
 kit=dict(top='E2574C',cut='overall',trim='3F6FC0',hair='spiky',haircol='2B1B1A',hat='none',shoe='F5C83A',skin='E9BD8E',size=.7))
def topcar(c,x,y,a,w,h,col,br_=0):
    """car from above, a = angle"""
    c.save(); c.translate(x,y); c.rotate(a); [(rr(c,-w*.36+q*w*.58,-h*.58+r*h*1.0,w*.16,h*.16,5),fill(c,'1A1A22')) for q in(0,1) for r in(0,1)]; rr(c,-w/2,-h/2,w,h,h*.3); out(c,col,9); rr(c,-w*.20,-h*.38,w*.42,h*.76,h*.18); out(c,mix(col,'FFFFFF',.3),6); rr(c,w*.16,-h*.36,w*.12,h*.72,h*.1); out(c,'BFE3F2',6); rr(c,-w*.30,-h*.34,w*.09,h*.68,h*.1); out(c,'BFE3F2',6); [(ell(c,w*.47,q*h*.3,w*.03,h*.09),fill(c,'FFF3B8')) for q in(-1,1)]; br_ and [(ell(c,-w*.48,q*h*.3,w*.03,h*.09),fill(c,'FF4A3A'),glow(c,-w*.5,q*h*.3,90,'FF4A3A',.5)) for q in(-1,1)]; c.restore()
def toproad(c,sx=0):
    c.rectangle(-600,-600,2400,3400); fill(c,'6A6F80'); c.rectangle(-600,-600,2400,1320); fill(c,'CFC6BA'); [(c.move_to(-600+i*170,-600),c.line_to(-600+i*170,720),c.set_source_rgba(0,0,0,.10),c.set_line_width(5),c.stroke()) for i in range(15)]; c.rectangle(-600,700,2400,34); fill(c,'F2ECE0'); c.move_to(-600,734); c.line_to(1800,734); stroke(c,INK,6); [(c.rectangle(-560+i*260,1500,150,20),fill(c,'FFF3D6',.8)) for i in range(10)]
def minicar(c,x,y,s=1,a=0,drv=None,f=1,lights__=0):
    """tiny open car from the side, y = ground; drv(c) draws the driver around (0,-60)"""
    c.save(); c.translate(x,y); c.rotate(a); c.scale(s*f,s); drv and (c.save(),c.rectangle(-400,-900,800,850),c.clip(),drv(c),c.restore()); c.move_to(-170,-40); c.curve_to(-186,-130,-150,-150,-90,-150); c.line_to(40,-150); c.line_to(70,-150); c.curve_to(120,-146,176,-130,176,-40); c.close_path(); out(c,'F28BB0',9); c.move_to(64,-150); c.line_to(44,-236); stroke(c,INK,15); c.move_to(64,-150); c.line_to(44,-236); stroke(c,'BFE3F2',6); rr(c,-50,-130,92,80,12); c.set_source_rgba(.3,.1,.2,.5); c.set_line_width(6); c.stroke(); ell(c,160,-98,15,18); out(c,'FFF3B8',6); [(ell(c,q,-34,38,38),out(c,'2A2A36',8),ell(c,q,-34,15,15),fill(c,'D9D9DC')) for q in(-98,104)]; c.restore()
def cityfront(c,t,m='day',open_=1,ppl=None):
    """restaurant front with a big window, pavement and road"""
    sky(c,*(('6FBCE8','F4F2DC') if m=='day' else ('F0905A','FFE0A8') if m=='gold' else ('18204A','4A4A86'))); m=='night' and stars(c,t,30); k={'day':0,'gold':.12,'night':.42}[m]; M=lambda a:mix(a,'1E2450',k)
    for x,w,h,cc in((-200,330,900,'C9A0A8'),(980,400,820,'9DB0C0')): c.rectangle(x,1480-h,w,h); out(c,M(cc),8); [(rr(c,x+50+110*i,1540-h+150*j,64,86,6),out(c,M('FFE2A0') if m=='night' and (i+j)%2 else M('C8D8E0'),6)) for i in(0,1) for j in range(4)]
    c.rectangle(130,620,850,860); out(c,M('E8C49A'),10); rr(c,180,900,540,420,10); out(c,'FFE0A0' if m!='day' else 'D8ECF2',11); glow(c,450,1100,400,'FFD98A',.5 if m!='day' else 0); c.save(); c.rectangle(186,906,528,408); c.clip(); ppl and ppl(c); c.restore(); door(c,850,1480,0,180,430,M('7A3B4A')); [(c.move_to(150+i*84,800),c.line_to(234+i*84,800),c.line_to(238+i*85,880),c.curve_to(220+i*85,904,170+i*85,904,148+i*85,880),c.close_path(),out(c,M(('2F6F6A','FFF6E4')[i%2]),6)) for i in range(10)]; rr(c,330,660,440,110,14); out(c,M('2B2F4A'),8); text(c,'BISTRO',76,550,648,'FFE9A8',1,900,ltr=True)
    c.rectangle(-500,1480,2100,120); fill(c,M('CFC6BA')); c.rectangle(-500,1596,2100,26); fill(c,M('F2ECE0')); c.rectangle(-500,1622,2100,1000); fill(c,M('6A6F80')); c.move_to(-500,1622); c.line_to(1600,1622); stroke(c,INK,6)
    rr(c,790,1180,120,54,8); out(c,'FFFFFF',5); text(c,'OPEN' if open_ else 'CLOSED',34 if open_ else 26,850,1172 if open_ else 1182,'3FA05A' if open_ else 'C2452D',1,900,ltr=True)
def pigeon(c,x,y,s=1,f=1,t=0,wk=0,fly=0):
    c.save(); c.translate(x,y); c.scale(s*f,s); b=6*math.sin(t*12)*wk; [(c.move_to(q,-20),c.line_to(q+4+10*math.sin(t*12+q)*wk,0),stroke(c,'E07A5A',7)) for q in(-8,10)]; c.move_to(-70,-40); c.curve_to(-40,-80,20,-80,36,-60); c.curve_to(50,-20,0,-10,-20,-14); c.close_path(); out(c,'8E96AC',7); c.move_to(-50,-46); c.curve_to(-30,-66,10,-64,14,-44); c.curve_to(0,-28,-30,-30,-50,-46); out(c,'6A7288',5); fly and (c.move_to(-20,-56),c.curve_to(-50,-130-40*math.sin(t*22),-90,-130-60*math.sin(t*22),-100,-110-60*math.sin(t*22)),c.line_to(10,-50),c.close_path(),out(c,'AEB6CA',6)); c.move_to(20,-60); c.line_to(34+b,-96); stroke(c,INK,34); c.move_to(20,-60); c.line_to(34+b,-96); stroke(c,'5FA08A',22); ell(c,38+b,-104,20,19); out(c,'8E96AC',6); ell(c,44+b,-108,4.5,5); fill(c,'F07A2A'); ell(c,44+b,-108,2,2.4); fill(c,INK); c.move_to(56+b,-106); c.line_to(74+b,-100); c.line_to(56+b,-96); c.close_path(); out(c,'F5C83A',4); c.restore()
# ---- the piano in the field (v11)
WHO.update(aurel=dict(skin='D9B49A',hair='E2DED4',coat='3E4660',legs='2A2A33',boot='2E2420',hl=.25,beard='E2DED4'),aurely=dict(skin='D9B49A',hair='5A3E2C',coat='3E4660',legs='2A2A33',boot='2E2420',hl=.1),mina=dict(skin='DDB79C',hair='8A4A2E',coat='D8C8A8',legs='8A7A68',boot='5A3A2E',hl=1.0),
 teo=dict(skin='D2A788',hair='3A2A20',coat='6A7A4A',legs='3A3A44',boot='33261F',hl=.1),teb=dict(skin='C99C7E',hair='C98A4A',coat='5A6A8A',legs='3A3A44',boot='33261F',hl=.1))
RED='B3342C'
def upiano(c,x,y,s=1,f=1,cover=0,snow_=0,press=0,t=0):
    """upright piano from the side, the player sits on the left; cover 0..1 red cloth over it"""
    c.save(); c.translate(x,y); c.scale(s*f,s); ell(c,0,4,150,12); fill(c,'0A0E16',.25); shape(c,lambda c:c.rectangle(-20,-330,130,330),'5A4030',4,lambda c:c.rectangle(60,-340,60,350)); shape(c,lambda c:rr(c,-34,-350,158,26,5),'6E4E3A',4); shape(c,lambda c:c.rectangle(-130,-196,112,30),'6E4E3A',4); shape(c,lambda c:c.rectangle(-132,-206,100,13),'EFE8D8',3); [line(c,[(-122+15*i,-206),(-122+15*i,-194)],2) for i in range(6)]; shape(c,lambda c:(c.move_to(-112,-166),c.line_to(-92,-166),c.line_to(-98,0),c.line_to(-112,0),c.close_path()),'5A4030',3); [line(c,[(8,-290+70*i),(90,-290+70*i)],3,'3A281E',.6) for i in range(4)]
    w=6*math.sin(t*2)
    if cover>.02: k=cover; shape(c,lambda c:(c.move_to(-40,-356),c.line_to(130,-356),c.curve_to(140+w,-250,134+w,-180,140+w,L(-300,-40,k)),c.curve_to(90,L(-290,-30,k),40,L(-300,-46,k),-10-w,L(-296,-36,k)),c.curve_to(-60*k-20,-200,-44,-300,-40,-356),c.close_path()),RED,5,lambda c:(c.rectangle(70,-370,90,360)))
    if snow_>.02: shape(c,lambda c:(c.move_to(-44,-352),c.curve_to(-20,-352-60*snow_,90,-352-70*snow_,134,-352),c.close_path()),'EEF2F6',3); shape(c,lambda c:(c.move_to(-134,-206),c.curve_to(-110,-206-30*snow_,-60,-206-34*snow_,-34,-206),c.close_path()),'EEF2F6',3)
    c.restore()
def stool_(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); shape(c,lambda c:rr(c,-48,-112,96,20,6),'6E4E3A',3); [line(c,[(q*34,-92),(q*42,0)],9,'4A3426') for q in(-1,1)]; c.restore()
def bird_(c,x,y,s=1,f=1,fly=0,t=0,robin=0,sing=0):
    """small painted bird, sitting or flying"""
    c.save(); c.translate(x,y); c.scale(s*f,s); col='5A5048' if robin else '4A5260'
    if fly:
        w=math.sin(t*16); [shape(c,lambda c:(c.move_to(-8,-18),c.curve_to(-14-10*q,-34-34*w*q,-26-12*q,-40-46*w*q,-40-10*q,-26-50*w*q),c.curve_to(-26,-16-16*w*q,-10,-8,8,-14),c.close_path()),col,1.8) for q in(.8,1)]
    shape(c,lambda c:(c.move_to(-34,-12),c.curve_to(-16,-30,10,-34,20,-24),c.curve_to(26,-10,8,0,-8,-2),c.curve_to(-18,-2,-26,-8,-52,-4),c.close_path()),col,1.8); c.save(); ell(c,10,-13,11,9); fill(c,RED if robin else 'B8B4AC'); c.restore(); shape(c,lambda c:(c.new_sub_path(),c.arc(19,-29,11,0,2*math.pi)),col,1.8); robin and (ell(c,24,-25,6,7),fill(c,RED)); ell(c,22,-31,2,2.4); fill(c,'0C0C10'); g=3*sing; line(c,[(29,-29-g),(38,-27-g*.6),(29,-26+g)],2.2,'C98A3A'); fly or [line(c,[(q,-3),(q+1,4)],2,'6A4A3A') for q in(-3,4)]
    c.restore()
def snowf(c,t,sky_=('7E8CA4','D4DCE4'),col='C2CEDA',top=1480,seed=6,key='sf',trees=1,sn=60): psky(c,t,*sky_,seed,10); trees and (pines_(c,top+10,mix(sky_[0],'FFFFFF',.18),12,300,5,t*4,.7),pines_(c,top+30,mix(sky_[0],'1A2030',.25),7,430,8,-60,.8)); meadow(c,key+col,lambda x:top+14*math.sin(x*.006),col,depth=700,n=2600,hgt=24,snow_=1); sn and fall(c,t,('FFFFFF',),sn,110,8)
def cottage(c,x,y,s=1,lit=1,t=0,snow_=1):
    c.save(); c.translate(x,y); c.scale(s,s); wash(c,'cotg',-230,-330,460,335,'6A5A4E','A89480',71); shape(c,lambda c:(c.move_to(-270,-320),c.line_to(0,-500),c.line_to(270,-320),c.close_path()),'E4EAF0' if snow_ else '8A4A3A',5); shape(c,lambda c:c.rectangle(90,-470,46,90),'6A4A40',4); panes(c,((-160,-240,110,120),),t,lit); shape(c,lambda c:c.rectangle(60,-210,100,214),'5A3E2E',4); line(c,[(-230,-320),(-230,0)],4); line(c,[(230,-320),(230,0)],4); c.restore()
# ---- the quiet drum (v12)
def _band(c,k,t,w,i): c.move_to(-63,-26); c.curve_to(-30,-40,30,-42,62,-30); stroke(c,INK,24); c.move_to(-63,-26); c.curve_to(-30,-40,30,-42,62,-30); stroke(c,k.get('hat','E2574C'),13); q=8*math.sin(t*5); c.move_to(-62,-24); c.line_to(-96,-14+q); stroke(c,INK,18); c.move_to(-62,-24); c.line_to(-94,-14+q); stroke(c,k.get('hat','E2574C'),9)
TU.TOPF.update(band=_band)
CAST.update(boro=dict(col='D9694A',top='band',hat='F4EFE2',size=1.22),mim=dict(col='F5C84A',top='buns',hair='3A2A5A',size=.62),ela=dict(col='5CB88A',top='braid',hair='4A2A1E',size=.92),kosta=dict(col='7A8CE0',top='bearded',hair='2B1B1A',size=.98),runa=dict(col='C77AD0',top='puffs',hair='2A1E3A',size=.9),pavo=dict(col='4FB8D0',top='tuft',hair='F0E0B0',size=.94))
RSKY=dict(dawn=('5A78B8','FFCFA8'),day=('7AB8E0','FFF0D0'),fog=('8A98AC','D4D8DC'),gold=('E8804A','FFE0A0'))
def river(c,t,m='dawn',fg=.5,sx=0,y=1380,falls=0):
    """wide river with hills, mist and water; people in boats at about y+110; falls 0..1 = edge comes in from the right"""
    sky(c,*RSKY[m]); m in('dawn','gold') and (glow(c,300,1080,700,'FFE9B8',.8),ell(c,300,1150,90,90),fill(c,'FFF4D0'))
    for i,(h,cc) in enumerate(((190,'8A9CC0'),(110,'64809A'))):
        c.move_to(-400,y+20); [c.line_to(x,y-h*(.55+.45*math.sin((x+sx*(.15+.2*i))*.0042+i*2.1)) -18*math.sin((x+sx*(.15+.2*i))*.017)) for x in range(-400,1500,16)]; c.line_to(1500,y+20); c.close_path(); fill(c,mix(cc,RSKY[m][1],.25+.35*fg))
    p=C.LinearGradient(0,y,0,2000); p.add_color_stop_rgb(0,*hx(mix('9CC4D8',RSKY[m][1],.45))); p.add_color_stop_rgb(.4,*hx('4F8CB0')); p.add_color_stop_rgb(1,*hx('27527A')); c.set_source(p); c.rectangle(-400,y,1900,1400); c.fill()
    q=random.Random(4)
    for i in range(46): yy=y+14+q.random()**1.4*640; x=(q.random()*1900-sx*(.4+.9*(yy-y)/600)+t*30)%1900-400; w=40+120*(yy-y)/600; c.move_to(x,yy); c.curve_to(x+w*.3,yy-5,x+w*.7,yy+5,x+w,yy); c.set_source_rgba(1,1,1,.35); c.set_line_width(3+5*(yy-y)/600); c.stroke()
    for i in range(6): X=(i*420+t*16*(1+i%3)-sx*.25)%2300-500; ell(c,X,y-20+26*(i%3),360,44+12*(i%2)); fill(c,'FFFFFF',.16+.34*fg)
    if falls>0:
        X=L(1500,930,falls); c.move_to(X,y+40); c.curve_to(X+30,y+120,X-20,y+420,X+20,2600); c.line_to(1700,2600); c.line_to(1700,y+40); c.close_path(); fill(c,'DCEBF2'); [(c.move_to(X+20+i*46,y+50),c.curve_to(X+60+i*50,y+200,X+40+i*54,y+500,X+70+i*54,2400),c.set_source_rgba(*hx('8FB8D0'),.6),c.set_line_width(12+6*math.sin(t*9+i)),c.stroke()) for i in range(12)]; [(ell(c,X+40+i*90+30*math.sin(t*3+i),y+330+60*math.sin(i*2+t),170,110),fill(c,'FFFFFF',.35)) for i in range(8)]
def fogw(c,t,a=.5,y=1200): [(ell(c,(i*330+t*50*(1+i%2))%2200-500,y+70*(i%5)-60,420,110),fill(c,'E4E8EC',a)) for i in range(9)]
def rower(c,w,u,x,y,s,ph,oar_=1,f=1,mood='brave',side=1,**k):
    """one person rowing; ph = phase of the stroke"""
    a=math.sin(ph); lean=.16+.30*a; h=(L(64,132,.5+.5*a),L(44,66,.5+.5*a)); act(c,'man',w,ph,x,y,s,face=f,hip=92,lf=(70,0),rf=(92,0),pose=(h,(h[0]+16,h[1]+4)),mood=mood,lean=lean,shadow=0,t=u,**k)
    if oar_:
        sz=CAST[w].get('size',1)*s; X=x+f*sz*(150*math.sin(lean)+h[0]*.84+14); Y=y-sz*(92+150*math.cos(lean)-22-h[1]*.84); q=math.cos(ph); c.save(); c.translate(X,Y); c.rotate((math.pi/2-.25*f-.55*a*f) if 1 else 0); dp=14*q; bar(c,-40,0,L(250,300,.5)*s+dp,0,13,'C98A4E'); ell(c,300*s+dp,0,60*s,19*s); out(c,'E8D0A0',7); c.restore()
def longboat(c,x,y,u,ppl,ph,s=1,mood='brave',num='7',col='C8553A',drum=None,tilt=0,sp=1,oars=1,gapx=185):
    """long rowing boat with people from left to right; drum = who sits in front with the drum"""
    b=8*math.sin(u*2.2); n=len(ppl); w=(n*gapx+(150 if drum else 40))/2; c.save(); c.translate(x,y+b); c.rotate(tilt+.012*math.sin(u*2.2+1)); c.scale(s,s)
    [rower(c,p,u+i*.3,-w+110+i*gapx,20,1.0,ph+(0 if not isinstance(ph,list) else 0),oars,1,at(u,mood)) for i,p in enumerate(ppl)]
    if drum: q=max(0,math.sin(ph))**3; act(c,'man',drum,u,w-50,22,1.15,face=-1,sit=1,pose=((70,56-50*q),(84,10+50*q)),mood=at(u,mood),shadow=0); drum_(c,w-130,-58,1)
    c.move_to(-w-90,-40); c.curve_to(-w-20,60,-w+40,84,-w+120,86); c.line_to(w-120,86); c.curve_to(w-30,84,w+40,50,w+110,-60); c.curve_to(w+40,-6,w-30,0,w-80,0); c.line_to(-w+60,0); c.curve_to(-w,0,-w-50,-10,-w-90,-40); c.close_path(); out(c,col,9); c.move_to(-w-30,18); c.curve_to(-w+40,34,w-60,34,w+30,8); c.set_source_rgba(1,1,1,.4); c.set_line_width(9); c.stroke(); num and (ell(c,0,46,30,30),out(c,'FFF6E4',6),text(c,num,46,0,8,INK,1,900,ltr=True)); c.restore()
    [(ell(c,x-s*(w+40)+i*s*(2*w+80)/7,y+88*s+6*math.sin(u*4+i),s*(90),s*16),fill(c,'FFFFFF',.38)) for i in range(8)]
def drum_(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-48,-26); c.line_to(48,-26); c.line_to(40,44); c.line_to(-40,44); c.close_path(); out(c,'C2453D',7); [(c.move_to(-44+22*i,-22),c.line_to(-33+22*i,40),stroke(c,'F5C83A',4)) for i in range(4)]; ell(c,0,-26,50,14); out(c,'FFF3DC',6); c.restore()
def beatring(c,x,y,ph,col='FFE9A0'): q=(ph/(2*math.pi)-.25)%1; c.new_sub_path(); c.arc(x,y,60+330*q,0,2*math.pi); c.set_source_rgba(*hx(col),.8*(1-q)); c.set_line_width(14*(1-q)+2); c.stroke()
# ---- the last slice, night train (v13)
P.update(ari=dict(top='3FA0A8',cut='hoodie',trim='F2E4C4',hair='short',haircol='2B1B1A',hat='none',glasses=1,shoe='F2F2E8',skin='E0AE84'),arib=dict(top='3A5A7A',cut='suit',trim='F0A030',hair='short',haircol='2B1B1A',hat='none',glasses=1,beard='2B1B1A',shoe='1E1A1C',skin='E0AE84',size=1.05),
 vera=dict(top='9A5B8A',cut='dress',trim='F5C83A',hair='bun',haircol='F0ECE4',hat='none',shoe='6B4A33',skin='F0C9A2',size=.95),bibi=dict(top='F5B82E',cut='dress',trim='E2574C',hair='pigtails',haircol='8A4A2E',hat='none',shoe='E2574C',skin='F3CBA0',size=.66),
 tor=dict(top='D9564A',cut='overall',trim='4A6A8A',hat='cap',beard='B5622B',shoe='5A3A28',skin='F3CBA0',size=1.12),conny=dict(top='2F4A7A',cut='suit',trim='F5C83A',hair='short',haircol='1E1614',hat='guard',shoe='1E1A1C',skin='8A5A3A'),
 rolfe=dict(top='4A4A56',cut='suit',trim='5BA06A',hair='short',haircol='8A8E98',hat='none',shoe='1E1A1C',skin='F3CBA0',size=1.04),mum=dict(top='E07A5A',cut='dress',trim='FFF3D6',hair='long',haircol='4A3026',hat='none',shoe='7A3B2A',skin='E0AE84'),lilo=dict(top='8AB0E0',cut='hoodie',trim='FFFFFF',hair='curly',haircol='1E1614',hat='none',shoe='E2574C',skin='8A5A3A',size=.86))
def carriage(c,t,m='night',dark_=0):
    """inside a train: big window, two benches that face each other, small table in the middle"""
    c.rectangle(-600,-600,2400,3000); fill(c,'E6D2AE'); c.rectangle(-600,-600,2400,980); fill(c,'8A5A3E'); c.rectangle(-600,1340,2400,360); fill(c,'8A5A3E'); [(c.rectangle(-600+i*150,1340,8,360),fill(c,'000000',.14)) for i in range(16)]; c.rectangle(-600,1690,2400,900); fill(c,'5A4A4E')
    c.save(); rr(c,200,640,680,560,40); c.clip()
    if m=='night':
        sky(c,'121A40','3A4A80'); stars(c,t*.2,26); moon(c,700,790,46); [(c.move_to(-200,1300),[c.line_to(x,1130-70*math.sin((x+t*60)*.006+i)-40*i) for x in range(-200,1300,30)],c.line_to(1300,1300),c.close_path(),fill(c,cc)) for i,cc in enumerate(('2A3868','1A2448'))]; [(c.rectangle((i*520-t*900)%2600-300,1010+40*(i%3),60,9),fill(c,'FFE2A0',.85)) for i in range(5)]; fall(c,t*2,('FFFFFF',),30,150,8)
    else: vgrad(c,'F2965A','FFE9B0',640,1200); ell(c,540,1040,90,90); fill(c,'FFF4D0'); [(c.move_to(-200,1300),[c.line_to(x,1130-60*math.sin((x+t*160)*.006+i)-30*i) for x in range(-200,1300,30)],c.line_to(1300,1300),c.close_path(),fill(c,cc)) for i,cc in enumerate(('E8C8B0','F4F0EA'))]; [(c.rectangle((i*640-t*1100)%2600-300,700,14,560),fill(c,'8A6A5A',.6)) for i in range(3)]
    c.restore(); rr(c,200,640,680,560,40); stroke(c,INK,30); rr(c,200,640,680,560,40); stroke(c,'C9A064',17); c.rectangle(-600,500,2400,18); fill(c,'C9A064')
    for x,cc,w in((60,'C2703A',150),(330,'4A6A8A',190),(720,'7A8A5A',160),(960,'B5485E',130)): rr(c,x,400,w,100,14); out(c,cc,8); bar(c,x+w*.4,396,x+w*.6,396,10,cc)
    for s,x in((1,90),(-1,990)): rr(c,x-(150 if s>0 else 130),1080,280,470,40); out(c,'B5483E',9); rr(c,x-(150 if s>0 else 150),1520,300,90,26); out(c,'D0604E',9); c.rectangle(x-140,1606,280,70); out(c,'6A3A30',8)
    glow(c,540,420,900,'FFD98A',.22)
def ttable(c,y=1400): bar(c,540,1690,540,y,24,'8A94A4'); rr(c,330,y-26,420,34,12); out(c,'F0DCB8',9)
def lunchbox(c,x,y,s=1,op=1,food=0,col='5B9AC8'):
    c.save(); c.translate(x,y); c.scale(s,s); op and (rr(c,-88,-150,176,96,12),out(c,mix(col,'FFFFFF',.2),7)); rr(c,-90,-60,180,64,12); out(c,col,8); op and (rr(c,-78,-62,156,22,8),fill(c,'20344A')); food and [(ell(c,-50+34*i,-60,18,14),out(c,'E2A55A',5)) for i in range(4)]; c.restore()
def pie(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,78,16); out(c,'FFFFFF',6); c.move_to(-56,-8); c.line_to(50,-18); c.line_to(52,-46); c.line_to(-52,-34); c.close_path(); out(c,'D9486A',6); c.move_to(-58,-32); c.line_to(54,-46); c.curve_to(40,-70,-30,-66,-58,-32); c.close_path(); out(c,'E8B060',7); [(c.move_to(-30+26*i,-54),c.line_to(-16+26*i,-40),stroke(c,'B5762F',5)) for i in range(3)]; c.restore()
def sandwich(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-84,-26,168,26,12); out(c,'E2B070',6); rr(c,-90,-42,180,18,8); out(c,'6CC25F',5); rr(c,-84,-58,168,18,6); out(c,'E2574C',5); rr(c,-86,-92,172,38,18); out(c,'E2B070',6); c.restore()
def book(c,x=0,y=0,s=1,up=0): c.save(); c.translate(x,y); c.scale(s,s); up and c.rotate(math.pi); rr(c,-90,-70,90,140,6); out(c,'5A7A4A',7); rr(c,0,-70,90,140,6); out(c,'5A7A4A',7); text(c,'HISTORY',34,0,-50,'FFE9A8',1,900,ltr=True); c.move_to(0,-70); c.line_to(0,70); stroke(c,INK,6); c.restore()
# ---- market and monkeys (v14)
P.update(gino=dict(top='FFF6E4',cut='apron',trim='3F8F5A',hair='short',haircol='2B1B1A',beard='2B1B1A',hat='none',shoe='5A3A28',skin='E9BD8E',size=1.12),idris=dict(top='C98A4E',cut='overall',trim='5B7FA0',hair='curly',haircol='1E1614',hat='none',shoe='8A5A38',skin='A8754A',size=.76),idrisa=dict(top='C98A4E',cut='apron',trim='3F8F5A',hair='curly',haircol='1E1614',hat='none',shoe='E2574C',skin='A8754A',size=.76),
 zora=dict(top='D9568A',cut='dress',trim='F5C83A',hair='scarf',haircol='3FA0A8',hat='none',shoe='7A3B5A',skin='C98F62'),beno=dict(top='5B74C9',cut='plain',hat='straw',beard='E4E4E4',shoe='5A3A28',skin='F0C9A2'),lucia=dict(top='8A5BB5',cut='dress',trim='FFF3D6',hair='long',haircol='6A3A1E',hat='none',shoe='2B2F4A',skin='F3CBA0'),
 tourist=dict(top='F28B70',cut='plain',hair='short',haircol='E8C46A',hat='cap',glasses=1,shoe='FFFFFF',skin='F9DEC0'))
def apple(c,x,y,s=1,bite=0): c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,26,25); out(c,'E2453C',6); bite and (ell(c,24,-6,13,14),fill(c,'FFF3D6')); ell(c,-9,-9,7,8); fill(c,'FFFFFF',.55); c.move_to(0,-22); c.line_to(4,-36); stroke(c,'6B4530',6); ell(c,15,-34,12,6); out(c,'6CC25F',4); c.restore()
def monkey(c,x,y,s=1,f=1,t=0,pose='sit',hold=None,mood='happy',arm=None,band=0,col='9A6238',run=0):
    """small monkey; pose sit | stand | hang (by the tail); arm = where the front hand goes"""
    c.save(); c.translate(x,y); c.scale(s*f,s); D2=mix(col,'2A1810',.3); q=14*math.sin(t*3)
    c.move_to(-26,-34); c.curve_to(-110,-10,-130,-90+q,-96,-120+q); c.curve_to(-70,-138+q,-56,-110+q,-76,-100+q); stroke(c,INK,24); c.move_to(-26,-34); c.curve_to(-110,-10,-130,-90+q,-96,-120+q); c.curve_to(-70,-138+q,-56,-110+q,-76,-100+q); stroke(c,col,12)
    g=30*math.sin(run) if run else 0
    for sx,c1,gg in((-1,D2,g),(1,col,-g)): a=(sx*12,-40); k=((sx*12+30,-34) if pose=='sit' else (sx*14+10,-22)); ft=(sx*14+(26 if pose=='sit' else 0)+gg,-4); c.move_to(*a); c.curve_to(*k,*k,*ft); stroke(c,INK,28); c.move_to(*a); c.curve_to(*k,*k,*ft); stroke(c,c1,15); ell(c,ft[0]+8,ft[1],16,9); out(c,'E8C49A',5)
    band and (rr(c,18,-26,26,22,6),out(c,'FFFFFF',5))
    c.move_to(-34,-26); c.curve_to(-40,-90,-20,-116,4,-116); c.curve_to(36,-112,40,-60,32,-26); c.close_path(); out(c,col,8); ell(c,8,-58,20,30); fill(c,'E8C49A')
    h=arm or ((50,-52) if hold else (40,-34)); [(c.move_to(px,-96),c.curve_to(px+20,-80,hh[0]-14,hh[1]+14,*hh),stroke(c,INK,25),c.move_to(px,-96),c.curve_to(px+20,-80,hh[0]-14,hh[1]+14,*hh),stroke(c,cc,13),ell(c,*hh,11,11),out(c,'E8C49A',5)) for px,hh,cc in((-14,(h[0]-18,h[1]+10),D2),)]; hold and (c.save(),c.translate(h[0]+6,h[1]-8),hold(c),c.restore()); [(c.move_to(px,-96),c.curve_to(px+20,-80,hh[0]-14,hh[1]+14,*hh),stroke(c,INK,25),c.move_to(px,-96),c.curve_to(px+20,-80,hh[0]-14,hh[1]+14,*hh),stroke(c,cc,13),ell(c,*hh,11,11),out(c,'E8C49A',5)) for px,hh,cc in((18,h,col),)]
    c.save(); c.translate(8,-150+2*math.sin(t*2.4)); [(ell(c,e*56,2,20,22),out(c,col,7),ell(c,e*56,2,11,13),fill(c,'E8A98A')) for e in(-1,1)]; ell(c,0,0,54,50); out(c,col,8); c.move_to(0,-20); c.curve_to(-16,-38,-44,-26,-38,2); c.curve_to(-44,40,44,40,40,2); c.curve_to(46,-26,18,-38,2,-20); c.close_path(); fill(c,'F0CFA4')
    if mood=='sleep': [(c.move_to(6+e*18-9,-4),c.curve_to(6+e*18-4,4,6+e*18+4,4,6+e*18+9,-4),stroke(c,INK,5)) for e in(-1,1)]
    else: w=1.35 if mood=='shock' else 1; [(ell(c,6+e*18,-5,8*w,10*w),fill(c,INK),ell(c,6+e*18+3,-9,3,4),fill(c,'FFFFFF')) for e in(-1,1)]
    mood=='sad' and [(c.move_to(6+e*18-10,-22+(6 if e<0 else 0)),c.line_to(6+e*18+10,-22+(0 if e<0 else 6)),stroke(c,INK,5)) for e in(-1,1)]; ell(c,4,10,3,2.4); fill(c,INK); ell(c,10,10,3,2.4); fill(c,INK)
    if mood=='shock': ell(c,7,24,7,9); out(c,'8E2430',4)
    else: c.move_to(-8,20); c.curve_to(0,30 if mood!='sad' else 14,14,30 if mood!='sad' else 14,22,20 if mood!='sad' else 24); stroke(c,INK,5)
    c.restore(); c.restore()
MSKY=dict(day=('5FB8EA','FDF0CC'),morning=('8FC8E8','FFE6C0'),gold=('F0905A','FFE2A0'),night=('141C48','44508E'))
def market(c,t,m='day'):
    sky(c,*MSKY[m]); m=='night' and (stars(c,t,46),moon(c,220,420,60)); k={'night':.5,'gold':.1}.get(m,0); M=lambda a:mix(a,'1A2250',k)
    for x,w,h,cc in((-160,300,760,'E8B88A'),(140,260,620,'F2D0A0'),(400,300,820,'D99A7A'),(700,250,660,'EBC79A'),(950,320,780,'E0A88A')):
        c.rectangle(x,1480-h,w,h); out(c,M(cc),8); q=random.Random(x); [(c.new_sub_path(),c.arc(x+w*(.3+.4*i),1560-h+170*j+20,26,math.pi,2*math.pi),c.line_to(x+w*(.3+.4*i)+26,1630-h+170*j),c.line_to(x+w*(.3+.4*i)-26,1630-h+170*j),c.close_path(),out(c,M('7A5A4E') if m!='night' or q.random()<.5 else 'FFD98A',6)) for i in(0,1) for j in range(int((h-260)/170))]
    c.rectangle(-500,1480,2100,1100); fill(c,M('E4C9A0')); c.move_to(-500,1480); c.line_to(1600,1480); stroke(c,INK,6); q=random.Random(2); [(ell(c,q.uniform(-200,1300),1520+i*14,q.uniform(20,50),6),fill(c,'000000',.05)) for i in range(30)]
    for i in range(14): x=-60+i*90; y=760+60*math.sin(math.pi*i/13); c.move_to(x,y); c.line_to(x+64,y+4); c.line_to(x+32,y+62); c.close_path(); out(c,M(('E2574C','F5C83A','3FA0A8','F7A8C0')[i%4]),5)
def stall(c,x,y,n=18,s=1,sign='APPLES',k=0,gone=0):
    """fruit stall with an awning; n apples in rows"""
    c.save(); c.translate(x,y); c.scale(s,s); M=lambda a:mix(a,'1A2250',k); [bar(c,q*250,-10,q*250,-800,16,M('A8704A')) for q in(-1,1)]
def stallfront(c,n=18,k=0):
    M=lambda a:mix(a,'1A2250',k); rr(c,-280,-190,560,190,10); out(c,M('C98A4E'),9); [(c.rectangle(-280+112*i,-186,6,182),fill(c,'000000',.16)) for i in range(1,5)]; c.move_to(-290,-190); c.line_to(290,-190); c.line_to(250,-262); c.line_to(-250,-262); c.close_path(); out(c,M('E2B070'),8)
    for i in range(n): r=0 if i<7 else 1 if i<13 else 2; j=i-(0,7,13)[r]; apple(c,(-186+62*j)+31*r,-262-44*r,1.1)
    c.restore()
def awning(c,k=0,sign='APPLES'):
    M=lambda a:mix(a,'1A2250',k); c.save(); c.translate(0,-236); [(c.move_to(-300+86*i,-620),c.line_to(-214+86*i,-620),c.line_to(-210+88*i-14,-520),c.curve_to(-230+88*i-14,-494,-280+88*i-14,-494,-300+88*i-14,-520),c.close_path(),out(c,M(('3F8F5A','FFF6E4')[i%2]),6)) for i in range(7)]; rr(c,-150,-700,300,84,12); out(c,M('FFF6E4'),7); text(c,sign,62,0,-712,M('C2452D'),1,900,ltr=True); c.restore()
def fullstall(c,x,y,n=18,s=1,k=0,seller=None):
    """stall; seller(c) is drawn behind the counter in the stall's own place (0,0)"""
    stall(c,x,y,n,s,k=k); seller and seller(c); awning(c,k); stallfront(c,n,k)
def belltower(c,t,m='night'):
    """inside a small tower under the roof: arches, a beam, a nest of straw"""
    c.rectangle(-600,-600,2400,3200); fill(c,'5A4A62' if m=='night' else 'C99A7A'); [(rr(c,-400+i*170+(j%2)*85,-100+j*86,160,76,8),fill(c,'000000',.07)) for i in range(12) for j in range(20)]
    for x in(180,540,900): c.new_sub_path(); c.arc(x,900,120,math.pi,2*math.pi); c.line_to(x+120,1300); c.line_to(x-120,1300); c.close_path(); c.save(); c.clip_preserve(); vgrad(c,*MSKY[m],760,1300); m=='night' and moon(c,820,880,50); c.restore(); c.new_path(); c.new_sub_path(); c.arc(x,900,120,math.pi,2*math.pi); c.line_to(x+120,1300); c.line_to(x-120,1300); c.close_path(); stroke(c,INK,16)
    bar(c,-100,640,1200,640,40,'7A5238'); c.rectangle(-600,1540,2400,1200); fill(c,'6A5046' if m=='night' else 'A8785A'); [(c.rectangle(-600,1540+i*80,2400,5),fill(c,'000000',.15)) for i in range(8)]
def straw(c,x,y): q=random.Random(3); ell(c,x,y,210,46); out(c,'E0B860',8); [(c.move_to(x+q.uniform(-190,190),y+q.uniform(-26,26)),c.rel_line_to(q.uniform(-60,60),q.uniform(-30,16)),stroke(c,('C99A3E','F2D48A')[i%2],5)) for i in range(40)]
