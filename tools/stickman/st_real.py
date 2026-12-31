import sys
from tube import *
Lp=lambda a,b,k:a+(b-a)*k
def pines(c,sx,y,h,col,n=9,seed=1,gap=170):
    q=random.Random(seed)
    for i in range(n):
        x=(i*gap+q.randint(-30,30)-sx)%(n*gap)-120; H_=h*(.75+.5*q.random())
        for j in range(4): w=H_*(.13+.075*j); yy=y-H_+H_*.2*j; c.move_to(x,yy-H_*.06); c.line_to(x+w,yy+H_*.27); c.line_to(x-w,yy+H_*.27); c.close_path(); fill(c,col)
        c.rectangle(x-H_*.03,y-H_*.12,H_*.06,H_*.14); fill(c,col)
def world(c,t,sx=0,calm=0,glowx=None):
    sky(c,mix('0B1230','0E1B45',calm),mix('5B7FB0','6E9ACB',calm))
    if calm:
        for i,(cc,o) in enumerate((('4FE0A8',0),('5BC0F0',1.5),('A67BF0',3))):
            c.move_to(-20,420+i*70); [c.line_to(x,420+i*70+60*math.sin(x*.006+t*.6+o)) for x in range(-20,1120,30)]; [c.line_to(x,170+i*50+60*math.sin(x*.006+t*.6+o)) for x in range(1100,-40,-30)]; c.close_path(); fill(c,cc,.16*calm)
        stars(c,t,70)
    q=random.Random(6)
    for L,col,y0,am in((0,'31466F',1130,250),(1,'24365C',1230,190)):
        c.move_to(-60,1500); x=-60
        for i in range(12): c.line_to(i*125-60-(sx*.08*(L+1))%125,y0-am*(.35+.65*((i*7+L*3)%5)/4))
        c.line_to(1300,1500); c.close_path(); fill(c,col)
    pines(c,sx*.3,1420,330,'1B2B4D',9,2); pines(c,sx*.55,1470,430,'131F3C',7,5,230)
    p=C.LinearGradient(0,1430,0,1920); p.add_color_stop_rgb(0,*hx('C9DDF2')); p.add_color_stop_rgb(1,*hx('6E8FBE')); c.move_to(-20,1470); [c.line_to(x,1462+22*math.sin((x+sx)*.006)+9*math.sin((x+sx)*.017)) for x in range(-20,1120,20)]; c.line_to(1110,2700); c.line_to(-20,2700); c.close_path(); c.set_source(p); c.fill()
def storm(c,t,k=1,front=1,gapx=None):
    q=random.Random(9 if front else 4); c.set_line_cap(1)
    for i in range(int((120 if front else 70)*k)):
        z=.5+q.random(); y=q.randint(150,1900)+40*math.sin(t*2+i); x=1300-((q.random()*1500+t*1500*z)%1500); 
        if gapx and x<gapx and abs(y-1420)<330: continue
        l=(26+70*q.random())*z; c.move_to(x,y); c.line_to(x+l,y-l*.16); c.set_source_rgba(1,1,1,(.55 if front else .3)*z); c.set_line_width(3+4*z); c.stroke()
        if i%3==0: ell(c,x,y+20,5*z,5*z); fill(c,'FFFFFF',.85)
    for i in range(3): fog(c,t*3+i,.10*k,'DCEBFA',5)
def cabin(c,x,y,s=1,door=1,lit=1,fl=0,who=None):
    c.save(); c.translate(x,y); c.scale(s,s)
    if lit: glow(c,0,-150,620,'FFB04D',.55*lit)
    for i in range(7): rr(c,-250,-330+i*48,500,50,22); out(c,('8A5432','7A4829')[i%2],7)
    c.move_to(-310,-320); c.line_to(0,-560); c.line_to(310,-320); c.close_path(); out(c,'5A3524',9); c.move_to(-318,-330); c.line_to(0,-585); c.line_to(318,-330); c.line_to(286,-316); c.line_to(0,-540); c.line_to(-286,-316); c.close_path(); out(c,'F1F8FF',7)
    c.rectangle(120,-560,60,130); out(c,'6B4A44',7); [(ell(c,150+30*math.sin(fl*1.4+i)+i*16,-600-i*56,24+9*i,20+7*i),fill(c,'DDE6F2',.35-.07*i)) for i in range(4)]
    rr(c,90,-240,120,110,10); out(c,'FFD98A' if lit else '33405F',9); c.move_to(150,-240); c.line_to(150,-130); c.move_to(90,-185); c.line_to(210,-185); stroke(c,INK,6)
    c.rectangle(-150,-236,140,240); out(c,'FFE2A0',9)
    if who: who()
    w=140*(1-door*.86); c.move_to(-150,-236); c.line_to(-150+w,-236-24*door); c.line_to(-150+w,4+20*door); c.line_to(-150,4); c.close_path(); out(c,'A8653A',8)
    c.restore()
