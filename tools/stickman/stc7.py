from tube import *; from clean import Song
Lp=L; Y=1610; S1=1.3; RD='FFB98A'; RH='FF9A5A'
def rope(c,bx,a,hand_): x0,y0=bx+math.sin(-a)*-204*1.0*.4,1580-572+200; c.move_to(x0,y0); c.curve_to(x0,(y0+hand_[1])/2,hand_[0],(y0+hand_[1])/2,*hand_); stroke(c,INK,15); c.move_to(x0,y0); c.curve_to(x0,(y0+hand_[1])/2,hand_[0],(y0+hand_[1])/2,*hand_); stroke(c,'E9D3A0',7)
def ringer(c,u,who,x,bx,v,mood,amp=1,f=1,tt=0,y=Y+20,rim=RD,look=(0,-.2)):
    p=math.sin(u*v); rh=(58,-40+62*p*amp); lh=(48,-4+62*p*amp); h=reach(who,x,y,S1,f,rh,146-14*p*amp,.05*p); return p,dict(hip=146-14*p*amp,lean=.05*p,lh=lh,rh=rh,ha=(-1.2,-1.2),mood=mood,t=u,rim=rim,look=look),h
def rings(c,x,y,u,v): 
    for i in range(3): z=(u*v/math.pi/1.0+i/3)%1; [(c.new_sub_path(),c.arc(x,y,150+230*z,a-.5,a+.5),c.set_source_rgba(1,.93,.65,.8*(1-z)),c.set_line_width(9),c.stroke()) for a in(0,math.pi)]
def e1(c,u,d):
    c.save(); cam(c,u,d,1.0,1.08,540,1440); v=8.5; ringing=u<1.7; a=.34*math.sin(u*v)*(1 if ringing else math.exp(-2*(u-1.7))); village(c,u,0,.04,0,1,770,a); ringing and rings(c,770,1110,u,v)
    if ringing: p,k,h=ringer(c,u,'timo',690,770,v,'joy'); rope(c,770,a,h); man(c,'timo',690,Y+20,S1,1,**k)
    else: rope(c,770,a,(800,1400)); man(c,'timo',650,Y+20,S1,-1,146-10*abs(math.sin(u*9)),-.10,lh=(20,60),rh=(74,-34),mood='joy',t=u,rim=RD,tilt=-.12)
    for i,(w,x0,x1) in enumerate((('gorr',-200,130),('lume',-380,300),('sela',-520,450))): 
        g=ez((u-.35-.12*i)/1.15); x=Lp(x0,x1,g); m='shock' if u<2.2 else ('brave' if w!='sela' else 'worry'); man(c,w,x,Y-6+22*(i%2),S1*.97,1,146,.20*(1-g)+.02,lh=(40,20) if u<2.2 else (44,60),rh=(70,-30) if u<2.2 else ((96,-10+10*math.sin(u*9)) if w=='gorr' else (52,66)),mood=m,t=u+i,rim=RD,**(stride(u+i*.3,12,46) if .1<g<.97 else {}))
    c.restore(); pill(c,'He rang the bell for fun.',ez((u-.2)*4)*(1-ez((u-2.5)*5)),210,80); pill(c,'Again and again.',ez((u-2.8)*4),210,92)
