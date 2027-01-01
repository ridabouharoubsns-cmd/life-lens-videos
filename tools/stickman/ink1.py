from ink import *; from clean import Song
Lp=L; GR='8FA3A0'
EDGE=430; TOP=lambda x:1490-.035*(x+200)+7*math.sin(x*.013)
def cliff(c,t,key,m='day',edge=EDGE,top=TOP,side=1,tuf=1):
    """near cliff on the left; everything beyond the edge is mist"""
    col=dict(day='8FA39C',autumn='A89A78',snow='C9D4DA',night='4C5E74',gold='A6AE84')[m]; wall=dict(day='6E7C82',autumn='7A7470',snow='7E8C98',night='2E3A50',gold='8A867C')[m]; c.save()
    if side<0: c.translate(1080,0); c.scale(-1,1)
    e=top(edge); rockface(c,(key,m),[(-400,e+20),(edge-6,e+6),(edge+14,e+60),(edge-24,e+150),(edge+8,e+250),(edge-46,e+380),(edge-20,e+520),(edge-70,2300),(-400,2300)],wall)
    c.save(); c.move_to(-500,-900); c.line_to(edge-2,-900); c.line_to(edge+4,e+14); c.curve_to(edge-40,e+46,edge-100,e+34,edge-150,e+66); c.curve_to(edge-260,e+50,edge-380,e+96,-500,e+84); c.close_path(); c.clip(); meadow(c,(key,m),top,col,depth=150,n=2400,hgt=26,snow_=1 if m=='snow' else 0); c.restore(); tuf and tufts(c,t,top,mix(col,'FFFFFF',.1),46,5,-150,edge-16); c.restore()
SK=dict(day=('7E939C','E3EAE9'),autumn=('8C8C88','EBE2D0'),snow=('8796A6','EEF2F5'),night=('101A30','44597C'),gold=('8FA6B4','FBE6BE'))
def air(c,t,m='day',sp=8): psky(c,t,*SK[m],seed=dict(day=1,autumn=4,snow=6,night=2,gold=8)[m],sp=sp,contrast=1.3); [(c.move_to(x+q*16,y),c.curve_to(x+q*8,y-9+6*math.sin(t*7+i),x+q*3,y-4,x,y),stroke(c,'2A3440',3)) for i,(x,y) in enumerate((((t*26+i*57)%1300-100,620+46*math.sin(i*2)+i*11) for i in range(5))) for q in(-1,1) if m!='snow' and m!='night']
def ridges(c,t,m,a=.5):
    col=SK[m][0]
    for i,(y,am) in enumerate(((1180,120),(1300,90))): c.move_to(-300,1900); [c.line_to(x,y-am*abs(math.sin(x*.0036+i*1.7))-.25*am*math.sin(x*.017+i)) for x in range(-300,1500,16)]; c.line_to(1500,1900); c.close_path(); fill(c,mix(col,SK[m][1],.55-.25*i),a)
def deep(c,t,m,a=1): mist(c,t,1120,760,SK[m][1],.95*a,3,24); mist(c,t+20,1380,760,SK[m][1],1.0*a,7,-18)
def throwpose(v):
    """arm swing for a throw; v seconds, release at .55"""
    a=ez(v/.38); b=eout(v-.42,.22); r=ez((v-1.1)/.6); X=Lp(Lp(30,-74,a),104,b); YY=Lp(Lp(96,-34,a),-44,b); return dict(rh=(Lp(X,24,r),Lp(YY,112,r)),lean=Lp(Lp(0,-.10,a),.14,b)*(1-r)+.02*r,rf=(Lp(16,34,b)*(1-r)+14*r,0))
def hook(c,u,a,b,end):
    k=ez((u-.1)/.4)*(1-ez((u-end+.4)/.4))
    for q,y in((a,230),(b,340)): text(c,q,80,543,y+4,'0C1018',.5*k,800,ltr=True); text(c,q,80,540,y,'F7F5EC',k,800,ltr=True)
