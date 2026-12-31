from tube import *
from st_real import storm
Lp=L; Y=1600; S1=1.3; BL='3F7FE0'; OR=('E2703A','F0A03C','C9502E')
def feathers(c,x,y,u,n=9): 
    q=random.Random(5)
    if u>0: [(c.save(),c.translate(x+q.randint(-90,90)+60*math.sin(u*2+i),y+q.randint(-90,40)+u*(90+q.randint(0,60))),c.rotate(math.sin(u*3+i)),ell(c,0,0,17,6),fill(c,'FFFFFF',max(0,.95-u*.35)),c.restore()) for i in range(n)]
def e1(c,u,d):
    k=ez((u-1.5)/1.3); c.save(); cam(c,u,d,1.0,1.12,520,1440); shake(c,u-2.75,9); cliffs(c,u,'gold',edge=1010); flock(c,330+u*150,520-u*10,1.25,u,8); gust(c,u*1.5,.6); fall(c,u*1.6,OR,26,200,14)
    # one bird is thrown out of the V
    v=u-.55; tk=cl(v/2.2); bx=Lp(330,690,tk**.8); by=Lp(620,Y-10,tk**2.2)
    if v<2.2: goose(c,bx,by,Lp(.55,1.05,tk),1,'fly',math.sin(u*(9 if v<.3 else 23)),'cry' if v>.2 else 'calm',t=u,rot=0 if v<.2 else (v-.2)*5.2,rim='FFE0B0',wl=200)
    else: goose(c,690,Y+24,1.05,-1,'sit',0,'sad',None,t=u,rim='FFE0B0',rot=.05*math.sin(u*30)*math.exp(-3*(v-2.2)))
    puff(c,690,Y+10,v-2.2,9,'E8C080'); feathers(c,690,Y-120,v-2.1)
    r=ez((u-3.2)/.3); x=Lp(150,330,ein(u-3.2,1.6)); man(c,'suri',x,Y+30,S1,1,146,.04+.2*r,lh=(-40,90),rh=(70,40) if u<1.2 else (92,-40),mood='smile' if u<.9 else 'shock',look=(.7,Lp(-1,.6,tk)),t=u,wind=.7,rim='FFE0B0',scarf=BL,**(stride(u,12,50) if u>3.3 else {})); c.restore()
def e2(c,u,d):
    c.save(); cam(c,u,d,1.36,1.52,560,1480); cliffs(c,u+5,'gold',edge=1010,leaf=1); fall(c,u*1.6+4,OR,22,190,13); gust(c,u*1.3,.4); wr=u>3.5; sc=u<2.5; rc=ez((u-.5)/.5); bk=ez((u-.9)/.25)*(1-ez((u-2.2)/.7)); tk=ez((u-2.3)/.35); gv=ez((u-2.9)/.5)
    gx=770+34*bk; goose(c,gx,Y+24,1.12,-1,'sit',0,'angry' if .8<u<1.9 else 'sad' if u<3.7 else 'happy',BL if wr else None,t=u,rim='FFE0B0',hd=.5*(1-ez((u-3.6)/.5)))
    rh=(Lp(Lp(60,118,rc),30,tk),Lp(Lp(100,40,rc),14,tk)); rh=(Lp(rh[0],130,gv),Lp(rh[1],62,gv)); sv=wr*5*math.sin(u*36)
    man(c,'suri',430+sv*.4,Y+26,S1,1,96,.16+.1*gv,lf=(-74,0),rf=(50,0),lh=(Lp(-10,118,gv) if u>2.9 else 10,Lp(96,70,gv)) if not wr else (40,44),rh=rh if not wr else (74,30+sv),mood='worry' if u<1.3 else 'tender' if u<3.6 else 'smile',look=(.7,.5),t=u,wind=.8,rim='FFE0B0',scarf=BL if sc else None)
    if 2.45<u<3.55: hx_,hy=reach('suri',430,Y+26,S1,1,rh,96,.16+.1*gv); q=14*math.sin(u*9); tube(c,[(hx_-4,hy),(hx_-60,hy+40+q),(hx_-120,hy+26-q)],24,BL,None,ow=7); tube(c,[(hx_-4,hy),(hx_+40,hy+50-q),(hx_+30,hy+110)],24,BL,None,ow=7)
    c.restore(); pill(c,'It was her only scarf.',ez((u-3.7)*4),210,82)