def e2(c,u,d):
    # alone on the slope: the ground opens
    c.save(); sh=(u>1.0)*(1-ez((u-3.6)/.8)); cam(c,u,d,1.08,1.24,520,1460); c.translate(8*math.sin(u*63)*sh,7*math.sin(u*51)*sh); g=ez((u-1.3)/1.6); volcano(c,u+6,.45,.1+.75*g,0)
    p=C.LinearGradient(0,1440,0,1950); p.add_color_stop_rgb(0,*hx('8A5A6E')); p.add_color_stop_rgb(1,*hx('34243E')); c.move_to(-300,1470); [c.line_to(x,1500-.07*(x-540)+8*math.sin(x*.02)) for x in range(-300,1500,30)]; c.line_to(1500,2700); c.line_to(-300,2700); c.close_path(); c.set_source(p); c.fill_preserve(); stroke(c,INK,9)
    pts=[(1100,1560),(960,1590),(880,1566),(780,1606),(690,1590),(600,1624)]; n=max(1,int(1+g*5)); glow(c,840,1600,420*g+1,'FF6A2A',.7*g)
    for w,cc in((46*g+4,INK),(30*g+1,'FF6A2A'),(12*g+.5,'FFE08A')): c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:n+1]]; stroke(c,cc,w)
    flock(c,1200-u*330,760-u*40,1.1,u*1.4,7,-1,'2E2244') if u>.9 else None
    back_=ez((u-3.4)/.3); x=Lp(300,360,ez(u/.9))-430*ein(u-3.5,1.4); man(c,'timo',x,Y,S1*1.15,1 if u<3.45 else -1,146,.05+.2*back_ - .10*(1.3<u<3.4),lh=(-36,96) if u<1.1 else (-70,10),rh=(60,90) if u<1.1 else (76,-14),mood='smile' if u<1.0 else 'shock',look=(.8,.6) if u>1.3 else (.5,0),t=u,rim=RH,**(stride(u,13,50) if u>3.5 else stride(u,6,30) if u<.9 else {}))
    ash(c,u,int(26*g)); c.restore(); pill(c,'Then one night, it was real.',ez((u-1.5)*4),210,74)
def e3(c,u,d):
    c.save(); cam(c,u,d,1.04,1.12,540,1440); v=10; a=.38*math.sin(u*v); village(c,u+12,.7,.75,0,1,790,a); rings(c,790,1110,u,v); p,k,h=ringer(c,u,'timo',705,790,v,'cry' if u>2.6 else 'strain',rim=RH); rope(c,790,a,h); man(c,'timo',705,Y+20,S1,1,**k)
    lv=ez((u-3.2)/.4)
    for i,(w,x) in enumerate((('gorr',120),('lume',300),('fenn',455))): X=x-330*ein(u-3.4-.12*i,1.9); man(c,w,X,Y-4+24*(i%2),S1*.97,1 if lv<.5 else -1,146,.0 if lv<.5 else .08,lh=(40,58),rh=(62,50) if not(w=='gorr' and 1.4<u<3) else (94,-14+8*math.sin(u*10)),mood=('brave','joy','joy')[i] if u<3.2 else 'peace',t=u+i,rim=RH,tilt=.05*math.sin(u*7+i),**(stride(u+i*.3,7,34) if u>3.5 else {}))
    ash(c,u,18); c.restore(); pill(c,'"Not this time, boy."',ez((u-.9)*4),210,86)
def e4(c,u,d):
    # one person looks closer
    c.save(); z=ez((u-.8)/1.2)*(1-ez((u-3.3)/.6)); cam(c,1,1,1,1.12+.34*z,600,1400); ring=u>3.5; v=10; a=.40*math.sin(u*v)*ring; village(c,u+18,.85,.85,0,1,800,a); ring and rings(c,800,1110,u,v)
    kn=ez((u-1.0)/.5)*(1-ez((u-3.0)/.4)); x=Lp(130,415,ez(u/1.0)); 
    if ring:
        p,k,h=ringer(c,u,'timo',700,800,v,'brave',rim=RH); rope(c,800,a,h); man(c,'timo',700,Y+34,S1,1,**k); p,k,h=ringer(c,u,'sela',890,800,v,'brave',f=-1,rim=RH); rope(c,800,a,h); man(c,'sela',890,Y,S1,-1,**k)
    else:
        rope(c,800,0,(800,1400)); hold=u>1.9; man(c,'timo',620,Y+20,S1,-1,140,.04,lh=(20,80) if not hold else (60,30),rh=(48,52+4*math.sin(u*26)) if not hold else (84,24+3*math.sin(u*26)),mood='cry' if u<2.9 else 'shock',look=(.7,.1),t=u,rim=RH); man(c,'sela',x+(240*ez((u-3.05)/.45)),Y+14,S1,1,Lp(148,100,kn),.05+.12*kn,lf=(Lp(-26,-72,kn),0) if kn>0 or u>1 else None or (-26,0),rf=(Lp(26,48,kn),0),lh=(-20,100) if not hold else (92,40),rh=(60,90) if not hold else (110,36),mood='worry' if u<2.2 else 'tender' if u<2.9 else 'brave',look=(.8,.3),t=u,rim=RH)
    ash(c,u,22); c.restore(); pill(c,'Only one person looked closer.',ez((u-.6)*4)*(1-ez((u-3.1)*5)),210,68); pill(c,'She believed him.',ez((u-3.4)*4),210,90)