Y=1600
def e1(c,u,d):
    cam(c,u,d,1.0,1.1,560,1450); world(c,u,u*110); storm(c,u,1,0); g=dict(wind=1,rim='A9D0FF')
    for i,(w,x,m) in enumerate((('kobo',170,'strain'),('moss',370,'worry'),('pip',545,'strain'),('rubi',700,'strain'),('sol',880,'worry'))):
        k=8*math.sin(u*9+i); slip=0
        if w=='pip': slip=70*ez((u-2.4)/.7)*(1-ez((u-3.6)/.7)); m='shock' if u>2.4 else m
        man(c,w,x-slip,Y+(i%2)*26,1.02,1,146,.36+.05*math.sin(u*5+i),lh=(40,70+k),rh=(62,-6+k),mood=m,t=u+i,**stride(u+i*.4,4.6,38),**g)
    storm(c,u,1)
def e2(c,u,d):
    cam(c,u,d,1.05,1.24,620,1440); world(c,u,u*60+400); q=eout(u-.2,1.0); storm(c,u,1,0,760 if u>1.2 else None)
    for i,(w,x) in enumerate((('kobo',130),('moss',290),('pip',420),('rubi',545))): r=ez((u-1.5-.12*i)/.6); man(c,w,x+30*r,Y+(i%2)*22,1.0,1,148,Lp(.36,.08,r),lh=(Lp(40,-10,r),110),rh=(Lp(62,30,r),Lp(0,96,r)),mood='strain' if r<.4 else 'smile',t=u+i,wind=1-.85*r,rim='A9D0FF',**stride(u+i*.4,3.4,24))
    man(c,'sol',Lp(690,790,q),Y+8,1.1,1,144,Lp(.36,.24,q),lf=(-86*q-20,0),rf=(44*q+20,0),lh=(Lp(20,-20,q),Lp(90,-66,q)),rh=(Lp(40,104,q),Lp(80,-28,q)),ha=(-1.7,-.5),mood='brave' if u>.9 else 'worry',t=u,wind=1,rim='CFE6FF',ice=.12*q)
    if u>1:
        for i in range(12): z=(u*1.9+i/12)%1; up=-1 if i%2 else .55; c.move_to(960-150*z,1330+up*(30+190*z**.6)); c.curve_to(880-260*z,1330+up*(70+230*z**.6),760-300*z,1330+up*(130+230*z**.6),640-420*z,1330+up*(150+240*z**.6)); c.set_source_rgba(1,1,1,.6*math.sin(math.pi*z)); c.set_line_width(7); c.stroke()
    storm(c,u,.8,1,800)
def e3(c,u,d):
    ic=.12+.68*ez(u/(d-.6)); cam(c,u,d,1.5,1.22,700,1380); world(c,u,u*70+900); 
    cx=Lp(1330,1030,ez((u-2.6)/2.2)); glow(c,cx,1390,420,'FFB04D',.75*ez((u-2.4)/1)); cabin(c,cx,1500,.34,.0,1,u)
    storm(c,u,1,0,700)
    for i,(w,x) in enumerate((('kobo',60),('moss',220),('pip',350),('rubi',480))): man(c,w,x,Y+(i%2)*22,1.0,1,150,.12,lh=(-10,112),rh=(30,96) if u<3.4 else (90,-30+8*math.sin(u*8)),mood='smile' if u<3.3 else 'joy',t=u+i,wind=.2,rim='A9D0FF',**stride(u+i*.4,3.6,28))
    man(c,'sol',720,Y+8,1.1,1,142-8*ic,.27+.03*math.sin(u*3),lh=(-20,-60+20*ic),rh=(100,-24+20*ic),ha=(-1.7,-.5),mood='brave' if u<2 else 'strain',t=u,wind=1-.5*ic,rim='E6F4FF',ice=ic,**stride(u,2.6,34)); storm(c,u,.8,1,740)