def hut(c,t,se,snow_=0):
    sky(c,'4A2E3A','8A5640'); [(c.rectangle(-300,i*120,1700,6),fill(c,'000000',.18)) for i in range(13)]; c.rectangle(-300,1470,1700,1300); fill(c,'5E3A2C'); [(c.rectangle(-300,1470+i*84,1700,5),fill(c,'000000',.2)) for i in range(8)]
    rr(c,360,640,420,430,16); out(c,'8A5A3A',20); c.save(); c.rectangle(376,656,388,398); c.clip(); sky(c,*(('F0905A','FFE0A8'),('7C8CB0','C8CCD8'),('2A3468','7A88C0'))[se]); 
    if se==0: fall(c,t+3,OR,26,160,13)
    if se==1: c.save(); c.translate(0,30); rain(c,t,70); c.restore()
    if se==2: fall(c,t+3,('FFFFFF',),70,160,9); ell(c,560,1070,330,50); fill(c,'FFFFFF')
    c.restore(); c.move_to(570,650); c.line_to(570,1060); c.move_to(370,850); c.line_to(770,850); stroke(c,INK,11); c.rectangle(336,1072,468,26); out(c,'A8704A',8)
    glow(c,150,1200,520,'FFB45A',.55+.05*math.sin(t*9)); bar(c,60,1230,240,1230,16,'8A5A3A'); c.save(); c.translate(150,1140); lantern(c,t,1.5); c.restore()
def nest(c,x,y,front=1): 
    c.move_to(x-190,y-70); c.curve_to(x-170,y+30,x+170,y+30,x+190,y-70); c.curve_to(x+100,y-36,x-100,y-36,x-190,y-70); c.close_path(); out(c,'C98A4E',9); [(c.move_to(x-150+34*i,y-46+6*math.sin(i)),c.line_to(x-130+30*i,y-6),c.set_source_rgba(.3,.15,.05,.5),c.set_line_width(6),c.stroke()) for i in range(10)]
def e3(c,u,d):
    se=min(2,int(u/1.85)); v=u-se*1.85; c.save(); cam(c,v,1.85,1.16,1.24,560,1420); hut(c,u,se)
    if se==0:
        b=ez((v-.3)/.4); q=abs(math.sin(max(0,v-.75)*9))*(v<1.6); goose(c,700,Y+10,1.1,-1,'sit',0,'happy',BL,t=u,hd=.5+.7*q,rim='FFC98A'); nest(c,700,Y+50)
        man(c,'suri',340,Y+40,S1,1,98,.16,lf=(-74,0),rf=(50,0),lh=(10,90),rh=(Lp(60,128,b),Lp(90,26,b)),mood='smile',look=(.7,.4),t=u,rim='FFC98A',ice=0,hold=lambda c:[(ell(c,a,b_,13,13),out(c,'D9384A',5)) for a,b_ in((14,-16),(32,-8),(20,-32))])
    if se==1:
        goose(c,640,Y+6,1.1,-1,'sit',0,'sleep',BL,t=0,hd=1.3,rim='FFC98A'); nest(c,640,Y+46); man(c,'suri',400,Y+56,S1,1,62,.34,lf=(-90,0),rf=(70,0),lh=(60,70),rh=(120,64),mood='sleep',t=u*.4,tilt=.26,rim='FFC98A'); [text(c,'z',int(50+22*i),520+44*i,1050-80*i-24*v,'FFFFFF',ez(v*3-i*.5),900,ltr=True) for i in range(3)]
    if se==2:
        w=abs(math.sin(v*4.4)); goose(c,700,Y+20,1.1,-1,'stand',0,'happy',0,t=u,op=.25+.75*w,rim='FFC98A',scarf=BL); man(c,'suri',340,Y+40,S1,1,148-16*w,0,lh=(-110,-20-50*w),rh=(110,-20-50*w),mood='joy',t=u,rim='FFC98A')
    c.restore(); pill(c,('She fed it.','She kept it warm.','She taught it to try again.')[se],back(v,.25),210,(86,84,70)[se])
