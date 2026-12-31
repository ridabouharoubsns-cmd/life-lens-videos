from stick import *
S=.95; BX,IX=315,815
def spade_(r=0): return lambda c:(c.rotate(r),spade(c,'9AA6B4'))
def dig(c,u,x=165,mood='angry',v=9,hold=None,lean=.5):
    p=math.sin(u*v); fig(c,'bo',x,GY+30,S,1,hip=170+10*p,lean=lean+.12*p,lh=(40,110+30*p),rh=(112,116+44*p),mood=mood,t=u,look=.6,hold=hold or spade_(-.5+.35*p)); dirt(c,BX,GY+30,(u%.7),-190); dirt(c,BX,GY+30,((u+.35)%.7),170)
def water_(c,u,x=655,m='smile'):
    fig(c,'ida',x,GY+20,S,1,lh=(-40,110),rh=(96,44),lean=.12,mood=m,t=u,look=.4,hold=can(.9)); drops(c,x+206,GY-150,u,12)
def d1(c,u,d):
    c.save(); zm(c,L(1.16,1.06,ez(u/d)),540,1560); gardens(c,u); bed(c,BX,GY+40); bed(c,IX,GY+40); k=ez((u-.5)/.5)*(1-ez((u-2.2)/.5)); pt=max(0,math.sin((u-1.4)*11))*22*(1.4<u<2.2); up=ez((u-2.5)/.4)
    for w,x,q in(('bo',BX-150,.0),('ida',IX-150,.12)):
        v=u-q; k=ez((v-.4)/.5)*(1-ez((v-2.2)/.5)); fig(c,w,x,GY+30,S,1,hip=L(205,118,k),lean=.72*k,lh=(L(-46,96,k),L(110,138-pt,k)),rh=(L(70,128,k),L(60,128-pt,k)),mood='smile' if u<2.6 else 'laugh',t=u,look=.5)
        z=(v-.75)/.35
        if v<.75: hx1,hy=hand(x,GY+30,S*P[w].get('size',1),1,(L(70,128,k),L(60,128,k)),L(205,118,k),.72*k); seed(c,hx1+14,hy-26,.62,'awake',u)
        elif z<1: seed(c,x+150,L(GY-60,GY+34,ein(v-.75,.35)),.62,'awake',u)
        if v>2.7: z=ez((v-2.7)/.3); sign=lambda: None
    c.restore(); pill(c,'Same day. Same seed.',ez((u-.2)*4),200,88)
def d2(c,u,d):
    c.save(); zm(c,1.1,540,1560); gardens(c,u+5); up=u>2.0; bed(c,BX,GY+40,150,min(1,u*1.5)); bed(c,IX,GY+40); ell(c,IX,GY+40,60,13); fill(c,'5A3420',.6*ez(u/2))
    if not up: dig(c,u)
    else:
        k=back(u-2.0,.35); sh=5*math.sin(u*40)*(u>2.4); fig(c,'bo',165,GY+30,S,1,lean=.1,lh=(-60,90),rh=(L(110,112,k),L(116,-20,k)+sh),mood='angry',t=u,look=.6); hx1,hy=hand(165,GY+30,S*1.05,1,(112,-20+sh),205,.1); seed(c,hx1+6,hy-46,.8,'dizzy',u,.12*math.sin(u*40))
    water_(c,u,m='smile' if u<4 else 'kind'); c.restore(); pill(c,'Day 2',ez(u*4),200,96); bubble(c,'Why are you NOT growing?!',540,700,(u-2.3) if u<4.15 else 0,-180,66); bubble(c,'Give it time, Bo.',700,740,u-4.3,20,72)
def d3(c,u,d):
    i=min(2,int(u/1.8)); v=u-i*1.8; m=('day','rain','night')[i]; c.save(); zm(c,L(1.14,1.2,v/1.8),430,1560); gardens(c,u+12,m); bed(c,BX,GY+40,150,1); bed(c,IX,GY+40); 
    if i==0: dig(c,v,hold=lambda c:magnifier(c),v=4,mood='shock' if v>1 else 'angry'); water_(c,v)
    if i==1: rainy(c,u,[(700,1010,165)],90); dig(c,v,v=11); fig(c,'ida',680,GY+20,S,-1,lh=(-46,110),rh=(100,40),mood='calm',t=u,hold=umbrella_)
    if i==2: dig(c,v,v=13,mood='hot'); lantern_at(c,500,GY+10,u); fig(c,'ida',770,GY-6,S,1,lean=.04,hip=205,mood='calm',lh=(-50,110),rh=(50,110),t=u*.4,tilt=.22) if 0 else (bubble_z(c,760,1240,v))
    c.restore(); pill(c,('Day 4','Day 7','Day 12')[i],back(v,.25),200,104)