def e4(c,u,d):
    cam(c,u,d,1.12,1.0,620,1420); world(c,u,1300); op=1-ez((u-3.7)/.5); cabin(c,700,1560,1.12,op,.55+.45*op,u); storm(c,u,.7,0)
    for i,(w,dl) in enumerate((('kobo',0),('rubi',.55),('moss',1.1),('pip',1.75))):
        z=ez((u-dl)/1.45); x=Lp(-60-60*i,590,z)
        if z<1: man(c,w,x,Lp(Y+30,1566,z),Lp(1.0,.8,z),1,148,.16,lh=(-30,70),rh=(70,20),mood='joy',t=u+i,wind=.4,rim='FFD9A0',**stride(u+i*.3,10,46))
    man(c,'sol',250,Y+96,1.12,1,136-26*ez((u-3.9)/1),.12+.12*ez((u-3.9)/1),lf=(-34,0),rf=(40,0),lh=(-14,118),rh=(Lp(96,30,ez((u-3.2)/.8)),Lp(-20,112,ez((u-3.2)/.8))),mood='tender' if u<3.7 else 'sad',t=u,rim='CFE6FF',ice=.86,wind=.5,look=(1,0)); storm(c,u,.9)
def inside(c,t,win=1):
    sky(c,'6B3D2A','8A5436'); [(c.rectangle(-20,i*130,1130,6),fill(c,'000000',.2)) for i in range(12)]; c.rectangle(-20,1440,1130,600); fill(c,'5A3322'); [(c.rectangle(-20,1440+i*90,1130,5),fill(c,'000000',.22)) for i in range(6)]
    rr(c,640,620,340,370,16); out(c,'16244A',20); c.save(); c.rectangle(650,630,320,350); c.clip(); sky(c,'0E1838','4A6A9C'); 
    if win: man(c,'sol',800,1090,.86,-1,120,.2,lh=(-10,110),rh=(20,112),mood='sleep',t=0,ice=.95,shadow=0,rim='CFE6FF')
    q=random.Random(3); [(ell(c,980-((q.random()*400+t*320)%400),640+q.random()*340,5,5),fill(c,'FFFFFF',.8)) for _ in range(26)]; c.restore(); c.move_to(810,630); c.line_to(810,980); c.move_to(650,805); c.line_to(970,805); stroke(c,INK,11); c.rectangle(620,990,380,26); out(c,'8A5432',8)
    rr(c,40,900,330,560,20); out(c,'8C7A78',11); rr(c,95,1120,220,340,60); out(c,'1D1420',9); glow(c,205,1380,560,'FF9A3D',.6+.06*math.sin(t*11))
    for i,(w,h,cc) in enumerate(((78,210,'FF6A2B'),(54,150,'FFA63D'),(30,95,'FFE38A'))): h*=1+.1*math.sin(t*(9+i)+i); c.move_to(205-w,1448); c.curve_to(205-w,1448-h*.6,205-w*.2,1448-h*.6,205+9*math.sin(t*7+i),1448-h); c.curve_to(205+w*.3,1448-h*.6,205+w,1448-h*.6,205+w,1448); c.close_path(); fill(c,cc)