def e4(c,u,d):
    c.save(); cam(c,u,d,1.18,1.0,560,1430); cliffs(c,u+20,'grey',edge=640,leaf=0); fall(c,u,('FFFFFF',),16,120,8); flock(c,380+u*110,470,1.1,u,6,1,'4A4E70')
    v=u-1.2
    if v<0: goose(c,500,Y+16,1.05,1,'stand',0,'calm' if u<.6 else 'happy',0,BL,ez(u/.8),t=u,rim='E6E6F6')
    else: k=cl(v/3.4); x=560+Lp(0,470,k**1.2); y=Y-150+ (430*math.sin(min(1,v/1.15)*math.pi)*(v<1.15)) -(0 if v<1.15 else 760*ez((v-1.15)/2.1)); goose(c,x,y,Lp(1.0,.42,ez((v-1)/2.2)),1,'fly',math.sin(u*(15 if v<1.4 else 9)),'happy' if v>1.3 else 'cry',0,BL,t=u,rot=.35*math.cos(min(1,v/1.15)*math.pi*1.0+math.pi/1)*-1 if v<1.15 else -.28*(1-ez((v-1.6)/1.5)),wl=250,rim='E6E6F6')
    sh=1.5<u<2.6; man(c,'suri',Lp(230,330,ez((u-1.3)/.4)),Y+24,S1,1,146,.05+.12*sh,lh=(-36,96),rh=(Lp(80,120,sh),10) if u<2.9 else (92,-84+24*math.sin(u*8)),ha=(1.5,-.5 if u<2.9 else -1.2),mood='smile' if u<1.4 else 'shock' if u<2.7 else 'joy' if u<4 else 'cry',look=(.8,.8 if sh else -.9),t=u,wind=.6,rim='E6E6F6')
    c.restore(); pill(c,'Then she let it go.',ez((u-3.1)*4),210,86)
def e5(c,u,d):
    c.save(); cam(c,u,d,1.12,1.36,520,1480); cliffs(c,u+30,'storm',edge=1700,leaf=0); fl=ez((u-2.1)/.5); ic=.15+.55*ez((u-1)/3.4); storm(c,u,1,0)
    if u<2.1: man(c,'suri',Lp(300,480,u/2.1),Y+26,S1,1,140,.38+.04*math.sin(u*5),lh=(56,50),rh=(70,20),mood='strain',t=u,wind=1,rim='BFD0FF',ice=ic,**stride(u,4.2,34))
    else: man(c,'suri',490,Y+30,S1,1,Lp(140,88,fl),Lp(.38,.5,ez((u-3.4)/1)),lf=(Lp(-26,-78,fl),0),rf=(Lp(26,44,fl),0),lh=(Lp(56,36,fl),Lp(50,62,fl)),rh=(Lp(70,54,fl),Lp(20,60,fl)),mood='cry' if u<3.6 else 'sleep',t=u,wind=1-.3*fl,rim='BFD0FF',ice=ic,tilt=.2*ez((u-3.4)/1),look=(0,.6))
    [bar(c,Lp(700,760,ez((u-2.1)/.4))+i*24,Y+20+8*(i%2),Lp(860,900,ez((u-2.1)/.4))+i*10,Y+4+10*i,20,'7A5444') for i in range(3)] if u>2.1 else [bar(c,Lp(300,480,u/2.1)-150,Y-270+i*26,Lp(300,480,u/2.1)+10,Y-330+i*26,20,'7A5444') for i in range(3)]
    storm(c,u,1.1,1); tint(c,'120E38',.18*fl); c.restore(); pill(c,'Winter came. She had no scarf.',ez((u-.2)*4)*(1-ez((u-3.0)*4)),210,68)