def umbrella_(c): umbrella(c,'E2574C',1)
def lantern_at(c,x,y,t): glow(c,x,y-60,420,'FFC766',.6); c.save(); c.translate(x,y-100); lantern(c,t,1.2); c.restore()
def bubble_z(c,x,y,v): [text(c,'z',int(60+26*i),x+50*i+8*math.sin(v*3+i),y-90*i-30*v,'FFFFFF',ez(v*3-i*.5),900,ltr=True) for i in range(3)]
def d4(c,u,d):
    c.save(); zm(c,L(1.0,1.05,ez(u/d)),540,1200); sky(c,'6CC4EE','F4F6D8'); c.rectangle(-200,640,1500,1700); p=C.LinearGradient(0,640,0,1920); p.add_color_stop_rgb(0,*hx('A06A42')); p.add_color_stop_rgb(1,*hx('4A2A1C')); c.set_source(p); c.fill(); q=random.Random(8)
    for i in range(60): ell(c,q.randint(-50,1130),q.randint(720,1950),q.randint(8,30),q.randint(6,18)); fill(c,('6A4026','C08A5A','84542F')[i%3],.45)
    c.rectangle(-200,616,1500,46); out(c,'6DBE4F',8); [(c.move_to(x,620),c.line_to(x+8*math.sin(u*2+x),580-(x*7)%26),stroke(c,'4E9A45',9)) for x in range(-20,1120,34)]
    bar(c,540,600,540,1960,8,'5A3420')
    # Bo's side: a shaft and a hand that keeps pulling the seed up
    c.rectangle(180,600,190,440); fill(c,'2E1A12'); y=930-250*abs(math.sin(u*2.6))**.7; bar(c,275,-100,275,y-70,22,INK); ell(c,275,y-58,30,26); fill(c,INK); [bar(c,275+a,y-52,275+a*1.3,y-20,10,INK) for a in(-20,0,20)]; seed(c,275,y+10,1.35,'dizzy',u,.16*math.sin(u*17))
    # Ida's side: roots
    g=ez((u-.5)/3.6)
    def root(pts,k,w):
        n=max(0,min(1,k))*(len(pts)-1); 
        if n<=0: return
        P_=[pts[0]]+[pts[i] for i in range(1,int(n)+1)]; i=int(n); 
        if i<len(pts)-1: P_.append((L(pts[i][0],pts[i+1][0],n-i),L(pts[i][1],pts[i+1][1],n-i)))
        for ww,cc in((w+8,INK),(w,'F6E9C8')): c.move_to(*P_[0]); [c.line_to(*q) for q in P_[1:]]; stroke(c,cc,ww)
    glow(c,810,980,520,'FFE07A',.35*g)
    for o,a,w in((0,0,17),(.12,-1,11),(.12,1,11),(.3,-1.7,9),(.3,1.6,9)): root([(810+a*(18*j+4*j*j*.4)+16*math.sin(j*1.3+a*3),1000+(82-14*abs(a))*j) for j in range(10)],g*1.25-o,w)
    sg=ez((u-3.2)/1.4); sg and (c.move_to(810,900),c.line_to(810,L(900,672,sg)),stroke(c,INK,24),c.move_to(810,900),c.line_to(810,L(900,672,sg)),stroke(c,'A8E07A',15)); seed(c,810,960,1.45,'sleep' if u<4.2 else 'awake',u,.05*math.sin(u*1.5)); u<4 and bubble_z(c,880,860,u%2)
    c.restore(); pill(c,'Meanwhile, underground...',ez(u*4),200,78); bubble(c,'Let me sleep!',270,1300,u-1.0 if u>1 else 0,-10,64) if 0 else None
    if u>.9: k=back(u-.9,.35); rr(c,70,1180,410,130,40) if k>.5 else None; k>.5 and (out(c,'FFFFFF',7),text(c,'Let me sleep!',62,275,1188,INK,1,800,ltr=True))
    if u>2.6: k=back(u-2.6,.35); rr(c,590,1740,440,130,40); out(c,'FFFFFF',7); text(c,'Growing quietly.',52,810,1756,INK,1,800,ltr=True)