def e5(c,u,d):
    er=ez((u-.55)/.35); c.save(); cam(c,u,d,1.0,1.10,560,1420); q=max(0,u-.6); sh=er*(.45+.8*math.exp(-1.6*q)); c.translate(12*math.sin(u*61)*sh,11*math.sin(u*53)*sh); village(c,u+24,.75,.9,er,1,870,.12*math.sin(u*9)*math.exp(-u))
    run=ez((u-1.3)/.3)
    for i,(w,x,m) in enumerate((('fenn',80,'shock'),('lume',250,'shock'),('gorr',455,'strain'),('sela',650,'brave'),('timo',830,'brave'))):
        X=x+(u-1.3)*62*run+[-90,-70,-40,0,30][i]; man(c,w,X,Y+10+26*(i%2),S1*.98,1 if run>.1 or i>2 else 1,142,.05+.27*run,lh=(-78,40+30*math.sin(u*11+i)) if run>.5 else (-50,-30),rh=((88,24-30*math.sin(u*11+i)) if w!='timo' else (112,-40)) if run>.5 else (70,-50),mood=m if u>.5 else ('joy' if i<2 else 'brave'),look=(.3,-1) if run<.3 else (.4,0),t=u+i,rim=RH,wind=.5*run,**(stride(u+i*.27,12,52) if run>.2 else {}))
    ash(c,u*1.6,60); tint(c,'FF5A1E',.10*er); c.restore(); u>.55 and (c.save(),tint(c,'FFF0D0',.75*math.exp(-7*(u-.55))),c.restore()); pill(c,'Everybody ran. Together.',ez((u-2.0)*4),210,82)
def e6(c,u,d):
    # safe on the hill across the river; the village glows, empty
    c.save(); cam(c,u,d,1.10,1.26,540,1430); volcano(c,u+34,1,.8,.55); c.rectangle(-400,1380,2000,260); fill(c,'2A2A58'); [(c.move_to(x,1400+(x*7)%60),c.line_to(x+90,1400+(x*7)%60),c.set_source_rgba(1,.6,.3,.5),c.set_line_width(6),c.stroke()) for x in range(-300,1300,120)]
    p=C.LinearGradient(0,1500,0,1950); p.add_color_stop_rgb(0,*hx('4E5E86')); p.add_color_stop_rgb(1,*hx('1A1C3C')); c.move_to(-300,1520); [c.line_to(x,1500+16*math.sin(x*.006)) for x in range(-300,1500,30)]; c.line_to(1500,2700); c.line_to(-300,2700); c.close_path(); c.set_source(p); c.fill_preserve(); stroke(c,INK,9)
    kn=ez((u-1.0)/.6); hg=ez((u-3.0)/.45); man(c,'sela',925,Y,S1*.97,-1,148,.03,lh=(30,60),rh=(46,54),mood='tender',t=u+1,rim=RD); man(c,'lume',130,Y-6,S1*.95,1,148,.04,lh=(40,40),rh=(52,34),mood='worry' if u<2.6 else 'tender',t=u,rim=RD)
    man(c,'timo',Lp(655,600,hg),Y+24,S1*1.08,-1,146,.02+.14*hg,lh=(Lp(-26,70,hg),Lp(96,30,hg)),rh=(Lp(24,96,hg),Lp(96,4,hg)),mood='sad' if u<1.7 else 'shock' if u<2.7 else 'cry' if u<3.6 else 'peace',look=(.7,.0),t=u,rim=RD)
    man(c,'gorr',Lp(370,400,hg),Y+36,S1,1,Lp(148,96,kn),.05+.10*kn+.05*hg,lf=(Lp(-26,-78,kn),0),rf=(Lp(26,50,kn),0),lh=(Lp(-30,104,hg),Lp(100,20,hg)),rh=(Lp(Lp(60,100,ez((u-1.8)/.4)),118,hg),Lp(Lp(90,30,ez((u-1.8)/.4)),44,hg)),mood='sad' if u<3.0 else 'tender',look=(.7,.2),t=u,rim=RD,tilt=.14*kn*(1-hg)); ash(c,u*.6,16); c.restore(); pill(c,'"You saved us all."',ez((u-1.7)*4),210,90)