def e1(c,u,d):
    c.save(); k=ez(u/d); c.translate(540,1400); z=Lp(1.5,1.16,k); c.scale(z,z); c.translate(-Lp(440,500,k),-1400); air(c,u); ridges(c,u,'day'); deep(c,u,'day'); v=u-1.0; kw=throwpose(max(0,v)); fl=v-.55
    cliff(c,u,'a'); human(c,'aya',360,TOP(360)+8,.62,on12(u),bag=1,hold=(lambda c:plane(c,20,-10,.5,-.15)) if fl<0 else None,eye=1,look=(.5,-.2),brow=.2,**kw)
    if fl>0: q=fl; x=430+150*q-4*q*q; y=1262-46*math.sin(q*1.25)+12*q*q; plane(c,x,y,Lp(.36,.22,cl(q/3)),-.10+.16*math.sin(q*1.3),roll=.5*math.sin(q*2),lw=1.7)
    mist(c,u+8,1240,560,SK['day'][1],.55*cl(u/3),11,44); fall(c,u*1.4,('6E7C78','A8B4B0'),9,120,7); c.restore(); grade(c,'5C7686',.10); grain(c,u); hook(c,u,'Every day, she sent','one paper plane.',4.3)
def bust(c,by):
    k=WHO['aya']; co=k['coat']
    shape(c,lambda c:(c.move_to(120,1500+by),c.curve_to(200,1400+by,320,1390+by,430,1410+by),c.curve_to(600,1440+by,770,1530+by,830,1740+by),c.line_to(880,2200),c.line_to(-160,2200),c.curve_to(-140,1800,0,1570,120,1500+by),c.close_path()),co,6,lambda c:(c.move_to(-180,1480),c.curve_to(240,1560,300,1800,300,2250),c.line_to(-200,2250),c.close_path()))
    for p in(((330,1520),(380,1660),(390,1800),(360,2000)),((520,1560),(560,1680),(560,1800),(600,2000)),((650,1600),(700,1700),(716,1820),(720,2000)),((120,1560),(90,1700),(60,1800),(70,2000))): line(c,[(x,y+by) for x,y in p],3.4,LN,.45)
    [(ell(c,600+14*i,1640+130*i+by,15,15),c.set_source_rgb(*hx('3A2A26')),c.fill()) for i in range(3)]
def collar(c,by):
    co=mix(WHO['aya']['coat'],'FFFFFF',.07); shape(c,lambda c:(c.move_to(196,1470+by),c.curve_to(210,1392+by,250,1360+by,300,1376+by),c.curve_to(400,1430+by,520,1420+by,590,1400+by),c.curve_to(640,1440+by,640,1520+by,600,1570+by),c.curve_to(460,1590+by,290,1560+by,196,1470+by),c.close_path()),co,6,lambda c:(c.move_to(150,1440+by),c.curve_to(330,1530+by,480,1550+by,640,1530+by),c.line_to(600,1640+by),c.line_to(150,1600+by),c.close_path())); line(c,[(300,1380+by),(360,1450+by),(470,1480+by),(588,1470+by)],3,LN,.5)
def e2(c,u,d):
    c.save(); air(c,u+9,'day',14); mist(c,u,900,700,'F2F5F4',.8,5,40); t=on12(u); q=u/d; z=1+.06*q; c.translate(540,1000); c.scale(z,z); c.translate(-540,-1000); by=6*math.sin(u*1.6)
    bust(c,by)
    lk=min(1,.2+.6*ez((u-.6)/2)); head(c,'aya',440,1010+by,2.95,t,eye=1.0,look=(lk,-.5*math.sin(min(1,u/2.5)*3)),brow=.45,mouth=.25*ez((u-.5)/.5),smile=.7*ez((u-1.0)/.8),tilt=-.05*ez(u/2),cheek=.5)
    collar(c,by)
    fl=ez(u/3.4); plane(c,Lp(780,1010,fl),Lp(960,640,fl)+16*math.sin(u*3),Lp(1.5,.35,fl),-.34+.1*math.sin(u*2),roll=.4*math.sin(u*2.2),lw=3); mist(c,u+5,620,620,'FFFFFF',.35,13,70); c.restore(); grade(c,'5C7686',.08); grain(c,u)