def huddle(c,u,k,op=0,ice=0,mood='sleep',awake=0,rim='FFE0B0'):
    """k 0..1 the flock closes its wings over her; op opens them again"""
    cl_=k*(1-op); [goose(c,x,Y-20,1.1,f,'sit',0,'calm' if not awake else 'happy',0,t=u+i,op=1-.55*cl_,rim=rim,wl=250) for i,(x,f) in enumerate(((330,1),(790,-1)))]
    man(c,'suri',545,Y+30,S1,1,Lp(88,96,awake),Lp(.42,.02,awake),lf=(-78,0),rf=(44,0),lh=(36,62) if not awake else (-88,-30),rh=(54,60) if not awake else (88,-40+14*math.sin(u*8)),mood=mood,t=u,rim=rim,ice=ice,tilt=.2*(1-awake),wind=.2,scarf=BL if awake else None)
    for x,f in((250,1),(850,-1)):
        c.save(); c.translate(x,Y-90); c.scale(f,1); c.rotate(Lp(-1.25,.06,cl_)); wing(c,350,0,'9DB2D2'); c.restore(); goose(c,x-f*60,Y+56,1.16,f,'sit',0,'calm' if not awake else 'happy',0,BL if x>500 and not awake else None,t=u+x,op=0,rim=rim)
def e6(c,u,d):
    c.save(); cam(c,u,d,1.3,1.14,545,1440); cliffs(c,u+36,'storm',edge=1700,leaf=0); storm(c,u,1,0); g=ez((u-2.6)/1.4); glow(c,545,1420,620,'FFC070',.6*g); ic=.7*(1-ez((u-3.2)/1.8))
    if u<2.3:
        man(c,'suri',545,Y+30,S1,1,88,.42,lf=(-78,0),rf=(44,0),lh=(36,62),rh=(54,60),mood='sleep' if u<1.4 else 'sad',look=(.9,-.3),t=u,rim='BFD0FF',ice=.7,tilt=.2,wind=.7)
        v=u-.35; k=eout(v,1.0)
        if v>0: x,y=Lp(1250,850,k),Lp(700,Y+36,k); (goose(c,x,y-70*(k<.98),1.16,-1,'fly' if k<.98 else 'stand',math.sin(u*13),'open',0,BL,t=u,rim='CFE0FF',rot=0,wl=250,op=.7*(1-ez((v-1.05)/.3))))
        for i in range(4): z=eout(u-1.2-.12*i,1.0); z>0 and goose(c,Lp((-300,1400,-200,1300)[i],(210,900,330,790)[i],z),Lp(500+60*i,Y-60,z),.98,1 if i%2==0 else -1,'fly',math.sin(u*14+i),'open',0,t=u+i,rim='CFE0FF',wl=250)
    else: huddle(c,u,ez((u-2.4)/.8),0,ic,'sleep' if u<4.4 else 'peace')
    storm(c,u,.95*(1-.35*g),1,None); c.restore(); pill(c,'They remembered her.',ez((u-3.2)*4),210,82)
def e7(c,u,d):
    c.save(); cam(c,u,2.6,1.2,1.0,545,1460); cliffs(c,u+50,'dawn',edge=1700,leaf=0); fall(c,u,('FFFFFF',),26,70,8); op=ez((u-.35)/.8); flock(c,-100+u*120,760,.8,u,5,1,'6A6A9A'); huddle(c,u,1,op,0,'peace' if u<.9 else 'shock' if u<1.3 else 'joy',ez((u-.8)/.5),'FFF0D0')
    if u>1.6: [heart(c,545+60*math.sin(u*2+i*2.1),1010-190*((u*.45+i/3)%1),1.3,1-((u*.45+i/3)%1)) for i in range(3)]
    c.restore(); u>2.2 and moral(c,u-2.2,'Small care','grows big wings.')