def d5(c,u,d):
    g=.30*back(u-.7,.7) if u>.7 else 0; c.save(); zm(c,L(1.1,1.2,ez((u-1)/2)),540,1540); gardens(c,u+20,'dawn'); bed(c,BX,GY+40,150,1); bed(c,IX,GY+40); puff(c,IX,GY+20,u-.75,9,'A06A42'); sunflower(c,IX,GY+36,g,u); u>.7 and glow(c,IX,GY-100,260,'FFF0A0',.4*(1-ez((u-1.5))))
    j,h=jump(u-.9,.7,60) if .9<u<1.6 else (0,0); fig(c,'ida',655,GY+20-j,S,1,hip=205+h,lh=(-90,-40) if .9<u<2.2 else (-46,100),rh=(96,-50) if .9<u<2.2 else (70,60),mood='smile' if u<.9 else 'laugh' if u<2.7 else 'kind',t=u,look=.5)
    s=ez((u-2.9)/.5); fig(c,'bo',175,GY+30,S,1,lean=.16*(1-s)+.1*s,lh=(-50,110),rh=(L(118,60,s),L(-6,120,s)) if u>1.2 else (60,110),mood='calm' if u<.9 else 'shock' if u<3 else 'sad',t=u,look=.8,tilt=.14*s); c.restore()
    pill(c,'Day 15',ez(u*4)*(1-ez((u-1.6)*4)),200,96); bubble(c,'HOW?!',250,760,(u-1.3) if u<2.8 else 0,0,100); bubble(c,'I let it rest.',690,760,u-3.0,30,80)
def d6(c,u,d):
    c.save(); zm(c,L(1.0,1.12,ez((u-1)/2)),430,1580); gardens(c,u+30,'gold'); bed(c,BX,GY+40,150,1-ez((u-2.3)/.5)); bed(c,IX,GY+40); sunflower(c,IX,GY+36,1,u)
    k=ez((u-1.9)/.4)*(1-ez((u-3.0)/.4)); gv=u<1.75; sit=ez((u-3.5)/.4); itch=(3.05<u<3.6)*math.sin(u*30)*16
    x,w=go(700,455,u-.1,.9,S); fig(c,'ida',x,GY+66,S,-1,lh=(-46,100),rh=(L(60,112,ez((u-1.0)/.3)),L(100,20,ez((u-1.0)/.3))) if u<2.1 else (60,104),mood='kind' if u<3.7 else 'laugh',t=u,look=.4,**(w if .1<u<1 else {}))
    if 1.0<u<1.75: hx1,hy=hand(x,GY+66,S,-1,(112,20)); seed(c,hx1-8,hy-34,.7,'awake',u)
    sad='sad' if u<1.5 else 'kind' if u<3.0 else 'hot'
    if u<3.5: fig(c,'bo',165,GY+30,S,1,hip=L(205,118,k),lean=.72*k,lh=(L(-46,96,k),L(110,138,k)),rh=(L(L(60,120,ez((u-1.3)/.3)*(u<2)),128,k)+itch,L(L(100,40,ez((u-1.3)/.3)*(u<2)),128,k)) if u<3.05 else (110+itch,90),mood=sad,t=u,look=.6)
    else: fig(c,'bo',165,GY+40,S,1,hip=L(205,52,sit),lf=(L(-34,96,sit),0),rf=(L(34,150,sit),0),lh=(-20,150),rh=(16,152),lean=-.03,mood='hot' if u<4.3 else 'smile',t=u,look=.5,tilt=.05*math.sin(u*12)*(u<4.3))
    c.restore(); pill(c,'Summer',ez(u*4)*(1-ez((u-1.4)*4)),200,96); bubble(c,'Now... do NOT touch it.',540,640,(u-3.6),-60,76)
def d7(c,u,d):
    c.save(); zm(c,L(1.14,1.0,ez(u/2)),540,1600); gardens(c,u+40,'day'); bed(c,BX-120,GY+40); bed(c,IX+110,GY+40); sunflower(c,BX-130,GY+36,L(.6,.95,ez(u/1.4)),u+1); sunflower(c,IX+110,GY+36,1.0,u); b=6*math.sin(u*3)
    fig(c,'bo',430,GY+70,S,-1 if u<2 else 1,lh=(-60,90),rh=(108,-30+b) if u<2 else (96,-50+b),mood='laugh',t=u,look=.3); fig(c,'ida',710,GY+70,S,-1,lh=(-46,100),rh=(96,-50-b) if u>2 else (60,90),mood='laugh',t=u,look=.3); [butterfly(c,x,y,u+i,col) for i,(x,y,col) in enumerate(((330,980,'F7A8C0'),(760,900,'FFFFFF'),(560,1120,'8FC4FF')))]; fall(c,u,('FFD23F','FFF3B8'),14,90,10); c.restore(); u>1.6 and moral(c,u-1.6,'Do not dig up','what is growing.')