def sheet(c,P,col,lw=4): shape(c,lambda c:(c.move_to(*P[0]),[c.line_to(*q) for q in P[1:]],c.close_path()),col,lw)
def e3(c,u,d):
    # hands fold the next one on her knees
    c.save(); z=1.02+.05*u/d; c.translate(540,1050); c.scale(z,z); c.translate(-540,-1050); meadow(c,'close',lambda x:-60,'86988F',depth=2200,n=3000,hgt=170); c.set_source_rgba(.05,.08,.12,.25); c.paint(); t=on12(u); k=WHO['aya']
    shape(c,lambda c:(c.move_to(-60,1500),c.curve_to(200,1330,420,1330,540,1400),c.curve_to(680,1330,900,1330,1140,1500),c.line_to(1140,2200),c.line_to(-60,2200),c.close_path()),k['coat'],6,lambda c:(c.move_to(480,1400),c.curve_to(560,1600,540,1900,600,2200),c.line_to(300,2200),c.close_path()))
    a,b,e_=ez((t-.5)/.5),ez((t-1.6)/.5),ez((t-2.7)/.5); W_,cx,cy='F4F4EE',540,1060; sh='C9D0D2'
    L0=(Lp(300,540,a*.0),0); lx=Lp(290,290,a); ty=780; by=1330
    if e_<.02:
        # sheet, two corners fold to the middle, then the long fold
        w=250*(1-.5*b); tl=(Lp(cx-250,cx-6,a),Lp(ty,ty+130,a)); tr=(Lp(cx+250,cx+6,a),Lp(ty,ty+130,a))
        sheet(c,[(cx,ty),(cx+w,Lp(ty,ty+230,a)+60*b),(cx+w,by),(cx-w,by),(cx-w,Lp(ty,ty+230,a)+60*b)] if a>.02 else [(cx-250,ty),(cx+250,ty),(cx+250,by),(cx-250,by)],W_,4.5)
        if a>.02: [sheet(c,[(cx,ty),(cx+q*w,Lp(ty,ty+230,a)+60*b),(cx+q*Lp(250,8,a)*(1-.4*b),Lp(ty,ty+230,a)+60*b)],sh,3.5) for q in(-1,1)]
        line(c,[(cx,ty+6),(cx,by-6)],2,LN,.5)
    else: plane(c,Lp(560,600,e_),Lp(1060,960,e_),Lp(3.0,4.2,e_),Lp(-1.3,-.28,e_),lw=4.5)
    hx0=Lp(250,330,a)-20*b+30*e_; hy=Lp(960,1090,a)+60*b+60*e_; bighand(c,hx0-60,hy+120,-.42+.1*math.sin(t*3)*.3,k['skin'],k['coat'],1.02,1,.28+.2*e_,.6); hx1=Lp(840,760,a)+20*b-10*e_; c.save(); c.translate(hx1+70,hy+150); c.scale(-1,1); bighand(c,0,0,-.42-.1*math.sin(t*3)*.3,k['skin'],k['coat'],1.02,1,.28+.2*e_,.6); c.restore()
    c.restore(); grade(c,'5C7686',.12); grain(c,u)
MON=(('autumn',.64),('snow',.70),('night',.78))
def e4(c,u,d):
    i=min(2,int(u/1.9)); v=u-1.9*i; m,s=MON[i]; c.save(); z=1.5+.05*v; c.translate(540,1340); c.scale(z,z); c.translate(-500,-1380); air(c,u+20,m); ridges(c,u,m); m=='night' and stars(c,u,26); deep(c,u+10*i,m); cliff(c,u,'m'+str(i),m); kw=throwpose(v+.12); fl=v+.12-.55
    x0=350; human(c,'aya',x0,TOP(x0)+8,s,on12(u),bag=1,wind=1+.25*i,hold=(lambda c:plane(c,20,-10,.5,-.15)) if fl<0 else None,brow=.25+.25*i,look=(.5,-.1),**kw)
    if fl>0: plane(c,x0+70+330*fl,TOP(x0)-s*330+20*math.sin(fl*4)-20*fl,.36-.05*fl,-.06,roll=.5,lw=1.8)
    if m=='autumn': fall(c,u*2,('9A5A34','B98A4A','6E4A34'),30,230,11)
    if m=='snow': fall(c,u*1.6,('FFFFFF',),80,220,8)
    if m=='night': rain(c,u,120)
    mist(c,u+3*i,1250,540,SK[m][1],.5,11,60); c.restore(); grade(c,'2A3A58',.10 if m!='night' else .22); grain(c,u)