def e7(c,u,d):
    c.save(); cam(c,u,2.6,1.2,1.0,540,1450); sky(c,'6FA8E8','FFE0B8'); sun(c,250,900,110,u,'FFD35A'); cloud(c,(u*14+700)%1400-150,330,1.1); 
    c.move_to(120,1520); c.curve_to(420,1300,540,1010,604,860); c.curve_to(650,890,730,890,776,860); c.curve_to(840,1010,960,1300,1290,1520); c.close_path(); out(c,'9A86B8',8); [(ell(c,690-120*z,840-330*z,34+70*z,28+56*z),fill(c,'FFFFFF',.4*(1-z))) for z in((u*.12+i/5)%1 for i in range(5))]
    for x,w,h,cc,rc in((60,250,260,'F0C08A','D9624A'),(1010,250,240,'F0D09A','5E9AB0')): house2(c,x,1500,w,h,cc,rc,0,0,2)
    p=C.LinearGradient(0,1480,0,1950); p.add_color_stop_rgb(0,*hx('A8D070')); p.add_color_stop_rgb(1,*hx('5A9450')); c.move_to(-300,1505); [c.line_to(x,1500+8*math.sin(x*.01)) for x in range(-300,1500,30)]; c.line_to(1500,2700); c.line_to(-300,2700); c.close_path(); c.set_source(p); c.fill_preserve(); stroke(c,INK,8); grass(c,'5E9A4A',u)
    v=5; a=.26*math.sin(u*v); bellframe(c,560,1580,a); p_,k,h=ringer(c,u,'timo',480,560,v,'joy',y=Y+34,rim='FFF0C0'); rope(c,560,a,h); man(c,'timo',480,Y+34,S1,1,**k); b=20*abs(math.sin(u*5))
    for i,(w,x,f) in enumerate((('gorr',150,1),('lume',310,1),('sela',800,-1),('fenn',960,-1))): man(c,w,x,Y+12+30*(i%2)-b*(i%2),S1*.95,f,150,.02,lh=(-100,-50+14*math.sin(u*8+i)),rh=(110,-64-14*math.sin(u*8+i)),mood='joy',t=u+i,rim='FFF0C0')
    fall(c,u,('F7A8C0','FFFFFF','F5C83A','8FD07A'),26,130,11); c.restore(); u>2.0 and moral(c,u-2.0,'Listen first.','Judge later.')
