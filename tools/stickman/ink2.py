from ink import *; from clean import Song
Lp=L; G=1640; SNOW='C6D2DC'
def cap(c,u,a,b=None,t0=.2,t1=99,y=215):
    k=ez((u-t0)/.4)*(1-ez((u-t1)/.35))
    if k>0 and y>215: pass
    elif k>0: p=C.LinearGradient(0,y-215,0,y+430); p.add_color_stop_rgba(0,.05,.07,.12,.50*k); p.add_color_stop_rgba(.55,.05,.07,.12,.34*k); p.add_color_stop_rgba(1,.05,.07,.12,0); c.set_source(p); c.rectangle(0,y-215,1080,645); c.fill()
    if k>0: [(text(c,q,80 if y==215 else 104,543,y+4+112*i,'0A0E16',.6*k,800,ltr=True),text(c,q,80 if y==215 else 104,540,y+112*i,'F8F5EC',k,800,ltr=True)) for i,q in enumerate((a,b)) if q]
def zoom(c,u,d,z0,z1,x=540,y=1250): z=Lp(z0,z1,ez(u/d)); c.translate(x,y); c.scale(z,z); c.translate(-x,-y)
def box_(c,x,y,s=1,front=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    if front: shape(c,lambda c:(c.move_to(-130,-120),c.line_to(130,-120),c.line_to(118,4),c.line_to(-118,4),c.close_path()),'8A6A4A',4,lambda c:(c.move_to(-130,-120),c.line_to(-40,-120),c.line_to(-60,4),c.line_to(-130,4),c.close_path()),.6); [shape(c,lambda c:(c.move_to(q*130,-120),c.line_to(q*190,-76),c.line_to(q*150,-58),c.line_to(q*122,-100),c.close_path()),'9A7A56',3) for q in(-1,1)]
    else: shape(c,lambda c:(c.move_to(-130,-120),c.line_to(-100,-158),c.line_to(100,-158),c.line_to(130,-120),c.close_path()),'5E4630',4)
    c.restore()
PUP=.82
def w1(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.14,640,1380); town(c,u); strlamp(c,800,1570); t=on12(u); box_(c,780,G,.95,0); dog_(c,772,G-36,.95,-1,'sit',0,t,mood='sad',shadow=0,tone=.25,head=(0,8+3*math.sin(t*14)*.4)); box_(c,780,G,.95); k=cl(u/2.1); x=Lp(-80,330,k); mv=k<1; a=26*math.sin(x/36); human(c,'tom',x,G+6,1.95,t,wind=.5,rh=(56,14),lf=(a,-max(0,12*math.cos(x/36))) if mv else (-12,0),rf=(-a,-max(0,-12*math.cos(x/36))) if mv else (14,0),look=(.4,.5*(1-mv)),brow=.5*(1-mv),tilt=.10*(1-mv),eye=1); parapluie(c,x+112,G-476,1.5,.08); rain(c,u,130); c.restore(); grade(c,'1A2A4A',.10); grain(c,u); cap(c,u,'He thought he was','saving a dog.',.05,3.5)
def w2(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.10,540,1050); psky(c,u,'0E1526','2E3C58',2); glow(c,760,500,900,'FFC66A',.30); sh=4*math.sin(u*30); dogface(c,540+sh,1000,2.35,on12(u),'sad',-.05+.05*math.sin(u),1,look=(0,-.6))
    shape(c,lambda c:(c.move_to(-60,1330),c.line_to(1140,1330),c.line_to(1100,2100),c.line_to(-20,2100),c.close_path()),'8A6A4A',7,lambda c:(c.rectangle(-60,1330,420,800))); line(c,[(-60,1362),(1140,1362)],5,LN,.5); text(c,'FREE',150,560,1470,'3A2A1E',.75,900,ltr=True); rain(c,u,120); c.restore(); grade(c,'1A2A4A',.10); grain(c,u)
def w3(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.08); psky(c,u,'0E1526','2E3C58',2); glow(c,300,500,900,'FFC66A',.34); t=on12(u); k=ez((u-.15)/.8); lk=u>1.7; bx=760-90*ez((u-1.0)/.6); K=DOG
    taper(c,[(1180,1900),(960,1500),(bx+40,1130)],[330,240,150],K['body'],6); shape(c,lambda c:(c.move_to(820,1300),c.line_to(1080,1420),c.line_to(1060,1470),c.line_to(800,1350),c.close_path()),K['collar'],5) if 0 else None; c.save(); c.translate(bx,1060); c.scale(-1,1); dhead(c,0,0,5.2,t,.10-.10*lk,0,'sad' if u<1.7 else 'happy',0,(.5+.5*math.sin(u*16)) if lk else 0); c.restore()
    bighand(c,Lp(-260,210,k),1230-12*math.sin(t*2)-20*lk,-.10,WHO['tom']['skin'],WHO['tom']['coat'],1.05,-1,.10,.4); rain(c,u,60); c.restore(); grade(c,'1A2A4A',.08); grain(c,u)
def w4(c,u,d):
    c.save(); zoom(c,u,d,1.16,1.0,520,1300); town(c,u+5); strlamp(c,140,1570); t=on12(u); x=Lp(250,690,u/d); p=x/34; a=30*math.sin(p); by=4*abs(math.cos(p)); human(c,'tom',x,G+6-by,1.95,t,wind=.9,rh=(70,2),lh=(44,74),lf=(a,-max(0,13*math.cos(p))),rf=(-a,-max(0,-13*math.cos(p))),look=(.3,1),tilt=.12,smile=.9,hunch=4); c.save(); c.translate(x+44,G-545-by); dhead(c,0,0,1.15,t,-.12,0,'happy',0,0,{k:mix(v,'1A2440',.12) for k,v in DOG.items()}); c.restore(); shape(c,lambda c:(c.move_to(x+4,G-526-by),c.curve_to(x+26,G-510-by,x+60,G-512-by,x+84,G-522-by),c.line_to(x+70,G-440-by),c.line_to(x+10,G-440-by),c.close_path()),WHO['tom']['coat'],3); parapluie(c,x+138,G-505-by,1.42,.30); rain(c,u,140); c.restore(); grade(c,'1A2A4A',.10); grain(c,u)
def roomy(c,t,night=1,win='rain'):
    wash(c,('wall',night),-300,-200,1700,1750,'3A3236' if night else '8A7E6E','7A5E4A' if night else 'D8C8A8',6); wash(c,('floor',night),-300,1500,1700,700,'2E2220' if night else '6A5240','6A4A36' if night else 'A88A68',9); [line(c,[(-300,1540+i*62),(1400,1540+i*62)],2.4,LN,.35) for i in range(9)]; line(c,[(-300,1500),(1400,1500)],9,'2A201C')
    c.save(); c.rectangle(600,700,360,460); c.clip(); psky(c,t,*(('0E1526','3A4A6A') if night else ('9ABACC','F4EEDC')),seed=2 if night else 8); (rain(c,t,70) if win=='rain' else fall(c,t,('FFFFFF',),40,120,8) if win=='snow' else None); c.restore(); c.rectangle(600,700,360,460); c.set_source_rgb(*hx('4A3628')); c.set_line_width(22); c.stroke(); line(c,[(780,700),(780,1160)],10,'4A3628'); line(c,[(600,930),(960,930)],10,'4A3628')
    if night: glow(c,150,1040,700,'FFB85A',.50); shape(c,lambda c:(c.move_to(90,1000),c.line_to(210,1000),c.line_to(250,1110),c.line_to(50,1110),c.close_path()),'E8BE74',3); bar(c,150,1110,150,1500,9,'3A2A22')
def slipper(c,x,y,a=0,bad=0): c.save(); c.translate(x,y); c.rotate(a); shape(c,lambda c:(c.move_to(-60,0),c.curve_to(-64,-26,-30,-22,-6,-34),c.curve_to(30,-46,66,-26,64,0),c.close_path()),'A8483C',3.4); line(c,[(-52,-14),(-10,-28)],6,'3A2A22'); bad and [line(c,[(30+10*i,-36),(34+12*i,-20),(28+12*i,-10)],3,'F0E0C8') for i in range(3)]; c.restore()
def w5(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.10,560,1450); roomy(c,u,1); t=on12(u); q=u<1.7; ex=ez((u-1.5)/.3); so=ez((u-3.1)/.5)
    human(c,'tom',300,G+20,1.9,t,wind=.08,bag=0,lh=(Lp(-14,-50,ex),Lp(128,40,ex)),rh=(Lp(18,64,ex)*(1-so)+20*so,Lp(128,-4,ex)*(1-so)+124*so),brow=(-.9*ex)*(1-so)+.3*so,mouth=.9*ex*(1-so)*abs(math.sin(u*9)),smile=so,look=(.6,1.0),tilt=.10,coatlen=60)
    if q: px=Lp(1180,720,ez(u/1.5)); dog_(c,px,G+60,1.25,-1,'walk',px/16,t,mood='happy',head=(0,-4)); slipper(c,px-118,G-84,.3+.3*math.sin(u*18),1)
    else: dog_(c,740,G+60,1.25,-1,'sit',0,t,mood='sad' if u<3.3 else 'happy',ha=.30*(1-so),head=(0,14*(1-so)),wag=.2+so); slipper(c,560,G+70,.05,1); slipper(c,920,G+110,-.2,1)
    c.restore(); grade(c,'FFC88A',.06); grain(c,u); cap(c,u,'He ate three pairs','of shoes that month.',.3,4.6)
def w6(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.06); sx=u*210; psky(c,u,'8C8C88','F0E2C4',4,12); pines_(c,1480,'B8A07A',9,520,5,sx*.25,.55); pines_(c,1520,'8A7452',8,620,7,sx*.5,.85); gy=lambda x:1560+10*math.sin((x+sx)*.006); c.save(); c.translate(-(sx%1),0); meadow(c,'park',lambda x:1560,'B09A62',depth=600,n=4200,hgt=40); c.restore(); t=on12(u); p=sx/36; a=32*math.sin(p); by=4*abs(math.cos(p))
    human(c,'tom',330,G-by,1.9,t,wind=.7,lf=(a,-max(0,13*math.cos(p))),rf=(-a,-max(0,-13*math.cos(p))),lh=(-20-16*math.sin(p),120),rh=(24+16*math.sin(p),118),smile=1,look=(.5,.8)); dx=Lp(660,840,.5+.5*math.sin(u*1.1)); dog_(c,dx,G+44,1.75,1,'run' if u>2.3 else 'walk',u*(10 if u>2.3 else 8.5),t,mood='happy',mouth=.6,ear=.6*(u>2.3)); fall(c,u*2,('B4622E','D99A3C','8A4A2A'),30,220,12); c.restore(); grade(c,'FFD08A',.06); grain(c,u); cap(c,u,'But he never had to','walk alone again.',.4,4.2)
def chair2(c,x,y): shape(c,lambda c:(c.move_to(x-150,y),c.line_to(x-170,y-520),c.curve_to(x-170,y-600,x-50,y-600,x-50,y-520),c.line_to(x-40,y-210),c.line_to(x+130,y-210),c.line_to(x+130,y),c.close_path()),'5A3A3A',5,lambda c:(c.rectangle(x-180,y-620,70,620)))
def w7(c,u,d):
    c.save(); zoom(c,u,d,1.08,1.26,520,1380); roomy(c,u+9,1); t=on12(u); chair2(c,330,G+30); k=ez((u-.5)/1.3); on=ez((u-2.3)/.5); dx=Lp(1010,640,k); bow=.16-.05*on
    human(c,'tom',340,G+26,1.9,t,wind=.05,hip=112,lf=(78,0),rf=(96,0),lean=.10,hunch=8,tilt=.30-.10*on,brow=1.0,eye=.35+.3*on,lh=(50,92),rh=(Lp(70,88,on),Lp(96,84,on)+5*math.sin(u*4)*on),coatlen=34,smile=-.3+.8*ez((u-3.2)/.6),tear=(u-.8)/1.6,shadow=0)
    dog_(c,dx,G+40,1.9,-1,'walk' if k<.97 else 'sit',dx/24,t,mood='sad' if u<3.3 else 'calm',head=(20*on,6-4*on) if k>=.97 else (0,0),ha=-.10*on,wag=.5); c.restore(); grade(c,'1A2238',.10); grain(c,u); cap(c,u,'On the bad days,','he just stayed.',.9,4.9)
def storm2(c,t,a=1,n=90,sp=1):
    q=random.Random(7); c.set_line_cap(1)
    for i in range(int(n)): z=.4+q.random(); y=(q.random()*2000+t*240*z)%2000-40; x=1250-((q.random()*1500+t*1250*sp*z)%1500); l=(18+46*q.random())*z; c.move_to(x,y); c.line_to(x+l,y-l*.3); c.set_source_rgba(.95,.97,1,.6*z*a); c.set_line_width(3+4*z); c.stroke()
def slope(x): return 1420+.34*(x-250)
def w8(c,u,d):
    fl=ein(u-2.0,1.5); c.save(); zoom(c,u,d,1.05,1.0); psky(c,u,'5E6C82','B8C4CE',6,20); pines_(c,1400,'8496A4',10,380,4,u*20,.6); c.save(); meadow(c,'slope',slope,SNOW,depth=800,n=2600,hgt=26,snow_=1); c.restore(); pines_(c,1560,'3E4E5E',5,620,11,-120,.9) if 0 else None; t=on12(u); w=min(u,1.95); x=Lp(150,400,w/1.95); p=x/30; a=24*math.sin(p)
    if u<2.0: human(c,'tom',x,slope(x)+8,1.55,t,wind=1.3,lean=.16,lf=(a-10,slope(x+a)-slope(x)-8),rf=(-a+14,slope(x-a)-slope(x)),rh=(60,70),brow=.3,eye=.6,lh=(20,110)); line(c,[(x+118,slope(x)-380),(x+150,slope(x+150)+10)],9,'6A4E38')
    else: X=x+760*fl; c.save(); c.translate(X,slope(X)-90-60*math.sin(math.pi*min(1,(u-2)/.5))*(u<2.5)); c.rotate(.35+1.25*ez((u-2)/.4)+.5*fl); human(c,'tom',0,190,1.55,t,wind=1,lf=(-60,-20),rf=(70,-40),lh=(-90,-60),rh=(96,-70),mouth=.9,brow=1,shadow=0); c.restore(); [ell(c,X-80-60*i,slope(X-60*i)-20-30*(i%3),34-4*i,26-3*i) or fill(c,'FFFFFF',.7) for i in range(5) if fl>.02]
    dx=x-210 if u<2 else 190+150*ez((u-2.5)/.5); c.save(); c.translate(dx,slope(dx)+14); c.rotate(.30); dog_(c,0,0,1.75,1,'walk' if u<2 else 'stand',p*1.2,t,mood='calm' if u<2.1 else 'sad',ear=.6,head=(0,0) if u<2.2 else (18,16)); c.restore(); storm2(c,u,1,110); mist(c,u,1100,800,'DCE4EA',.55,7,160); c.restore(); grade(c,'2A3A58',.14); grain(c,u); cap(c,u,'Then, one winter...',None,.15,1.9)
def lying(c,x,y,s,t,**k): c.save(); c.translate(x,y); c.rotate(-math.pi/2+.05); human(c,'tom',0,0,s,t,f=-1,wind=.25,shadow=0,**k); c.restore()
def snowfield(c,t,key='field',top=1470): psky(c,t,'2A3650','7888A0',6,20,contrast=1.2); pines_(c,top+30,'3E4C62',10,560,4,0,.7); meadow(c,key,lambda x:top+10*math.sin(x*.008),'A9B8C8',depth=700,n=2600,hgt=24,snow_=1)
def w9(c,u,d):
    c.save(); zoom(c,u,d,1.05,1.22,500,1520); snowfield(c,u); t=on12(u); lying(c,1130,G+20,1.7,t,eye=.5-.5*ez((u-2.6)/.8),brow=.9,lh=(-30,110),rh=(40,80),lf=(-16,0),rf=(20,-6)); k=ez(u/.8); nu=u>1.1; pl=u>2.5; tug=10*math.sin(u*9)*pl; c.save(); c.translate(Lp(-160,20 if not pl else 120,k)+(-30*ez((u-2.5)/.4))+tug*.6,0); dog_(c,232,G+36,1.9,1,'run' if k<.95 else 'pull' if pl else 'stand',u*11,t,mood='sad',head=(12+8*math.sin(u*7)*nu,58+6*math.sin(u*7)) if nu and not pl else (0,0),ha=.35*(nu and not pl),ear=.5); c.restore(); storm2(c,u,1,90); mist(c,u,1260,560,'D4DEE8',.5,7,140); c.restore(); grade(c,'1A2A4A',.16); grain(c,u); cap(c,u,"He didn't get up.",None,1.4,4.3)
def w10(c,u,d):
    c.save(); zoom(c,u,d,1.12,1.0); sx=u*900; psky(c,u,'141E36','4A5A7A',2,40); pines_(c,1440,'2E3C54',10,560,4,sx*.25,.8); pines_(c,1540,'1C2638',7,860,9,sx*.7); c.save(); meadow(c,'field',lambda x:1470+10*math.sin(x*.008),'8C9CB2',depth=700,n=2600,hgt=24,snow_=1); c.restore(); t=on12(u); p=u*13; dog_(c,520+30*math.sin(u*2),G-10-16*abs(math.sin(p)),2.9,1,'run',p,t,mood='calm',ear=1,mouth=.5,tone=.16); [(ell(c,380-70*i-(u*300)%70,G-10-24*((i*7)%3),24-3*i,18-2*i),fill(c,'FFFFFF',.55)) for i in range(5)]; storm2(c,u,1,130,1.8); mist(c,u*3,1360,620,'B8C6D8',.5,7,300); c.restore(); grade(c,'14203C',.16); grain(c,u); cap(c,u,'So the dog ran.',None,.2,3.8)
def w11(c,u,d):
    op=ez((u-2.2)/.35); c.save(); zoom(c,u,d,1.04,1.14,620,1420); psky(c,u,'141E36','3E4E6E',2,20); wash(c,'cot',520,760,760,800,'3A3E4A','6E6E76',5); c.move_to(470,780); c.line_to(820,520); c.line_to(1400,560); c.line_to(1400,800); c.close_path(); fill(c,'C8D4E0'); panes(c,((1000,960,100,120),),u); c.rectangle(650,1010,260,560); fill(c,'F8D48C' if op>.02 else '4A3224'); op>.02 and glow(c,780,1300,760,'FFC66A',.6*op)
    if op>.02: c.save(); c.rectangle(650,1010,260,570); c.clip(); human(c,'hilda',790,1572,1.28,on12(u),f=-1,wind=.1,rh=(66,-10),lh=(-10,120),brow=.5,mouth=.5,look=(.6,.8)); c.restore(); c.save(); c.translate(706,1290); lantern(c,u,1.0); c.restore()
    w=260*(1-.86*op); shape(c,lambda c:(c.move_to(910-w,1010),c.line_to(910,1010),c.line_to(910,1572),c.line_to(910-w,1572+20*op),c.close_path()),'5E4030',5); rr(c,630,990,300,20,5); fill(c,'2E2018'); meadow(c,'yard',lambda x:1560,'9AAABE',depth=600,n=2200,hgt=22,snow_=1); t=on12(u); bk=abs(math.sin(u*8)); j=u<2.2; dog_(c,390+40*j*bk,G+30-(26*bk if j else 0),2.3,1 if u<3.3 else -1,'stand',0,t,mood='sad',mouth=bk if u<3 else 0,head=(0,-14*bk if j else 0),ha=-.25*bk if j else -.1,ear=.4,tone=.10); storm2(c,u,1,100); c.restore(); grade(c,'14203C',.12); grain(c,u); u<2.2 and [cap(c,u-.2-i*.66,'WOOF!',None,-.3,.60,[300,430,300][i]) for i in range(3)]
def w12(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.12); psky(c,u,'0E1628','3A4868',2,20); pines_(c,1380,'26324A',11,420,4,0,.8); hl=lambda x:1420+50*math.sin(x*.004+.6); meadow(c,'hill2',hl,'7E8EA6',depth=800,n=2400,hgt=20,snow_=1); t=on12(u); x0=Lp(330,800,u/d)
    for i,(w,o) in enumerate((('rolf',-170),('hilda',-330),('ilo',-490))): x=x0+o; p=x/15+i; a=22*math.sin(p); y=hl(x)+40+30*i; human(c,w,x,y,.92,t,wind=.9,lean=.12,lf=(a,-max(0,9*math.cos(p))),rf=(-a,-max(0,-9*math.cos(p))),rh=(62,20)); glow(c,x+66,y-190,230,'FFC66A',.55); c.save(); c.translate(x+62,y-222); lantern(c,u,.75); c.restore()
    dog_(c,x0+110,hl(x0+110)+56,1.05,1,'run',u*12,t,ear=1,tone=.2); storm2(c,u,1,110); mist(c,u,1300,700,'8EA0BA',.5,7,120); c.restore(); grade(c,'14203C',.12); grain(c,u); cap(c,u,'"Show us, boy!"',None,.3,4.0)
def w13(c,u,d):
    c.save(); zoom(c,u,d,1.18,1.04,520,1500); snowfield(c,u+7); k=ez((u-1.7)/1.2); glow(c,Lp(1300,930,k),1300,780,'FFC66A',.6*k); t=on12(u); lying(c,930,G+30,1.7,t,eye=.0+.6*ez((u-3.0)/.6),brow=.6,lh=(-30,110),rh=(40,80)); dog_(c,470,G-62,1.9,-1,'lie',0,t,mood='sleep' if u<1.4 else 'calm',head=(-6,4) if u<1.4 else (0,-16),ha=.1,shadow=0); [(ell(c,x,y,r_,9),fill(c,'FFFFFF',.9)) for x,y,r_ in((470,G-128,46),(540,G-122,30),(760,G-60,36))]
    for w,x0,f in(('hilda',1010,-1),('rolf',1120,-1)): x=x0+300*(1-k); human(c,w,x,G-10,1.62,t,f=f,wind=.6,lean=.10,rh=(70,30),brow=.7,look=(.4,1),lf=(18*math.sin(u*9)*(k<.98),0),rf=(-18*math.sin(u*9)*(k<.98),0)) if k>.01 else None
    k>.01 and (c.save(),c.translate(1010+300*(1-k)-132,G-420),lantern(c,u,1.25),c.restore()); storm2(c,u,.9,70); mist(c,u,1300,520,'D4DEE8',.4,7,100); c.restore(); grade(c,'1A2A4A',.10); grain(c,u); cap(c,u,'He kept him warm','until they came.',.3,4.5)
def w14(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.10,560,1100); wash(c,'bedw',-300,-200,1700,2400,'8A8070','E6DCC4',6); glow(c,900,300,1000,'FFEFC8',.6); t=on12(u); k=ez((u-.5)/.8); st=22*math.sin(u*2.6)*(k>.95)
    K=DOG; taper(c,[(1240,1560),(1000,1330),(800,1120)],[300,230,160],K['body'],6); shape(c,lambda c:(c.move_to(-60,1290),c.curve_to(300,1230,700,1250,1140,1300),c.line_to(1140,2200),c.line_to(-60,2200),c.close_path()),'DCE2E6',6); [line(c,[(x,1300),(x+40,1500),(x-10,1700),(x+30,1980)],4,LN,.3) for x in(160,420,700,930)]
    c.save(); c.translate(700,1080); c.scale(-1,1); dhead(c,0,0,6.0,t,.16,0,'sad' if u<1.3 else 'sleep' if u>2.8 else 'happy'); c.restore(); bighand(c,Lp(-420,395,k)+st,Lp(700,842,k)+st*.3,.20,WHO['tom']['skin'],'9AA8B4',1.0,1,.20,.4); c.restore(); grade(c,'FFE6B8',.10); grain(c,u); cap(c,u,'"Good boy."',None,1.5,4.2)
GH=lambda x:1560-.10*(x-540)
def w15(c,u,d):
    c.save(); zoom(c,u,d,1.0,1.12,500,1420); psky(c,u,'8FA6B4','FBE6BE',8,8); glow(c,900,700,900,'FFE3A0',.5); pines_(c,1440,'B6BE9A',9,420,5,0,.55); meadow(c,'hillg',GH,'A8B070',depth=700,n=4200,hgt=44); t=on12(u); kn=ez((u-2.0)/.5)*(1-ez((u-3.4)/.5)); up=ez((u-3.3)/.6)
    wk=u<1.1; x=Lp(480,640,cl(u/1.1)); p=x/22; a=24*math.sin(p); f=1 if u<1.5 or u>3.9 else -1
    if up<.05: dx=Lp(110,250,cl(u/1.1)); dog_(c,dx,GH(dx)+70,1.9,1,'walk' if wk else 'sit',dx/20,t*.7,mood='calm' if wk else 'sad',grey=.9,head=(0,10),ha=.12,wag=.4)
    X=x-210*ez((u-1.5)/.6); human(c,'tomo',X,GH(X)+70,1.9,t,f=f,wind=.35,hip=Lp(205,128,kn),lf=(a,0) if wk else (-26*kn-8,0),rf=(-a,0) if wk else (40*kn+10,0),lean=.05+.22*kn,lh=(Lp(-14,58,max(kn,up)),Lp(124,104,max(kn,up))),rh=(Lp(20,62,max(kn,up)),Lp(124,112,max(kn,up))),look=(.4,.8),smile=.9,brow=.3,tilt=.08)
    if up>=.05: dog_(c,X-70*f*0+(-60 if f<0 else 60)*1,Lp(GH(X)+40,GH(X)-250,up),1.75,f,'lie',0,t*.7,mood='happy',grey=.9,shadow=0,ha=-.1); k=WHO['tomo']; sx=X+(-60 if f<0 else 60); taper(c,[(X+f*8,Lp(GH(X)-470,GH(X)-500,up)),(X+f*70,Lp(GH(X)-100,GH(X)-330,up)),(X+f*150,Lp(GH(X)+10,GH(X)-262,up))],[30,24,20],k['coat'],3.4); _hand(c,X+f*150,Lp(GH(X)+10,GH(X)-262,up),0 if f>0 else math.pi,k['skin'],1.9)
    c.restore(); grade(c,'FFD9A0',.12); grain(c,u); cap(c,u,'Years later,','it was his turn.',1.3,4.9)
from ink import _hand
def w16(c,u,d):
    c.save(); zoom(c,u,6,1.18,1.0,540,1500); psky(c,u,'D08A6A','FFE2A8',4,8); glow(c,540,1120,1100,'FFD27A',.75); ell(c,540,1180,120,120); fill(c,'FFF0C0'); [(c.move_to(-300,1900),[c.line_to(x,y-am*abs(math.sin(x*.0036+i*1.7))) for x in range(-300,1500,16)],c.line_to(1500,1900),c.close_path(),fill(c,cc,.8)) for i,(y,am,cc) in enumerate(((1330,110,'C88A72'),(1430,90,'9A6A62')))]; tp=lambda x:1570-70*math.exp(-((x-520)/330)**2); meadow(c,'top',tp,'6E6444',depth=700,n=4200,hgt=46); t=on12(u)
    human(c,'tomo',430,1560,1.75,t,wind=.45,hip=40,lf=(86,-4),rf=(112,2),lean=-.04,lh=(66,92),rh=(96,64),smile=1,eye=.9,look=(.5,-.1),coatlen=26,shadow=0); dog_(c,660,1556,1.75,1,'lie',0,t*.6,mood='calm' if u<1.5 else 'happy',grey=.9,head=(-10,2),shadow=0,wag=.8); tufts(c,u,lambda x:1566,'5A5238',46,9,120,960,10,54); [(c.move_to(x+q*18,y),c.curve_to(x+q*9,y-10+6*math.sin(u*7+i),x+q*3,y-4,x,y),stroke(c,'5A3A34',3.4)) for i,(x,y) in enumerate((((u*34+i*70)%1300-100,860+50*math.sin(i*2)) for i in range(5))) for q in(-1,1)]
    c.restore(); grade(c,'FFC88A',.10); p=C.LinearGradient(0,0,0,900); p.add_color_stop_rgba(0,.10,.06,.10,.5*ez((u-1)/1)); p.add_color_stop_rgba(1,.10,.06,.10,0); c.set_source(p); c.paint(); grain(c,u); u>1.3 and endtext(c,u-1.3,'He saved a dog.','The dog saved him.')
SH=[(3.7,w1),(3.0,w2),(3.5,w3),(4.0,w4),(4.9,w5),(4.5,w6),(5.2,w7),(4.0,w8),(4.6,w9),(4.0,w10),(4.3,w11),(4.3,w12),(4.8,w13),(4.5,w14),(5.2,w15),(7.0,w16)]
def audio(T,s):
    S=Song(T); pi=S.inst(0,vol=102,pan=60,rev=80); vc=S.inst(42,vol=102,pan=80,rev=75); st=S.inst(49,vol=94,pan=48,rev=85); fl=S.inst(73,vol=82,pan=74,rev=90); hp=S.inst(46,vol=90,pan=86,rev=85); gt=S.inst(24,vol=92,pan=40,rev=55); pz=S.inst(45,vol=92,pan=52); hn=S.inst(60,vol=88,pan=36,rev=80); tk=S.inst(116,vol=108,rev=55); ob=S.inst(68,vol=82,pan=44,rev=85); b=.36
    A=['D3 A3 D4 F4','Bb2 F3 Bb3 D4','F2 C3 A3 C4','C3 G3 C4 E4']
    # 1 the rain
    pi.arp(.05,s[4]-.1,A,b,(0,1,2,3,2,1),6,54,1.5); S.steps(.1,2.1,.42,.10); vc.seq(s[1]+.2,'A3:3 F3:3 G3:4',b,70); pi.seq(s[1]+.2,'F5:2 E5:1 D5:3 A4:3',b,58); S.whoosh(s[2]+.2,.6,.03); fl.seq(s[2]+1.7,'A5 D6 F6:2 E6:2',.18,62); fl.seq(s[3]+.1,'D5:3 F5:1 A5:2 G5:2 F5:1 E5:1 F5:4',b*.8,74); S.steps(s[3]+.1,s[4]-.2,.45,.08)
    # 2 shoes, walks
    pz.seq(s[4]+.05,'F3 C4 A4 C4 F3 C4 A4 C4 G3 D4 Bb4 D4 C3 G3 E4 G4 F3 C4 A4 C4 F4:3',.21,88); ob.seq(s[4]+.5,'C5 A4 F4 A4 C5:2 D5 C5 Bb4:2 G4:2 - A4 Bb4 C5:3',.21,76); S.thump(s[4]+1.7,.14,90)
    gt.arp(s[5],s[6]-.1,['F3 C4 F4 A4','C3 G3 E4 G4','D3 A3 D4 F4','Bb2 F3 D4 F4'],.19,(0,2,1,3,2,1),6,74,.8); fl.seq(s[5]+.1,'C5:2 F5:2 A5:3 G5:1 E5:2 G5:2 C6:3 A5:1 F5:4 D5:2 F5:2',.19,80); st.pad(s[5],s[6],['F3 A3 C4','E3 G3 C4','F3 A3 D4','F3 Bb3 D4'],1.14,48); S.birds(s[5]+.5,50)
    # 3 the bad day
    pi.arp(s[6]+.1,s[7]-.1,['D3 A3 D4 F4','Bb2 F3 Bb3 D4','G2 D3 Bb3 D4'],.33,(0,1,2,3,2,1),6,50,1.4); vc.seq(s[6]+.5,'F3:4 E3:2 D3:4 F3:2 A3:5',.33,82)
    # 4 the mountain
    S.wind(s[7]-.3,s[13],.075,420); st.pad(s[7],s[7]+2,['D3 A3 D4'],2,56); q=s[7]+2.0; S.whoosh(q,1.1,.09); st.seq(q,'G#4+D5:1 A4+Eb5:3',.4,96); tk.n(q,'D2',.6,116); S.thump(q+.35,.4); S.thump(q+.9,.3)
    vc.seq(s[8]+.2,'D3:2 C#3:2 D3:2 F3:2 E3:4',.36,86); pi.seq(s[8]+1.2,'A4:2 G#4:2 A4:4',.36,48); st.pad(s[8]+2.5,s[9],['D3 F3 A3'],2,44)
    g=.17; vc.arp(s[9],s[11]+4.1,['D2 D3 A2 D3','Bb1 Bb2 F2 Bb2','G1 G2 D2 G2','A1 A2 E2 A2'],g,(0,1,2,1),8,100,.15); tk.arp(s[9],s[11]+4.1,['D2 A2'],g*2,(0,1,0,0),4,94,.3); st.seq(s[9]+.05,'D5:4 F5:2 E5:2 D5:4 C5:4 Bb4:4 D5:4 C#5:4',g,86); hn.seq(s[9]+.05,'D4:8 Bb3:8 G3:8',g,80); S.steps(s[9],s[10]-.1,.115,.09)
    st.seq(s[10]+.05,'A4+D5:6 Bb4+D5:6 A4+C#5:6',g,70); [(S.thump(s[10]+.25+i*.65,.20,120)) for i in range(3)]; pi.n(s[10]+2.3,'D4 A4 D5 F5',1.6,86); hn.seq(s[11]+.05,'D4:4 F4:4 A4:6 G4:2 F4:4 E4:4',g,94); st.seq(s[11]+.05,'D5:4 F5:4 A5:6 G5:2 F5:4 E5:4',g,92); S.steps(s[11],s[12]-.1,.16,.07)
    # 5 found, morning
    pi.arp(s[12]+.2,s[13]-.1,['D3 A3 D4 F4','Bb2 F3 D4 F4','F2 C3 A3 C4'],.3,(0,1,2,3,2,1),6,56,1.3); vc.seq(s[12]+.5,'A3:3 Bb3:1 A3:4 F3:3 G3:1 A3:4',.3,86); st.pad(s[12]+1.8,s[13],['F3 Bb3 D4','F3 A3 C4'],1.5,54)
    F=['F2 C3 A3 C4 F4','C3 G3 C4 E4 G4','D3 A3 D4 F4 A4','Bb2 F3 Bb3 D4 F4']; pi.arp(s[13]+.1,s[15]-.1,F,.22,(0,1,2,3,4,3,2,1),8,60,1.1); ob.seq(s[13]+.5,'C5:3 A4:1 F4:4 G4:2 A4:2 C5:4',.22,70); st.pad(s[13],s[15],['F3 A3 C4','E3 G3 C4','F3 A3 D4','F3 Bb3 D4'],1.76,50); fl.seq(s[14]+.1,'C5:4 D5:2 E5:2 F5:6 A5:2 G5:4 F5:4',.22,74); S.birds(s[13]+1.6,46); S.birds(s[14]+.4,46)
    t=s[15]; g=.25; pi.arp(t,T-1.6,F,g,(0,1,2,3,4,3,2,1),8,74,1.1); st.pad(t,T-1,['F3 A3 C4 F4','E3 G3 C4 G4','F3 A3 D4 A4','F3 Bb3 D4 F4'],g*8,76); vc.seq(t,'F3:4 A3:4 G3:4 C4:4 A3:4 D4:4 F4:5',g,88); fl.seq(t,'A5:3 G5:1 F5:2 C5:2 G5:3 F5:1 E5:2 G5:2 F5:3 A5:1 D6:4 C6:6',g,84); hn.seq(t+g*8,'E4:8 F4:8 F4:6',g,62); hp.seq(t+1.3,'F4 A4 C5 F5 A5 C6',.09,64); pi.n(T-1.6,'F2 C3 A3 F4',1.5,62)
    return S.out()
if __name__=='__main__': main(SH,audio,'ink-dog.mp4')