def e5(c,u,d):
    c.save(); w=u>2.6
    if not w:
        air(c,u+40,'day',10); mist(c,u,900,760,'DDE5E6',.9,5,26); t=on12(u); z=1+.04*u; c.translate(540,1000); c.scale(z,z); c.translate(-540,-1000); dn=ez((u-.5)/1.0); k=WHO['aya']
        bust(c,0)
        head(c,'aya',440,1010+26*dn,2.95,t,eye=Lp(.95,.42,dn),look=(Lp(.6,.1,dn),Lp(-.1,1.2,dn)),brow=Lp(.5,1.0,dn),mouth=0,smile=-.5*dn,tilt=.16*dn,wind=.7,tear=(u-1.2)/1.2,cheek=.3); c.save(); c.translate(-40*dn,4); collar(c,0); c.restore()
    else:
        v=u-2.6; air(c,u+40,'day'); ridges(c,u,'day'); deep(c,u,'day'); c.translate(540,1400); c.scale(1.14,1.14); c.translate(-500,-1400); cliff(c,u,'a'); x=330-70*v; t=on12(u); a=34*math.sin(t*5); human(c,'aya',x,TOP(x)+8,.84,t,f=-1,lean=.10,hunch=10,tilt=.22,brow=.9,eye=.45,bag=1,lf=(a,-max(0,16*math.cos(t*5))),rf=(-a,-max(0,-16*math.cos(t*5))),lh=(12,126),rh=(4,128),wind=.5); plane(c,405,TOP(405)+12,.46,.12,lw=2); mist(c,u,1230,560,'E3EAE9',.6,11,40)
    c.restore(); grade(c,'4A6076',.16); grain(c,u); w and hook(c,u-2.6,'Nobody ever','sent one back.',2.4)
def e6(c,u,d):
    # a blue plane, not hers, slides to her boots
    c.save(); z=1+.03*u; c.translate(540,1250); c.scale(z,z); c.translate(-540,-1250); air(c,u+60,'day'); mist(c,u,820,620,'F0F4F3',.9,5,34); G=lambda x:1420+6*math.sin(x*.01); meadow(c,'low',G,GR,depth=560,n=3600,hgt=74); k=WHO['aya']; t=on12(u); tn=ez((u-2.3)/.3)
    for q,x in((0,250),(1,430)): taper(c,[(x+10,380),(x,900),(x-4,1290)],[104,80,66],mix(k['legs'],'0E1220',.3*(1-q)),6); shape(c,lambda c:(c.move_to(x-78,1230),c.line_to(x+70,1230),c.curve_to(x+70,1370,x+130,1400,x+196,1424),c.curve_to(x+226,1444,x+222,1490,x+196,1494),c.line_to(x-86,1494),c.close_path()),k['boot'],6,lambda c:(c.rectangle(x-100,1200,90,320))); line(c,[(x-80,1466),(x+214,1466)],4,LN,.7); [line(c,[(x+14+14*i,1270+44*i),(x+78+16*i,1256+46*i)],5,'C9B79A') for i in range(3)]
    shape(c,lambda c:(c.move_to(40,300),c.line_to(620,300),c.curve_to(640,620,600,760,570+14*math.sin(t*3),850),c.curve_to(400,900,200,890,70-20*math.sin(t*2.6),860),c.close_path()),k['coat'],6,lambda c:(c.move_to(0,200),c.line_to(250,200),c.curve_to(280,500,240,700,260,900),c.line_to(0,900),c.close_path()))
    [line(c,[(x,420),(x+10,560),(x-6,700),(x+8+10*math.sin(t*3+x),850)],3.4,LN,.45) for x in(330,430,520)]
    q=cl((u-.35)/1.35); px=Lp(1250,800,eout(q,1)); py=Lp(820,1478,q**1.5)-70*math.sin(q*math.pi*2)*(1-q); up=ez((u-3.0)/.7)
    r=ez((u-2.3)/.7); px2,py2=px,py-560*up
    plane(c,px2,py2,2.1,Lp(Lp(math.pi+.3,math.pi+.05,q),math.pi-.25,up),'6FA3C4',roll=.5*(1-q),lw=3.6)
    if u>2.2: bighand(c,Lp(640,px2-60,r)-0*up,Lp(300,py2-120,r),Lp(1.2,.95,r),k['skin'],k['coat'],.86,1,.2+.25*up,.5,1)
    tufts(c,u,lambda x:1560,mix(GR,'2A3440',.25),60,9,-60,1140,0,150); c.restore(); grade(c,'5C7686',.10); grain(c,u)
