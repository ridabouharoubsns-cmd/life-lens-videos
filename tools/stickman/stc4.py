from tube import *
Lp=L; Y=1600
def gem(c,x,y,s,col,g=0,rot=0):
    if g: glow(c,x,y-60*s,190*s,col,.5*g)
    for a,h,w in((-.5,80,17),(.45,95,18),(0,130,22)):
        c.save(); c.translate(x,y); c.rotate(rot+a); c.scale(s,s); c.move_to(-w,8); c.line_to(-w,-h*.7); c.line_to(0,-h); c.line_to(w,-h*.7); c.line_to(w,8); c.close_path(); out(c,mix('4A4460',col,.35+.65*g),6); c.move_to(0,-h); c.line_to(0,6); c.set_source_rgba(1,1,1,.35); c.set_line_width(4); c.stroke(); c.restore()
def tunnel(c,t,sx=0,g=0,posts=1):
    p=C.LinearGradient(0,300,0,1500); p.add_color_stop_rgb(0,*hx('33263F')); p.add_color_stop_rgb(1,*hx('6A4E5E')); c.set_source(p); c.paint(); q=random.Random(5)
    for i in range(46):
        x=(q.randint(0,1900)-sx*.5)%1900-350; y=q.randint(520,1470); w,h=q.randint(50,120),q.randint(34,80); rr(c,x,y,w,h,26); fill(c,('7A5C6C','4C3950')[i%2],.35)
    for i in range(6): x=(i*330-sx*.7)%1980-400; gem(c,x,1500-(i*137)%60,.75+.3*(i%3),('5FE0E8','F08AD0','FFD27A')[i%3],g,.0)
    if posts:
        for i in range(5):
            x=(i*430-sx)%2150-480
            for z in(0,): bar(c,x,1530,x,640,46,'8A5A3A'); [(c.move_to(x-8+9*j,700+60*j),c.line_to(x-8+9*j,1380-70*j),c.set_source_rgba(.2,.08,.05,.35),c.set_line_width(5),c.stroke()) for j in(0,1,2)]
            bar(c,x-120,640,x+120,640,50,'9A6642'); bar(c,x+15,800,x+110,660,24,'7A4E30')
    c.move_to(-500,-900); c.line_to(-500,560)
    for i in range(34): x=-500+i*66; j=int((x+sx)//66); c.line_to(x-(sx%66),500+46*((j*7)%5)/2+40*(j%2))
    c.line_to(1800,-900); c.close_path(); out(c,'2A2036',9)
    p=C.LinearGradient(0,1480,0,1950); p.add_color_stop_rgb(0,*hx('8A6A70')); p.add_color_stop_rgb(1,*hx('3E2E40')); c.move_to(-500,1515); [c.line_to(x,1508+9*math.sin((x+sx)*.013)) for x in range(-500,1700,25)]; c.line_to(1700,2900); c.line_to(-500,2900); c.close_path(); c.set_source(p); c.fill()
    for i in range(20): x=(i*110-sx)%2200-500; c.move_to(x,1650); c.line_to(x-34,1740); stroke(c,INK,30); c.move_to(x,1650); c.line_to(x-34,1740); stroke(c,'6E4A34',20)
    bar(c,-500,1662,1700,1662,9,'B8BCCB'); bar(c,-500,1724,1700,1724,12,'B8BCCB')
    for i in range(16): x=(q.randint(0,2100)-sx)%2100-450; ell(c,x,q.randint(1780,2100),q.randint(12,30),10); fill(c,'2C2032',.55)
def fly(c,x,y,t,s=1,a=1): glow(c,x,y,64*s,'FFE66B',.75*a*(.75+.25*math.sin(t*6+x))); ell(c,x,y,8*s,7*s); fill(c,'FFFBD0',a); f=abs(math.sin(t*30)); ell(c,x-6*s,y-9*s,9*s*f+2,5*s); fill(c,'FFFFFF',.7*a)
def flies(c,t,n,x0=0,x1=1080,y0=500,y1=1550,seed=2,s=1):
    q=random.Random(seed); o=[]
    for i in range(n): x=q.uniform(x0,x1)+50*math.sin(t*(.5+q.random())+i); y=q.uniform(y0,y1)+44*math.sin(t*(.6+q.random())+i*2); o.append((x,y)); fly(c,x,y,t+i,s*(.6+.7*q.random()))
    return o
def eyes2(c,x,y,t,s=1,l=0):
    if t!=1 and (t*.4+x*.01)%1>.93: return
    for q in(-1,1): ell(c,x+q*22*s,y,14*s,17*s); fill(c,'FFFFFF'); ell(c,x+q*22*s+4*l,y+1,6*s,7*s); fill(c,'0A0A18')
def hdp(who,x,y,s,lean=0,hip=150,f=1): k=s*CAST[who].get('size',1); return x+f*k*(168*math.sin(lean)),y-k*(hip+150*math.cos(lean)+52)
def lmp(c,who,x,y,s,lean,a=.5): hxx,hy=hdp(who,x,y,s,lean); k=s*CAST[who].get('size',1); beam(c,hxx+44*k,hy-50*k,.10,900,.2,a,'FFF0B8')
def lan(on=1,t=0): return lambda c:(c.translate(0,14),lantern(c,t,1.15,on))
S1=1.28
def e1(c,u,d):
    q=u-2.5; sh=q>0; cam(c,u,d,1.0,1.1,470,1440); sh and q<1.5 and c.translate(9*math.sin(u*61)*(1-q/1.6),8*math.sin(u*53)*(1-q/1.6)); w=min(u,2.5)+.25*(1-math.exp(-4*max(0,q))); sx=w*150; tunnel(c,u,sx)
    kw=lambda i:stride(w+i*.4,4.4,40*(1 if q<.2 else .3)); L_=[]
    for i,(who,x) in enumerate((('fay',455),('bram',690),('odo',930))):
        CAST[who]['lit']=1; lk=.10 if q<0 else -.02; man(c,who,x,Y+(i%2)*22,S1,1,146,lk,lh=(-30,104),rh=(34+10*math.sin(w*4+i),100) if q<.15 else (70,-40),mood='smile' if q<.15 else 'shock',look=(0,0) if q<.15 else (0,-1),t=u+i,rim='FFD98F',**kw(i)); lmp(c,who,x,Y+(i%2)*22,S1,lk,.34); hh=hdp(who,x,Y,S1,lk); L_+=[(hh[0]+60,hh[1],330)]
    man(c,'tika',205,Y+34,S1,1,140,.05,lh=(22,60),rh=(72,14+3*math.sin(u*22)),mood='worry' if q<.1 else 'shock',look=(math.sin(u*2.4),-.2) if q<0 else (0,-1),t=u,rim='FFD98F',hold=lan(1,u),**kw(5)); h=reach('tika',205,Y+34,S1,1,(72,14),140,.05); L_+=[(h[0],h[1]+40,470)]
    if sh:
        z=random.Random(3)
        for i in range(46): x0=z.randint(-60,1140); dl=z.random()*1.2; v=(q-dl); v>0 and (ell(c,x0,560+900*v*v+60*v,z.randint(5,15),z.randint(5,14)),fill(c,'9A7C7C'))
    lights(c,L_+[(900,1300,560)],.66); c.identity_matrix(); pill(c,'She was afraid of the dark.',ez((u-.2)*4)*(1-ez((u-2.5)*5)),210,72)
def e2(c,u,d):
    cam(c,u,d,1.12,1.0,600,1450); c.translate(13*math.sin(u*57),12*math.sin(u*49)); sx=400+u*560; tunnel(c,u,sx); z=random.Random(7); L_=[]
    for i in range(15):
        t0=.05+i*.22; v=u-t0; x=z.randint(-120,330)+260*(i%3==0)-560*max(0,v-.45)*.5; s=.8+.8*z.random()
        if v>0: yy=min(1600+z.randint(-10,90),380+2600*v*v); rock(c,x,yy,s,i+min(v,.6)*4); yy>=1590 and puff(c,x,1600,v-.68,7,'B79A92')
    for i,(who,x) in enumerate((('tika',400),('fay',560),('bram',745),('odo',960))):
        man(c,who,x,Y+(i%2)*26,S1,1,136,.34,lh=(-70,50+34*math.sin(u*11+i)),rh=(86,20-34*math.sin(u*11+i)),mood='shock' if who!='bram' else 'strain',t=u+i,rim='FFD98F',wind=.6,**stride(u+i*.3,11.5,54)); hh=hdp(who,x,Y,S1,.34,136); L_+=[(hh[0]+40,hh[1]+60,330)]; who!='tika' and lmp(c,who,x,Y,S1,.34,.3)
    for i in range(9): g=(u*1.1+i/9)%1; ell(c,-150+(i*97)%420+260*g,1560-380*g*((i%3)+1)/3,90+160*g,80+130*g); fill(c,'A78A88',.42*(1-g))
    lights(c,L_+[(200,1300,620)],.5); k=ez((u-d+.75)/.6); tint(c,'8E7476',k)
def pile(c,x=0):
    for i,(a,b,s) in enumerate(((-60,1640,1.9),(150,1660,1.6),(-40,1420,1.9),(110,1470,1.4),(-70,1190,1.8),(40,1260,1.4),(-60,960,1.9),(60,1040,1.3),(-40,760,1.8),(90,840,1.0))): rock(c,a+x,b,s,i*.9)
GX=[0]
PO=(('fay',430),('bram',645),('odo',890))
def group(c,u,m,lit=(0,0,0),rim='5A78C0',look=(0,0),tk=None):
    for i,(who,x) in enumerate(PO): CAST[who]['lit']=lit[i]; man(c,who,x+GX[0],Y+(i%2)*22,S1,1 if i<1 else -1,144,.04,lh=(20,70),rh=(56,40+4*math.sin(u*15+i)),mood=m,t=u+i,rim=rim,look=look)
def e3(c,u,d):
    cam(c,u,d,1.04,1.16,560,1400); tunnel(c,u,1900); off=(.75,1.45,2.1); fl=lambda q,o:1 if q<o-.3 else (1 if math.sin(q*55)>0 else .1) if q<o else 0; lit=[fl(u,o) for o in off]; ln=fl(u,3.05)
    pile(c); group(c,u,'worry' if u<2.2 else 'shock',lit); man(c,'tika',225,Y+44,S1,1,138,.03,lh=(22,60),rh=(74,8+4*math.sin(u*24)),mood='worry' if u<2.7 else 'shock',look=(.4,.8) if u<3 else (0,0),t=u,rim='FFD98F' if ln else '5A78C0',hold=lan(ln,u)); h=reach('tika',225,Y+44,S1,1,(74,8),138,.03)
    lights(c,[(h[0],h[1]+40,420*(.4+.6*ln),ln)]+[(x+20*(1 if i<1 else -1),1130,340,lit[i]) for i,(w,x) in enumerate(PO)],.93 if ln or any(lit) else .975,'04050F')
    if u>3.1:
        for i,(who,x) in enumerate((('tika',225),)+PO): hh=hdp(who,x,Y+(44 if i==0 else ((i-1)%2)*22),S1,.04 if i else .03,144 if i else 138); f=1 if i<2 else -1; eyes2(c,hh[0]+f*18,hh[1]-3,u*0+1,S1*CAST[who].get('size',1),f)
    c.identity_matrix(); pill(c,'Then the last light died.',ez((u-2.9)*4),210,78)
def e4(c,u,d):
    cam(c,u,d,1.45,1.62,380,1440); tunnel(c,u,1900); pile(c,-60); k=eout(u-.9,1.9); X=Lp(1010,470,k)+26*math.sin(u*3)*(1-ez((u-3)/.5)); YY=Lp(900,1330,k)+46*math.sin(u*2.3)*(1-ez((u-3)/.5)); ld=ez((u-3.0)/.5); rs=ez((u-3.9)/.6); hip=Lp(82,146,rs)
    rh=(Lp(46,92,ez((u-2.5)/.5)),Lp(70,-10,ez((u-2.5)/.5))); h=reach('tika',300,Y+40,S1,1,rh,hip,.08*(1-rs)); fx,fy=Lp(X,h[0]+12,ld),Lp(YY,h[1]-40,ld); on=u>.9
    man(c,'tika',300,Y+40,S1,1,hip,.12*(1-rs),lf=(-40,0),rf=(48,0),lh=(20,76) if u<4 else (-26,104),rh=rh,ha=(1.5,-.5),mood='cry' if u<1.9 else 'shock' if u<2.7 else 'smile' if u<4.2 else 'brave',look=(max(-.2,min(1,(fx-300)/260)),max(-1,min(.6,(fy-1230)/200))) if on else (0,1),t=u,rim='FFE08A' if u>1.8 else '5A78C0',tilt=.1*(1-rs)*(u<1.9))
    GX[0]=150; group(c,u,'worry',(0,0,0),'4A62A8'); GX[0]=0; lights(c,[(fx,fy,Lp(300,560,ez((u-1.4)/1.5)),on*ez((u-.9)/.3))],.95,'04050F')
    for i,(who,x) in enumerate(PO): hh=hdp(who,x+150,Y+(i%2)*22,S1,.04,144); f=1 if i<1 else -1; abs(hh[0]-fx)>560 and eyes2(c,hh[0]+f*18,hh[1]-3,u+i*.7,S1*CAST[who].get('size',1),-1)
    on and fly(c,fx,fy,u,1.5,ez((u-.9)/.3)); c.identity_matrix()
def snake(c,u,mood='smile',S=1.2,y=Y,x0=850,v=5.2,rim='FFE08A',gap=0):
    for i,(who,x) in enumerate((('bram',x0-650),('odo',x0-440),('fay',x0-235),('tika',x0))): CAST[who]['lit']=0; m='sing' if who=='tika' else mood; man(c,who,x,y+(i%2)*20,S,1,142,.12,lh=(-94,56) if i else (-30,100),rh=(92,44) if i<3 else (92,-34+10*math.sin(u*3)),ha=(1.5,1.5) if i<3 else (1.5,-.5),mood=m,look=(1,-.2),t=u+i*.3,rim=rim,**stride(u+i*.35,v,40))
def song(c,u,x,y,n=7):
    for i in range(n):
        z=(u*.42+i/n)%1; px=x+430*z-120*z*z; py=y-60*math.sin(z*5+i)-260*z; col=('FFE66B','8FF0E0','F7A8D8')[i%3]; glow(c,px,py,70,col,.4*math.sin(math.pi*z)); note(c,px,py,1.25*(.6+.5*z),col,min(1,4*z,4*(1-z)),i%2)
def e5(c,u,d):
    cam(c,u,d,1.12,1.0,700,1430); g=ez((u-.8)/3.4); sx=2000+u*170; tunnel(c,u,sx,.15+.75*g); n=int(3+26*g); snake(c,u,'worry' if u<1.5 else 'smile'); q=random.Random(2)
    hh=hdp('tika',850,Y,1.2,.12,142); lights(c,[(hh[0]+30,hh[1]+40,Lp(420,900,g)),(500,1300,Lp(260,1000,g),.3+.7*g),(200,1300,Lp(200,700,g),g)],Lp(.93,.38,g),'070818'); flies(c,u,n,60,1060,760,1500); fly(c,hh[0]+150,hh[1]+10+20*math.sin(u*3),u,1.4); song(c,u,hh[0]+60,hh[1]+10); c.identity_matrix(); pill(c,'So she sang.',ez((u-.5)*4)*(1-ez((u-4.6)*4)),210,92)
def e6(c,u,d):
    cam(c,u,d,1.22,1.0,560,1440); p=C.LinearGradient(0,-200,0,1700); p.add_color_stop_rgb(0,*hx('17204A')); p.add_color_stop_rgb(.6,*hx('3E3A78')); p.add_color_stop_rgb(1,*hx('7A5490')); c.set_source(p); c.paint()
    # opening with night sky
    ell(c,800,560,250,210); fill(c,'0D1838'); c.save(); ell(c,800,560,250,210); c.clip(); sky(c,'16306A','6FA8E0'); stars(c,u,90); moon(c,860,500,62); c.restore(); ell(c,800,560,250,210); stroke(c,INK,12); glow(c,800,620,700,'9FD0FF',.4)
    c.move_to(620,640); c.line_to(980,640); c.line_to(900,1750); c.line_to(120,1750); c.close_path(); c.set_source_rgba(.75,.88,1,.13); c.fill()
    for x,s in((-60,1),(110,.7),(1120,1.1),(990,.8)): c.move_to(x-120*s,-400); c.line_to(x-20*s,620*s); c.line_to(x+30*s,560*s); c.line_to(x+130*s,-400); c.close_path(); out(c,'2C2A58',9)
    g=.55+.45*ez(u/2)
    for x,y,s,cc in((60,1500,2.6,'5FE0E8'),(1040,1480,2.4,'F08AD0'),(300,1490,1.5,'FFD27A'),(640,1470,1.2,'8FF0B0'),(860,1500,1.6,'5FE0E8')): gem(c,x,y,s,cc,g)
    p=C.LinearGradient(0,1480,0,1950); p.add_color_stop_rgb(0,*hx('6E5C94')); p.add_color_stop_rgb(1,*hx('2C2448')); c.rectangle(-400,1500,1900,1500); c.set_source(p); c.fill()
    o=flies(c,u,46,-20,1100,420,1500,5); 
    for i in range(26): z=(u*.22+i/26)%1; a=z*9+i*.2; fly(c,Lp(420,800,z)+(230*(1-z)+20)*math.cos(a),Lp(1400,600,z)+40*math.sin(a),u+i,1.1*(1-.5*z),min(1,6*z))
    for i,(who,x) in enumerate((('bram',185),('odo',405),('fay',860),('tika',625))): man(c,who,x,Y+(i%2)*30,1.24,1 if i!=2 else -1,150,-.06,lh=(-112,-74+12*math.sin(u*3+i)) if u>1.2 else (-30,104),rh=(112,-86+12*math.sin(u*3.4+i)) if u>.8 else (40,100),mood='shock' if u<1.1 else 'joy',look=(.4,-1),tilt=-.16,t=u+i,rim='BFE8FF')
    c.identity_matrix(); pill(c,'The dark was full of light.',ez((u-1.3)*4),210,74)
def e7(c,u,d):
    cam(c,u,3,1.16,1.0,540,1450); sky(c,'0E1A4A','4E7FC0'); stars(c,u,80); moon(c,905,760,78)
    c.move_to(-100,1500); c.curve_to(200,1080,560,1010,1200,1330); c.line_to(1200,1600); c.line_to(-100,1600); c.close_path(); fill(c,'26406E')
    c.move_to(-200,1540); c.line_to(-200,820); c.curve_to(20,780,250,900,420,1540); c.close_path(); out(c,'39486E',9); c.move_to(20,1540); c.line_to(20,1270); c.curve_to(30,1130,230,1130,250,1270); c.line_to(262,1540); c.close_path(); out(c,'1A1428',9); glow(c,140,1400,260,'FFE066',.55); bar(c,14,1540,14,1230,26,'9A6642'); bar(c,262,1540,262,1230,26,'9A6642'); bar(c,-14,1226,290,1226,32,'9A6642')
    p=C.LinearGradient(0,1480,0,1950); p.add_color_stop_rgb(0,*hx('5C9A78')); p.add_color_stop_rgb(1,*hx('1E4454')); c.move_to(-300,1520); [c.line_to(x,1500+12*math.sin(x*.01)) for x in range(-300,1500,30)]; c.line_to(1500,2600); c.line_to(-300,2600); c.close_path(); c.set_source(p); c.fill(); grass(c,'3F8A6A',u,1)
    flies(c,u,34,-20,1100,900,1700,9,1.1); up=ez((u-.2)/.8); h=26*abs(math.sin(u*4.2))
    yt=Y+30-S1*1.12*(300+4)+S1*.8*70-h*.6-62; man(c,'tika',585,Lp(Y+40,yt,up),S1,1,Lp(146,78,up),0,lf=(-30,0),rf=(34,0),lh=(-92,-78+14*math.sin(u*8)),rh=(92,-84-14*math.sin(u*8)),mood='joy',t=u,rim='FFE9A8',shadow=up<.1,tilt=.06*math.sin(u*4))
    man(c,'bram',570,Y+30-h*.6,S1,1,146,0,lh=(-100,-50) if up>.5 else (-40,100),rh=(100,-54) if up>.5 else (50,100),mood='joy',t=u,rim='BFD8FF'); man(c,'fay',265,Y+60,S1,1,150,.05,lh=(-112,-70+20*math.sin(u*8)),rh=(112,-84),mood='joy',t=u+1,rim='BFD8FF'); man(c,'odo',880,Y+56,S1,-1,150,.05,lh=(-112,-76),rh=(112,-80+20*math.sin(u*8+1)),mood='joy',t=u+2,rim='BFD8FF'); flies(c,u+4,9,60,1020,1100,1800,3,1.4)
    c.identity_matrix(); u>2.2 and moral(c,u-2.2,'Brave means scared,','and still going')
SH=[(4.5,e1),(4.3,e2),(4.7,e3),(5.4,e4),(5.6,e5),(5.0,e6),(7.0,e7)]
def audio(T,s):
    m=Fx(T); m.noise(0,s[5],60,260,.05,.3); dr=lambda t:(m.pop(t,1500,.05),m.pop(t+.16,1500,.02)); [dr(q) for q in(.6,1.7,s[2]+1.2,s[2]+3.9,s[3]+.5,s[3]+1.6)]
    m.pad(0,s[1]+.5,[73.4,110,146.8],.035); [m.step(.2+i*.36) for i in range(7)]; play(m,keys,.3,2.4,[CH_('D3 F3 A3')],.36,(0,1,2,1),.07)
    m.thud(2.5); m.noise(2.5,2.6,40,240,.22,9); m.noise(s[1],4.4,40,420,.34,7); [(m.thud(s[1]+.65+i*.42),m.noise(s[1]+.65+i*.42,.3,100,1600,.14)) for i in range(9)]; [strings(m,s[1]+i*.36,f,.34,.07) for i,f in enumerate(CH_('D3 D3 F3 D3 G#3 D3 A3 G#3 F3 D3 D3 C#3'))]; [m.step(s[1]+.1+i*.13) for i in range(26)]
    for q in(.75,1.45,2.1): m.pop(s[2]+q,900,.18); m.rise(s[2]+q,.3,500,120,.09)
    m.rise(s[2]+3.0,1.0,420,70,.16); m.pad(s[2]+.4,s[3]+2.4,[55,58.3,82.4],.04); [m.heart(s[2]+3.4+i*.85) for i in range(3)]
    [bell(m,s[3]+.95+i*.36,f,.06) for i,f in enumerate(CH_('A5 D6 F#6 E6 D6 A5'))]; m.chime(s[3]+3.2); m.pad(s[3]+2.2,s[4]+1,[73.4,110,185],.03)
    H=[('D4',1),('F#4',1),('A4',2),('B4',1),('A4',1),('F#4',2),('G4',1),('A4',1),('D5',2),('C#5',1),('B4',1),('A4',3)]; t=s[3]+4.3
    while t<T-2:
        for n,l in H:
            if t<T-1.6: voice(m,t,N_(n),l*.42+.05,.075); t>s[5]-.5 and voice(m,t,N_(n)/2,l*.42+.05,.05,1); t>s[5]-.5 and strings(m,t,N_(n)*1.0,l*.42+.1,.022)
            t+=l*.42
    play(m,keys,s[4],T-1.2,[CH_('D3 A3 D4 F#4'),CH_('G2 D3 B3 D4'),CH_('A2 E3 C#4 E4'),CH_('D3 A3 D4 F#4')],.21,(0,1,2,3,2,1,2,1),.075,16); play(m,bell,s[5],T-1.5,[CH_('D6 A5 F#5'),CH_('B5 G5 D5'),CH_('E6 C#6 A5')],.42,(0,1,2),.035,8)
    m.pad(s[4]+1,T,[146.8,220,293.7],.028); m.chime(s[5]+.9); crickets(m,s[6],T,.008); m.laugh(s[6]+.4,6,330,.09); m.laugh(s[6]+1.1,6,230,.08); [m.step(s[4]+.2+i*.3) for i in range(17)]; m.chime(s[6]+2.6); return m.out()
if __name__=='__main__': main(SH,audio,'cine-fireflies.mp4')