def mug(c): rr(c,-17,-30,34,40,7); out(c,'E9F2F7',6); [(c.move_to(-6+i*12,-38),c.curve_to(-12+i*12,-52,2+i*12,-60,-6+i*12,-74),c.set_source_rgba(1,1,1,.6),c.set_line_width(5),c.stroke()) for i in range(2)]
def e5(c,u,d):
    z=ez((u-2.2)/2.4); c.translate(640,1180); c.scale(1+.5*z,1+.5*z); c.translate(-640-60*z,-1180+70*z); inside(c,u); see=u>2.1; j=6*math.sin(u*9)
    man(c,'kobo',330,Y+30,1.0,1,150,.02,rh=(62,20+j),lh=(-30,110),mood='joy',t=u,rim='FFC27A'); man(c,'rubi',480,Y+66,1.0,-1,150,.02,rh=(60,24-j),lh=(-30,110),mood='joy',t=u+1,rim='FFC27A'); man(c,'moss',930,Y+50,.98,-1,150,.03,rh=(60,30+j),lh=(-24,112),mood='smile',t=u+2,rim='FFC27A')
    for x,y,f in((330,Y+30,1),(480,Y+66,-1),(930,Y+50,-1)): c.save(); c.translate(x+f*64,y-262+(j if x!=480 else -j)); mug(c); c.restore()
    man(c,'pip',Lp(650,710,ez((u-2.5)/.7)),Y+26,1.12,1,150,0,lh=(-20,96),rh=(24,96) if u<3 else (46,-34),ha=(1.5,-1.2),mood='worry' if u<2.7 and not see else ('smile' if u<1.2 else 'shock'),t=u,look=(.9,-1) if see else (0,0),rim='FFC27A')
def frozen(c,x,u,ic,m,h=110,**k): man(c,'sol',x,Y+60,1.18,-1,h,.22,lf=(-46,0),rf=(48,0),lh=(-10,112),rh=(26,112),mood=m,t=u,ice=ic,rim='E6F4FF',**k)
def e6(c,u,d):
    cam(c,u,d,1.05,1.32,460,1440); world(c,u,1300); op=ez((u-.5)/.35); cabin(c,860,1540,1.0,op,.5+.5*op,u); storm(c,u,.9*(1-.4*ez((u-3)/2)),0)
    if op>.1: c.move_to(715,1310); c.line_to(790,1310); c.line_to(380,2400); c.line_to(-420,2400); c.close_path(); fill(c,'FFD58A',.3*op)
    r=eout(u-.9,1.5); hug=ez((u-2.7)/.45); frozen(c,330,u,.95-.25*hug,'sleep' if u<3.7 else 'tender',tilt=.1*hug,scarf='E23F3F' if u>3.3 else None)
    if u>.8: man(c,'pip',Lp(790,452,r),Lp(1550,Y+62,r),1.12,-1,150,.16+.22*hug,lh=(Lp(20,72,hug),Lp(60,-26,hug)),rh=(Lp(60,96,hug),Lp(10,-6,hug)),mood='shock' if u<2.2 else 'cry',t=u,wind=.5,rim='FFD9A0',scarf=None if u<3.3 else 'none',**(stride(u,13,46) if r<.97 else {})); storm(c,u,.7*(1-.5*ez((u-3)/2)))
def e7(c,u,d):
    k=ez(u/2.6); cam(c,u,d,1.24,1.06,470,1430); world(c,u,1300,k); cabin(c,930,1530,.9,1,1,u); ic=.7*(1-ez((u-1)/1.8)); arr=eout(u,1.1)
    man(c,'kobo',Lp(860,250,arr),Y+20,1.06,1,150,.2,lh=(70,-6),rh=(92,-20),mood='tender',t=u,rim='FFD9A0',**(stride(u,12,40) if arr<.97 else {})); man(c,'moss',Lp(900,660,arr),Y+24,1.0,-1,150,.2,lh=(70,-6),rh=(92,-20),mood='tender',t=u+1,rim='FFD9A0',**(stride(u,12,40) if arr<.97 else {}))
    frozen(c,455,u,ic,'tender' if u<2.6 else 'joy',Lp(110,146,ez((u-1.6)/1)),scarf='E23F3F'); man(c,'rubi',Lp(940,585,eout(u-.2,1.1)),Y+70,1.02,-1,150,.24,lh=(76,-10),rh=(98,-26),mood='cry' if u<2.6 else 'joy',t=u+2,rim='FFD9A0'); man(c,'pip',352,Y+92,1.12,1,150,.2,lh=(60,-20),rh=(84,-8),mood='joy',t=u,rim='FFD9A0',scarf='none')
    if .9<u<2.8:
        q=random.Random(8)
        for i in range(22): z=(u-.9)/1.9; x0,v=q.randint(-90,90),q.randint(-160,160); c.save(); c.translate(455+x0+v*z,1330-120*z*(1+i%3*.5)+620*z*z); c.rotate(z*7+i); c.move_to(0,-13); c.line_to(11,9); c.line_to(-11,9); c.close_path(); fill(c,'E6F7FF',1-z*.5); c.restore()
    fall(c,u,('FFFFFF',),34,70,8); c.identity_matrix()
    if u>3: moral(c,u-3,'Look back for the one','who walked in front')