SH=[(4.8,e1),(5.2,e2),(5.55,e3),(5.2,e4),(4.7,e5),(5.3,e6),(6.9,e7)]
def honk(m,t,v=.12,f=330):
    from stick import _env
    x=_env(.26); g=f*(1+.25*np.minimum(1,x/.1)-.2*x/.26); ph=2*np.pi*np.cumsum(g)/SR; m.add(t,v*np.minimum(1,x/.02)*np.minimum(1,(.26-x)/.08)*sum(np.sin(n*ph)/n**.6*np.exp(-((n*f-1300)/900)**2) for n in range(1,9)))
def audio(T,s):
    m=Fx(T); G=[CH_('E3 B3 E4 G4'),CH_('C3 G3 C4 E4'),CH_('G2 D3 B3 D4'),CH_('D3 A3 D4 F#4')]; mu=lambda t,q,b,v=.045:[strings(m,t+i*b,N_(n),b*1.25,v) for i,n in enumerate(q.split()) if n!='-']
    m.noise(0,s[2],150,900,.05,.4); play(m,m_:=(lambda m,t,f,v:m.pluck(t,f,v*1.6,1.6)),.05,s[2],G,.24,(0,1,2,3,2,1),.11,6); mu(.1,'B4 - G4 A4 B4 - E4 -',.55); [honk(m,q,.07) for q in(.1,.4)]; [honk(m,q,.13,420) for q in(.75,1.15,1.6)]; m.rise(.8,1.9,900,220,.05); m.thud(2.75); [m.step(3.3+i*.16) for i in range(8)]
    mu(s[1],'E4 F#4 G4 - B4 A4 G4 E4 D4 -',.52); honk(m,s[1]+.9,.10,380); m.chime(s[1]+3.6)
    play(m,keys,s[2],s[3],G,.31,(0,1,2,3,2,1),.10,6); mu(s[2],'G4 B4 D5 B4 C5 E5 D5 B4 A4 -',.55,.035); m.noise(s[2]+1.85,1.85,1500,6500,.025); [m.pop(s[2]+.8+i*.35,700,.06) for i in range(3)]; [m.noise(s[2]+3.75+i*.36,.2,200,1500,.09) for i in range(5)]; m.laugh(s[2]+4.2,5,430,.08)
    m.noise(s[3],s[4]-s[3],150,900,.05,.4); play(m,m_,s[3],s[4]-.2,G,.24,(0,1,2,3,2,1),.11,6); mu(s[3],'E4 - F#4 - B4 - E5 D5 B4 -',.52,.05); [m.noise(s[3]+1.2+i*.3,.2,150,1200,.08) for i in range(9)]; honk(m,s[3]+3.0,.09); honk(m,s[3]+3.4,.06)
    m.noise(s[4],s[6]-s[4]+.3,180,1100,.075,.5); m.noise(s[4],s[6]-s[4],1200,3600,.02,.7); m.pad(s[4],s[5]+1.2,[82.4,98,123.5],.045); mu(s[4]+.2,'E4 - D4 - B3 - G3 -',.6,.05); [m.step(s[4]+.2+i*.55) for i in range(4)]; m.thud(s[4]+2.3); [m.heart(s[4]+3+i*.95) for i in range(3)]
    [honk(m,s[5]+q,v,f) for q,v,f in((.2,.15,360),(.6,.15,400),(1.3,.12,330),(1.6,.10,300),(1.9,.12,360))]; [m.noise(s[5]+.4+i*.22,.18,150,1200,.09) for i in range(10)]; m.pad(s[5]+2.3,T,[98,146.8,246.9],.04); play(m,keys,s[5]+2.3,T-1.2,[G[1],G[2],G[3],G[2]],.27,(0,1,2,3,2,1),.10,6); mu(s[5]+2.4,'G4 B4 D5 - E5 D5 B4 D5 G5 - F#5 E5 D5 - G5 - - -',.5,.045)
    m.chime(s[6]+.9); m.laugh(s[6]+1.3,6,440,.10); [honk(m,s[6]+q,.07) for q in(1.5,1.8,2.9)]; [m.bird(s[6]+q) for q in(.3,2.2,4)]; bell(m,s[6]+2.3,N_('G5'),.06); return m.out()
if __name__=='__main__': main(SH,audio,'cine-wing.mp4')