FAR=1080-360
def other(c,u,op,t,bridge=1.0,boy=1,m='gold'):
    """the far side: the same cliff mirrored, covered with all her planes"""
    cliff(c,u,'far',m,edge=300,side=-1); r=random.Random(12)
    for i in range(64): x=790+r.random()*330; row=i%6; y=TOP(1080-x)+6+row*13; plane(c,x,y,.26+.05*row*.3,r.uniform(-.5,.3)+math.pi*(i%2),lw=1.4)
    for j in range(4):
        x0,y0,x1=800+20*j,1000+62*j,1130; line(c,[(x0,y0),(x0+100,y0+40),(x0+200,y0+44),(x1,y0-6)],2,'3A3430'); [plane(c,x0+30+i*52,y0+26+10*math.sin(i*1.2)+4*math.sin(u*3+i+j),.30,.3+.15*math.sin(u*2.4+i*2+j),lw=1.4) for i in range(7)]
    bar(c,792,1500,792,960,9,'6A5240')
def bridge_(c,u,k,x0=EDGE-16,x1=796,y=1478):
    """rope bridge; k = how much of it is built from the right"""
    n=15; sag=lambda q:y+64*4*q*(1-q)*1.0+5*math.sin(u*2+q*6)
    for dy in(-118,0): c.move_to(x1,sag(1)+dy); [c.line_to(Lp(x1,x0,i/30),sag(1-i/30)+dy) for i in range(1,int(30*k)+1)]; stroke(c,LN,9); c.move_to(x1,sag(1)+dy); [c.line_to(Lp(x1,x0,i/30),sag(1-i/30)+dy) for i in range(1,int(30*k)+1)]; stroke(c,'C2A878',4)
    for i in range(int(n*2*k)): q=1-i/(n*2); x=Lp(x0,x1,q); i%4==0 and line(c,[(x,sag(q)-118),(x,sag(q))],2.6,'8A7454'); shape(c,lambda c:rr(c,x-8,sag(q)-4,17,11,3),('9A7A54','86683F')[i%2],1.6)
    return sag