SH=[(3.9,d1),(5.7,d2),(5.4,d3),(5.2,d4),(5.0,d5),(5.6,d6),(6.4,d7)]
def audio(T,s):
    m=Fx(T); A=[CH_('G3 B3 D4 G4'),CH_('C3 G3 C4 E4'),CH_('D3 A3 D4 F#4'),CH_('G3 B3 D4 G4')]
    play(m,mari,.05,s[3],A,.20,(0,2,1,3,2,1,3,2),.17,8); shaker(m,.05,s[2]+1.8,.2,.02); shaker(m,s[2]+1.8,s[3],.1,.018); mel=lambda t,q,b,v=.13:[m.pluck(t+i*b,N_(n),v*1.5) for i,n in enumerate(q.split()) if n!='-']
    mel(.05,'D5 - B4 D5 G5 - E5 - D5 - B4 G4 A4 - - - D5 - B4',.2); [m.bird(q) for q in(.4,2.1,s[1]+3.4)]
    for q in(.95,1.07): m.pop(q,300,.16)
    [m.noise(s[1]+i*.35,.16,300,2600,.12) for i in range(6)]; m.rise(s[1]+2.0,.25,300,900,.12); m.pop(s[1]+2.3,300,.2); m.noise(s[1],3.5,2500,6000,.012); m.pop(s[1]+4.3,560,.16)
    for i in range(3): m.pop(s[2]+i*1.8,700+120*i,.2); [m.noise(s[2]+i*1.8+j*.3,.14,300,2600,.11) for j in range(6)]
    m.noise(s[2]+1.8,1.8,1500,7000,.05); crickets(m,s[2]+3.6,s[3],.016); mel(s[2]+.05,'G4 A4 B4 C5 B4 A4 G4 A4 B4 C5 D5 E5 D5 C5 B4 A4 B4 C5 D5 E5 F#5 G5 A5 B5 C6 B5',.2,.1)
    play(m,keys,s[3],s[4],[CH_('G2 D3 B3 D4'),CH_('E3 G3 B3 E4')],.34,(0,1,2,3),.10,8); [bell(m,s[3]+.6+i*.42,N_(n),.055) for i,n in enumerate('D5 G5 B5 A5 D5 G5 A5 B5 D6 G6'.split())]; m.pop(s[3]+.9,500,.14); m.pop(s[3]+2.6,320,.12); [m.pop(s[3]+.3+i*1.2,220,.10) for i in range(4)]
    m.noise(s[4]+.7,.3,200,2000,.14); m.rise(s[4]+.7,.6,250,1100,.12); m.chime(s[4]+.95); m.laugh(s[4]+1.2,6,430,.11); m.pop(s[4]+1.3,240,.2); m.pop(s[4]+3,560,.14); play(m,mari,s[4]+.1,T-1.2,A,.2,(0,2,1,3,2,1,3,2),.13,8); play(m,keys,s[4]+.1,T-1.2,A,.4,(0,1,2,3),.07,4)
    mel(s[5],'D5 - B4 D5 G5 - E5 - D5 - B4 G4 A4 - - -',.2); [m.pluck(s[5]+3.05+i*.09,880+60*(i%2),.08) for i in range(6)]; m.pop(s[5]+3.5,160,.2); m.pop(s[5]+3.65,560,.13); mel(s[6]+.05,'G5 - B5 A5 G5 - E5 D5 E5 - G5 - B4 D5 - - C5 - E5 G5 F#5 - D5 - G5 - - - G5',.2); m.laugh(s[6]+.4,7,250,.12); m.laugh(s[6]+.7,7,440,.10); m.chime(s[6]+1.7); shaker(m,s[4],T-1.4,.2,.018); [m.bird(s[6]+q) for q in(.9,2.6,4.1)]; return m.out()
if __name__=='__main__': main(SH,audio,'stick-gardens.mp4')