def lift(f,k=1.28,x=540,y0=1450,y1=1240):
    def g(c,u,d): c.translate(540,y1); c.scale(k,k); c.translate(-x,-y0); f(c,u,d)
    return g
SH=[(4.6,lift(e1,1.06,575)),(4.6,lift(e2,1.08,640)),(5.2,lift(e3,1.05,560,1450,1300)),(5.4,lift(e4,1.16,590)),(5.2,lift(e5,1.22,640,1400,1230)),(5.6,lift(e6,1.2,520)),(7.4,lift(e7,1.2,520,1450,1330))]
def audio(T,s):
    m=Fx(T); A,Cc,D,E_,F_,G=220,261.6,293.7,329.6,349.2,392
    m.noise(0,s[4]+.2,180,900,.055,.35); m.noise(0,s[4]+.2,900,3200,.018,.6); m.noise(s[4],s[5]-s[4]+.4,150,420,.022,.4); m.noise(s[5]+.3,s[6]-s[5]+1.5,180,1100,.045,.4)
    m.pad(0,s[1]+1,[55,82.4,110],.05); m.pad(s[1],s[3],[110,164.8,220],.035); m.pad(s[3],s[4]+.5,[87.3,130.8,174.6],.04); m.pad(s[4],s[4]+2.4,[130.8,196,261.6],.025); m.pad(s[4]+2.2,s[5]+1,[58.3,87.3,116.5],.05); m.pad(s[5]+.8,s[6]+1,[87.3,130.8,220],.045); m.pad(s[6],T,[130.8,196,329.6],.04)
    for i in range(5): m.heart(.3+i*.9)
    m.rise(2.4,.8,520,260,.08); m.thud(s[1]+.35); m.thud(s[1]+1.0)
    def line(t,q,g,v=.13):
        for i,f in enumerate(q): m.piano(t+i*g,f,v,3)
    line(s[1]+1.2,[A,E_,A*2,G],.8); line(s[2]+.2,[F_,A*2,Cc*2,A*2,G,E_],.82,.12); line(s[3]+.2,[Cc*2,G,E_,G,D,Cc],.8,.11)
    for i in range(12): m.step(s[3]+.1+i*.26)
    m.noise(s[3]+3.95,.18,80,500,.4); m.thud(s[3]+4.05); line(s[4]+.1,[Cc,E_,G,Cc*2],.5,.12); m.laugh(s[4]+.4,5,330,.07); m.thud(s[4]+2.3); [m.heart(s[4]+2.6+i*.75) for i in range(4)]
    m.noise(s[5]+.5,.2,80,600,.3); [m.step(s[5]+.95+i*.17) for i in range(9)]; line(s[5]+2.7,[A,Cc*2,F_*2,E_*2],.72,.15); line(s[6]+.1,[Cc*2,E_*2,G*2,E_*2,F_*2,A*2,G*2,Cc*4],.62,.15)
    for i in range(5): m.pop(s[6]+1.1+i*.3,900+i*170,.07)
    m.chime(s[6]+1.6); m.chime(s[6]+3.1); return m.out()
if __name__=='__main__':
    st=[0]
    for d,_ in SH: st.append(st[-1]+d)
    if sys.argv[1:]==['test']: hd(SH,None,'/tmp/r.png',[1.5,3.2,st[1]+2.6,st[2]+1,st[2]+4.6,st[3]+1.9,st[3]+4.7,st[4]+1,st[4]+4.2,st[5]+2,st[5]+4.6,st[6]+5.6]); print(st[-1])
    else: hd(SH,audio,'cine-front.mp4')