def e7(c,u,d):
    o=ez((u-.5)/2.2); c.save(); z=Lp(1.35,1.0,ez(u/3.2)); c.translate(540,1360); c.scale(z,z); c.translate(-Lp(430,545,ez(u/3.2)),-1360); air(c,u+70,'day'); c.push_group(); air(c,u+70,'gold'); glow(c,760,760,900,'FFE3A0',.55); c.pop_group_to_source(); c.paint_with_alpha(o); ridges(c,u,'gold',.5*o+.2)
    other(c,u,o,on12(u)); k=Lp(.72,.72,o); bridge_(c,u,k); t=on12(u); bx=640; w=math.sin(t*9); human(c,'ilo',bx,1478+52,.66,t,f=-1,lh=(-20,110),rh=(74+10*w,-104),lean=-.02,smile=1,mouth=.6,brow=.1,wind=.8); mist(c,u,900,900,'EEF2F1',1.0*(1-o),3,80); mist(c,u+14,1060,900,'F4F6F4',1.0*(1-o),9,-60); mist(c,u,1540,620,SK['gold'][1],.95,7,20)
    cliff(c,u,'n','gold' if o>.5 else 'day'); x=338; human(c,'aya',x,TOP(x)+8,.78,t,lh=(-18,120),rh=(34,40) if u<2.4 else (34,20),hold=lambda c:plane(c,8,-8,.5,-.3,'6FA3C4'),lean=.04,eye=1.0,brow=.6-.3*o,mouth=.5*o,smile=.9*ez((u-2.2)/.6),bag=1,look=(.6,0)); mist(c,u+30,1300,500,'FFFFFF',.5*(1-o*.7),11,50); c.restore(); grade(c,'FFD9A0',.10*o); grain(c,u)
def e8(c,u,d):
    if u<2.5:
        c.save(); z=1.08+.05*u; c.translate(540,1000); c.scale(z,z); c.translate(-540,-1000); air(c,u+80,'gold',12); glow(c,620,820,800,'FFE3A0',.6); mist(c,u,1180,700,'FFF4DC',.9,5,30); t=on12(u); k=ez(u/1.15); cl_=ez((u-1.05)/.35)
        c.save(); c.translate(Lp(1280,742,k),1010+8*math.sin(t*2)); c.scale(-1,1); bighand(c,0,0,.03,WHO['ilo']['skin'],WHO['ilo']['coat'],1.15,1,.16+.30*cl_,.3); c.restore(); bighand(c,Lp(-220,352,k),1000-8*math.sin(t*2.2),.02,WHO['aya']['skin'],WHO['aya']['coat'],1.1,-1,.10+.34*cl_,.3)
        cl_>.5 and glow(c,545,1000,520,'FFF2C4',.5*cl_); c.restore(); grade(c,'FFD9A0',.10); grain(c,u); return
    v=u-2.5; c.save(); z=Lp(1.28,1.04,ez(v/2.6)); c.translate(540,1380); c.scale(z,z); c.translate(-560,-1380); air(c,u+80,'gold'); glow(c,760,760,1000,'FFE3A0',.6); ridges(c,u,'gold',.7); other(c,u,1,on12(u)); mist(c,u,1540,620,SK['gold'][1],.95,7,20); sag=bridge_(c,u,1); t=on12(u); y=1478+62
    human(c,'aya',566,y,.66,t,lh=(-20,118),rh=(44,70),smile=1,mouth=.3,brow=.1,lean=.02,bag=1,wind=.7); human(c,'ilo',664,y-3,.70,t+1,f=-1,lh=(-18,118),rh=(44,76),smile=1,brow=.1,wind=.7); cliff(c,u,'n','gold')
    for i in range(16): q=(u*.16+i/16)%1; plane(c,-100+1300*q,1180-560*math.sin(q*2.4)*(.5+.5*((i*7)%5)/5)-30*i%90,.34+.16*(i%3),-.35+.7*q+.1*math.sin(u*2+i),('F4F4EE','F4F4EE','6FA3C4')[i%3],roll=.6*math.sin(u*2+i),lw=1.8)
    c.restore(); grade(c,'FFD9A0',.10); p=C.LinearGradient(0,0,0,900); p.add_color_stop_rgba(0,.06,.09,.14,.55*ez((v-1)/1)); p.add_color_stop_rgba(1,.06,.09,.14,0); c.set_source(p); c.paint(); grain(c,u); v>1.2 and endtext(c,v-1.2,'Keep reaching out.','Someone is on the other side.'[:0] or 'Someone is out there.')