SH=[(4.7,e1),(4.9,e2),(5.2,e3),(5.2,e4),(4.7,e5),(5.3,e6),(7.4,e7)]
def audio(T,s):
    S=Song(T); vc=S.inst(42,vol=100,pan=80); st=S.inst(48,vol=84,pan=52,rev=75); pi=S.inst(0,vol=100,pan=62); pz=S.inst(45,vol=96,pan=44); fl=S.inst(73,vol=84,pan=72,rev=80); hn=S.inst(60,vol=92,pan=40,rev=75); tk=S.inst(116,vol=112,rev=50); hp=S.inst(46,vol=92,pan=88,rev=75); tm=S.inst(47,vol=104,rev=60)
    # 1 the prank: light, sneaky pizzicato and flute
    pz.seq(.05,'D3 A3 F4 A3 D3 A3 F4 A3 C3 G3 E4 G3 C3 G3 E4 G3 Bb2 F3 D4 F3 A2 E3 C#4 A3',.2,88); fl.seq(.45,'D5 F5 A5:2 G5 F5 E5:2 C5 E5 G5:2 F5 E5 D5:2',.2,74); [S.bell(i*math.pi/8.5*2+.18,'G4',62) for i in range(3)]; S.steps(.4,1.6,.17,.09)
    # 2 the slope: low strings, the ground shakes
    st.pad(s[1],s[2],['D3 F3 A3','D3 F3 Bb3'],2.45,50); pi.seq(s[1]+.1,'A4:2 F4:2',.36,58); S.rumble(s[1]+1.0,3.4,.34); vc.seq(s[1]+1.3,'D2:2 Eb2:2 E2:2 F2:2 F#2:2',.35,96); tm.n(s[1]+1.3,'D2',1,100); st.seq(s[1]+1.4,'D5+Eb5:3 -:1 E5+F5:3',.45,64); S.steps(s[1]+3.6,s[2],.13,.12)
    # 3 nobody listens: urgent bell, repeated strings, then it empties
    v=math.pi/10*2; [S.bell(s[2]+.12+i*v,'G4',84-3*max(0,i-4)) for i in range(8)]; vc.arp(s[2],s[3]-.5,['D2 A2 D3 F3','Bb1 F2 Bb2 D3','G1 D2 G2 Bb2','A1 E2 A2 C#3'],.157,(0,1,2,1),8,84,.2); st.seq(s[2]+.1,'D4+F4:4 D4+G4:4 Bb3+F4:4 A3+E4:4',.31,62); hn.seq(s[2]+3.0,'A3:2 G3:2 F3:3',.36,64)
    # 4 one person looks closer: solo piano and cello; then both ring
    pi.arp(s[3]+.1,s[3]+3.3,['D3 A3 D4 F4','Bb2 F3 Bb3 D4'],.27,(0,1,2,3,2,1),6,74); vc.seq(s[3]+.4,'A3:2 F3:1 G3:1 A3:2 D4:3',.36,96); [S.bell(s[3]+3.62+i*v,'G4',98) for i in range(3)]; tk.seq(s[3]+3.55,'D2 D2 - D2 D2 - D2 D2',.2,92); st.seq(s[3]+3.5,'D4+F4+A4:4 F4+Bb4+D5:4',.21,76)
    # 5 eruption and running
    e=s[4]+.55; S.boom(e,.6); S.rumble(e+.3,4.2,.15); tm.n(e,'D2',2,120); hn.n(e,'D3 A3 D4',1.4,104); S.drum.n(e,49,2,96)
    b=.18; vc.arp(s[4]+1.3,s[5]-.1,['D2 D3 A2 D3','F2 F3 C3 F3','G2 G3 D3 G3','A2 A3 E3 A3'],b,(0,1,2,1),4,100,.16); tk.arp(s[4]+1.3,s[5]-.1,['D2 A2'],b*2,(0,1,0,0),4,96,.3); st.seq(s[4]+1.35,'D5:3 F5:1 E5:2 C5:2 D5:3 A5:1 G5:2 F5:2 E5:2',b,84); hn.seq(s[4]+1.35,'D4:4 C4:4 Bb3:4 A3:6',b,86); S.steps(s[4]+1.35,s[5]-.1,.12,.10)
    # 6 the apology: warm piano, cello
    S.wind(s[5],s[6]+1,.035); pi.arp(s[5]+.2,s[6]+.1,['F2 C3 A3 C4','G2 D3 Bb3 D4','C3 G3 C4 E4','F2 C3 A3 F4'],.30,(0,1,2,3,2,1),5,74); st.pad(s[5]+1.6,s[6]+.2,['F3 A3 C4','G3 Bb3 D4','G3 C4 E4'],1.3,46); vc.seq(s[5]+.6,'C4:3 A3:1 Bb3:2 D4:2 C4:4 E4:2 F4:3',.29,98); hp.seq(s[5]+3.0,'F4 A4 C5 F5 A5 C6',.09,64)
    # 7 morning: everything opens, the bell in time with the picture
    t=s[6]; b=.314; [S.bell(t+.32+i*b*4,'F4' if i%2==0 else 'C4',74) for i in range(5)]; pi.arp(t,T-1.4,['F2 C3 A3 C4 F4','C3 G3 C4 E4 G4','D3 A3 D4 F4 A4','Bb2 F3 Bb3 D4 F4'],b/2,(0,1,2,3,4,3,2,1),8,70); st.pad(t,T-1.2,['F3 A3 C4 F4','E3 G3 C4 E4','F3 A3 D4 F4','F3 Bb3 D4 F4'],b*4,62); fl.seq(t+.02,'C5:2 F5 A5 G5:2 E5:2 F5 A5 D6:2 C6:1 Bb5 A5 G5 A5:4 F5:4',b,88); hn.seq(t,'F3:4 C3:4 D3:4 Bb2:4 F3:5',b,60); hp.seq(t+2.0,'F4 A4 C5 F5 A5 C6 F6',.07,66); [S.birds(t+q,56) for q in(.6,3.1)]
    return S.out()
if __name__=='__main__': main(SH,audio,'cine-bell.mp4')