SH=[(4.3,e1),(3.0,e2),(3.5,e3),(5.7,e4),(5.0,e5),(3.9,e6),(4.3,e7),(7.8,e8)]
def audio(T,s):
    S=Song(T); pi=S.inst(0,vol=100,pan=60,rev=85); vc=S.inst(42,vol=100,pan=78,rev=80); st=S.inst(49,vol=92,pan=50,rev=90); fl=S.inst(73,vol=80,pan=72,rev=95); hp=S.inst(46,vol=88,pan=84,rev=90); ch=S.inst(52,vol=62,pan=64,rev=100); ob=S.inst(68,vol=80,pan=46,rev=90)
    S.wind(0,s[6]+2,.06,330); b=.42; A=['A2 E3 C4 E4','F2 C3 A3 C4','C3 G3 C4 E4','G2 D3 B3 D4']
    pi.arp(.1,s[3],A,b,(0,1,2,3,2,1),6,54,1.6); fl.seq(.95,'E5:3 D5:1 C5:2 A4:3 -:1 C5:2 D5:2 E5:4 G5:2 E5:4',b,66); vc.seq(s[1],'A3:4 G3:2 E3:4 F3:2 G3:4',b,70); S.whoosh(1.45,.6,.05); hp.seq(s[2]+.5,'E4 A4 C5',.1,56); hp.seq(s[2]+1.6,'F4 A4 D5',.1,56); hp.seq(s[2]+2.7,'G4 B4 E5 G5',.1,62)
    pi.arp(s[3],s[4],['D3 A3 D4 F4','A2 E3 C4 E4','Bb2 F3 D4 F4'],b/2,(0,1,2,3,2,1,2,3,2),9,60,.9); st.pad(s[3],s[4]+.3,['D4 F4 A4','E4 A4 C5','F4 Bb4 D5'],1.9,62); ob.seq(s[3]+.1,'A4:3 D5:3 F5:3 E5:3 C5:3 A4:3 D5:3 Bb4:3 F4:3',.2111,76); [S.whoosh(s[3]+1.9*i+.43,.5,.05) for i in range(3)]; S.thump(s[3]+3.85,.22,60)
    pi.seq(s[4]+.15,'E4:2 D4:2 C4:3 B3:2 A3:6',b,56); vc.seq(s[4]+.15,'A2:4 F2:4 E2:5',b,66); S.steps(s[4]+2.75,s[5]-.1,.62,.08)
    hp.seq(s[5]+.35,'B5 A5 G5 E5 D5 B4 A4 G4',.16,62); pi.n(s[5]+1.72,'E4 B4 E5',2.4,64); pi.n(s[5]+2.9,'G4 D5 G5',2.4,68); st.pad(s[5]+1.7,s[6]+.2,['E4 G4 B4','D4 G4 B4'],1.35,46)
    B=['C3 G3 C4 E4 G4','G2 D3 G3 B3 D4','A2 E3 A3 C4 E4','F2 C3 F3 A3 C4']; g=.36; t0=s[6]+.3; pi.arp(t0,T-2.2,B,g/2,(0,1,2,3,4,3,2,1),8,68,.9); st.pad(t0,T-1.2,['C4 E4 G4 C5','B3 D4 G4 B4','C4 E4 A4 C5','C4 F4 A4 C5'],g*4,74); ch.pad(t0+1.2,T-1,['C4 G4','D4 G4','E4 A4','F4 A4'],g*4,54); vc.seq(t0+g*4,'G3:3 A3:1 C4:4 B3:2 A3:2 F3:4 G3:4 C4:6',g,82); fl.seq(t0,'G5:3 E5:1 D5:2 G5:2 C6:3 B5:1 A5:2 G5:2 E5:3 G5:1 D5:2 G5:2 C6:4 A5:2 G5:6',g,80); S.whoosh(s[6]+.6,2.2,.06); hp.seq(s[7]+1.1,'C4 E4 G4 C5 E5 G5 C6',.07,72); hp.seq(s[7]+3.8,'G4 C5 E5 G5 C6 E6',.12,60); [S.birds(s[6]+q,50) for q in(2.6,6.4)]; pi.n(T-2.2,'C3 G3 E4 C5',2.1,62)
    return S.out()
if __name__=='__main__': main(SH,audio,'ink-planes.mp4')
