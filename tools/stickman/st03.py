from stick import *; import sys
L=lambda a,b,k:a+(b-a)*k
S=.85
def home(c,x,y,t,night=0,op=0,lit=0,w=560,h=690,col='F0D3A8',dr='2F7FA8'):
    """house front, x,y = bottom centre; op = door open 0..1, lit = window light 0..1"""
    c.rectangle(x-w/2,y-h,w,h); out(c,col,8)
    for i in range(5): rr(c,x-w/2-14+i*(w+28)/5+6,y-h-46,(w+28)/5-12,60,8); out(c,'E2B983',7)
    c.rectangle(x-w/2-16,y-h,w+32,26); out(c,'D9A06E',7)
    for a,b in((-200,-520),(60,-600),(200,-90),(-60,-585)): rr(c,x+a,y+b,54,24,6); fill(c,'D9B383',.8)
    dx=x+90; DW,DH=210,430
    def arch(k=1,g=0): c.move_to(dx-DW/2-g,y); c.line_to(dx-DW/2-g,y-DH+100); c.curve_to(dx-DW/2-g,y-DH-20-g,dx+DW/2+g,y-DH-20-g,dx+DW/2+g,y-DH+100); c.line_to(dx+DW/2+g,y); c.close_path()
    arch(g=20); out(c,'FFF3D6',7); arch(); out(c,'FFD98A' if (op>0 and night) else '5A3A34',7)
    if op<1:
        c.save(); arch(); c.clip(); c.translate(dx-DW/2,0); c.scale(1-.82*op,1); c.translate(-(dx-DW/2),0); arch(); out(c,dr,9)
        for q in(-.25,.25):
            for v in(0,1): rr(c,dx+q*DW-34,y-190-170*v+(30 if v else 0),68,130,14); c.set_source_rgba(.05,.15,.25,.35); c.set_line_width(6); c.stroke()
        ell(c,dx+72,y-205,11,11); out(c,'F4CC5A',5); c.restore()
    rr(c,x-215,y-420,130,150,60); out(c,'FFF3D6',7); rr(c,x-199,y-404,98,124,46); out(c,'FFDF8C' if lit>.5 else ('33415F' if night else '7FB6CC'),6); c.move_to(x-150,y-404); c.line_to(x-150,y-280); c.move_to(x-199,y-340); c.line_to(x-101,y-340); c.set_source_rgb(*hx(INK)); c.set_line_width(5); c.stroke()
    rr(c,x-222,y-272,146,20,8); out(c,'C8693B',6)
    for i in range(4): ell(c,x-198+i*32,y-284-6*(i%2),15,15); out(c,('E8506A','FFD24A')[i%2],5)
    rr(c,dx-DW/2-46,y-14,DW+92,34,10); out(c,'D8C7A8',7)
def bg(c,t,m='day',hs=1):
    n=m=='night'
    if n: sky(c,'141C42','3D4C80'); stars(c,t); moon(c,810,330,78); [cloud(c,(t*12+a)%1400-150,y,z,'53639A') for a,y,z in((200,480,.9),(900,250,.7))]
    else: sky(c,*(('6EC3EA','E4F5EC') if m=='day' else ('F0A868','FCE8C4') if m=='dusk' else ('8CCDF0','FFE9C9'))); sun(c,820,330,82,t); cloud(c,(t*14+100)%1300-100,360,1); cloud(c,(t*9+600)%1300-100,540,.7)
    houses(c) if hs else hills(c); land(c,'8CC261','A9D27E','')
    c.move_to(-400,GY-34); c.curve_to(200,GY-52,700,GY-30,1500,GY-44); c.line_to(1500,GY+120); c.curve_to(800,GY+140,300,GY+108,-400,GY+128); c.close_path(); fill(c,'E3C48E'); r=random.Random(2)
    for i in range(26): ell(c,r.randint(-100,1200),r.randint(GY-15,GY+100),14,6); fill(c,'C9A56C',.8)
    c.save(); c.rectangle(-400,0,1900,GY-46); c.rectangle(-400,GY+134,1900,900); c.clip(); grass(c,'5E9A42',t); c.restore()
def dim(c,a=.4): c.set_source_rgba(.05,.07,.27,a); c.paint()
def zm(c,z,x,y): c.translate(x,y); c.scale(z,z); c.translate(-x,-y)
def sack(c,x,y,s=1,items=0,r=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(r)
    if items: c.save(); c.translate(-34,-150); c.rotate(-.3); pot_(c,.8); c.restore(); c.rectangle(18,-190,14,70); out(c,'E8C060',5); ell(c,25,-196,15,15); out(c,'FFF1C2',5)
    c.move_to(-30,-128); c.curve_to(-120,-90,-105,4,-50,4); c.line_to(56,4); c.curve_to(112,2,116,-90,32,-128); c.line_to(48,-150); c.line_to(-46,-150); c.close_path(); out(c,'A98457',7); c.move_to(-32,-126); c.line_to(34,-126); c.set_source_rgb(*hx('6B4A2B')); c.set_line_width(10); c.stroke(); c.restore()
def pot_(c,s=1):
    c.save(); c.scale(s,s); c.move_to(38,0); c.curve_to(64,-6,54,-40,78,-46); c.set_source_rgb(*hx(INK)); c.set_line_width(20); c.stroke(); c.move_to(38,0); c.curve_to(64,-6,54,-40,78,-46); c.set_source_rgb(*hx('CFD8E0')); c.set_line_width(9); c.stroke()
    c.new_sub_path(); c.arc(-42,-4,26,1.2,5.1); c.set_source_rgb(*hx(INK)); c.set_line_width(9); c.stroke()
    ell(c,0,0,46,42); out(c,'CFD8E0',7); c.move_to(-28,-34); c.line_to(0,-66); c.line_to(28,-34); c.close_path(); out(c,'B9C6D2',6); ell(c,0,-70,8,8); out(c,'E2574C',5); c.restore()
def lantern(c): glow(c,0,45,190,'FFD777',.35); c.move_to(0,0); c.line_to(0,18); c.set_source_rgb(*hx(INK)); c.set_line_width(6); c.stroke(); rr(c,-24,18,48,64,10); out(c,'FFE28A',7); ell(c,0,54,9,15); fill(c,'F5872E'); rr(c,-28,12,56,14,5); out(c,'5B6B7D',5); rr(c,-28,78,56,14,5); out(c,'5B6B7D',5)
def zz(c,x,y,t):
    for i in range(3): k=(t*.5+i/3)%1; text(c,'z',int(46+12*i),x+70*k,y-150*k,'FFFFFF',math.sin(math.pi*k),900,ltr=True)
def hearts(c,x,y,t,n=3):
    for i in range(n): k=(t*.7+i/n)%1; heart(c,x+26*math.sin(t*3+i*2),y-130*k,.7+.3*i/n,1-k)
def d1(c,u,d):
    c.save(); zm(c,L(1.3,1.24,ez(u/d)),560,1720); bg(c,u); g=u-.75; up=ez(g/.35); rr(c,745,GY-66,170,70,12); out(c,'8A5A38',7); b=10*math.sin(u*20)*(g>0)
    st=max(0,math.sin((u-1.1)*9))*(1.1<u<2.6)
    fig(c,'zaki',L(825,770,up),GY,S,-1,L(82,203,up),(L(110,-40,up),0),(L(150,46,up),-46*st),(L(60,-70,up),L(10,40,up)),(L(70,135,up),L(-6,10+3*b,up)),L(-.05,.16,up),0,'calm' if g<0 else 'angry',u,.2,None if up>.4 else (lambda c:bread(c,0,-14)))
    if up>.4: bread(c,860,GY-86,.85)
    f=g-.3; bk=eout(f,1.0); x=L(455,300,bk)-L(0,330,ez((u-2.9)/1.6)); turn=u>2.9
    dog(c,x,GY+12,.95,-1 if turn else 1,'sit','low',ez(f/.2),u,'sad',.4 if f<0 else .1,run=u*11 if turn else (u*16 if 0<f<.7 else 0),ear=.25*(f<0))
    c.restore(); bubble(c,'Go away!',610,770,g-.15,50,64)
def base(c,u,m,**k): bg(c,u,m,0); home(c,330,GY-24,u,**k)
def d2(c,u,d):
    c.save(); zm(c,L(1.16,1.3,ez(u/d)),470,1720); base(c,u+3,'day'); br=u-1.5; gv=ez((u-2.3)/.5); eat=u-2.9
    pet=ez((u-3.6)/.4); x=L(1130,L(735,700,gv),eout(u,1.5))
    hold=(lambda c:bread(c,0,-10,.95)) if br<0 else (lambda c:bread(c,0,-10,.95,1)) if eat<0 else None
    sp=ez(br/.25)
    rr(c,360,GY-88,130,70,12); out(c,'8A5A38',7); fig(c,'nabil',420,GY-20,S,1,86,(106,14),(150,16),(L(66,20,sp),L(26,40,sp)),(L(L(88,150,gv),L(150,150+8*math.sin(u*7),pet),gv),L(L(22,20,gv),L(20,-4,pet),gv)),L(.02,.2,gv),.05,'smile' if br<0 else 'kind',u,.4,hold)
    if br>0: lx,ly=430+16*S,GY-20-S*(251-22-52); c.save(); c.translate(lx,ly); c.scale(-1,1); bread(c,0,0,.8,1); c.restore()
    k=ez((u-1.5)/.4); dog(c,x,GY+20,.92,-1,'low','sit' if u<2.5 else 'stand',k if u<2.5 else 1,u,'sad' if u<2.2 else 'happy',.2 if u<2.2 else 1.2,run=u*9 if u<1.35 else 0,ear=.35*k,mouth=.6*abs(math.sin(u*11))*(0<eat<1.6),hold=(lambda c:bread(c,18,0,.8*(1-.75*cl(eat/1.6)),1)) if 0<eat<1.6 else None)
    if 0<eat<1.7: [(ell(c,x-90+30*math.sin(i*9+int(u*6)),GY-150+((u*2+i*.3)%1)*150,5,5),fill(c,'D9963F')) for i in range(5)]
    hearts(c,x-60,GY-280,u) if eat>1.5 else None
    c.restore()
def d3(c,u,d):
    c.save(); zm(c,1.13,470,1720); base(c,u+8,'day'); lh=u>1.35; b=9*math.sin(u*22)*lh; x=L(1230,880,eout(u,1.3)); w=walk(u,9) if u<1.1 else {}
    rr(c,340,GY-88,130,70,12); out(c,'8A5A38',7); fig(c,'nabil',400,GY-20,S,1,86,(106,14),(150,16),(-40,90),(140,30+8*math.sin(u*6)),.16,.05,'kind',u,.2 if u<1.6 else .9); dog(c,618,GY+22,.86,-1,'sit',t=u,mood='happy',wag=1.1)
    fig(c,'zaki',x,GY+8+b*.5,S,-1,205,rh=(130,30+b) if lh else (45,110),lh=(34,56) if lh else (-50,110),lean=-.1*lh,tilt=-.12*lh,mood='laugh' if lh else 'smile',t=u,**w); c.restore()
    bubble(c,'Feeding a stray? Ha!',640,790,u-1.45,150,58)
def d4(c,u,d):
    c.save(); zm(c,L(1.06,1.3,ez((u-2.2)/2.2)),430,1650); base(c,u,'night',night=1); dim(c,.3); w=u<3.6
    x=L(1260,735,cl((u-.6)/3)); ph=(u*5); tip=dict(lf=(52*math.sin(ph),-max(0,44*math.cos(ph))),rf=(-52*math.sin(ph),-max(0,-44*math.cos(ph)))) if w else {}
    sack(c,x+62,GY-175,.8,r=.35+.04*math.sin(u*10)); rc=ez((u-3.7)/.6)
    fig(c,'thief',x,GY+8,S,-1,190+8*math.sin(ph*2)*w,lh=(-62,20),rh=(L(70,140,rc),L(60+10*math.sin(ph),-14,rc)),lean=.2,tilt=.04,mood='smile',t=u,look=.4,**tip)
    aw=ez((u-3.3)/.2); dog(c,250,GY+30,.92,1,'lie',t=u*.5,mood='sleep' if u<4.1 else 'alert',wag=0,ear=.95*aw); 
    if u<3.2: zz(c,380,GY-90,u)
    c.restore(); pill(c,'That night...',ez((u-.2)*3)*(1-ez((u-2.4)*3)))
def rings(c,x,y,z):
    for i in range(3):
        k=(z-i*.09)/.4
        if 0<k<1: c.new_sub_path(); c.arc(x,y,40+150*k+i*16,-.6,.45); c.set_source_rgba(1,.95,.6,1-k); c.set_line_width(11); c.set_line_cap(1); c.stroke()
BK=(.35,1.0,1.65,2.6,3.2)
def d5(c,u,d):
    z0=next((u-b for b in BK[::-1] if u>=b),9); c.save(); zm(c,L(1.3,1.14,ez((u-1.3)/1)),430,1650); shake(c,z0,7); lit=u>1.7; base(c,u+6,'night',night=1,lit=lit); dim(c,.3)
    if lit: glow(c,180,GY-370,260,'FFD777',.4)
    up=back(u,.3); run=u-1.35; j,hp=jump(u-.4,.65,90) if u>.4 else (0,0)
    sx,sy=797,GY-175; f=u-.55; fy=sy+(GY+26-sy)*bounce(f,.5) if f>0 else sy; sack(c,sx,fy,L(.8,1,ez(f/.3)),1 if f>.1 else 0,L(.39,0,ez(f/.3))); puff(c,sx,GY+20,f-.2)
    if run<0: fig(c,'thief',735+30*ez(f/.4)*0,GY+8-j,S,-1,200+hp,lh=(L(-62,-100,up),-30),rh=(L(140,95,up),L(-14,-50,up)),lean=-.12*up,mood='shock',t=u)
    else: x=735+620*ein(run,.7)+300*max(0,run-.5); x<1500 and fig(c,'thief',x,GY+8,S,1,192,lh=(-60,-20+30*math.sin(u*20)),rh=(90,-10-30*math.sin(u*20)),lean=.32,mood='shock',t=u,**walk(u,19)); puff(c,735,GY+10,run)
    m=max(0,1-z0/.22); dx=L(250,L(330,470,ez((u-1.5)/.7)),ez(u/.4)); dog(c,dx,GY+30,.95,1,'lie','bark',up,u,'alert',.5,ear=.95,mouth=m,run=u*17 if 1.5<u<2.15 else 0); rings(c,dx+190,GY-165,z0)
    c.restore()
def d6(c,u,d):
    c.save(); zm(c,1.14,470,1680); base(c,u+12,'night',night=1,op=1,lit=1); dim(c,.24); glow(c,180,GY-370,260,'FFD777',.4); glow(c,420,GY-230,360,'FFD777',.35)
    go=ez((u-2.3)/.9); sit=u>3.35; xz=L(1230,880,eout(u-.5,1.1)); sh=u>1.9; kn=ez((u-3.3)/.5); w=walk(u,13) if .4<u<1.4 else {}
    fig(c,'nabil',415,GY-18,S,1,203,(-34,0),(34,0),(-50,115),(92,10),0,.06,'smile' if u<3.3 else 'kind',u,.4,lantern)
    sack(c,L(640,640,0),GY+34,.95,1 if u<2.25 else 0)
    if u>=2.25: c.rectangle(659,GY-146,13,60); out(c,'E8C060',5); ell(c,665,GY-150,14,14); out(c,'FFF1C2',5); sack(c,640,GY+34,.95)
    # zaki takes the pot at 3.5
    got=u>3.6
    fig(c,'zaki',xz,GY+16,S,-1,L(203,118,kn),*(w.get('lf') or (L(-36,-60,kn),0),w.get('rf') or (L(36,56,kn),0)),(-46,110) if not got else (70,60),(L(L(50,80,ez((u-1.2)/.3)),L(110,95,ez((u-3.6)/.4)),kn),L(L(110,-20,ez((u-1.2)/.3)*(1-ez((u-2)/.4))),L(70,50,ez((u-3.6)/.4)),kn)),L(.06,.12,kn),.14*(sh and not got),'shock' if u<2.7 else 'shame' if u<4.3 else 'kind',u,.2,(lambda c:pot_(c,.85)) if got else None)
    x=L(560,690,go); dog(c,x,GY+58,.88,1,'stand','sit',ez((u-3.7)/.4),u,'happy',1.2,run=u*12 if 2.3<u<3.2 else 0,ear=.4,mouth=.1 if go and not got else 0,hold=(lambda c:(c.translate(20,16),pot_(c,.85))) if u>2.25 and not got else None)
    if u>4.4: hearts(c,xz-90,GY-420,u,2)
    c.restore(); bubble(c,'My things!',760,745,(u-1.2) if u<2.5 else 0,60,62)
def d7(c,u,d):
    c.save(); zm(c,1.1,560,1720); base(c,u+3,'morn'); kn=ez((u-1.1)/.4); x=L(1160,850,eout(u,1.2)); w=walk(u,9) if u<1 else {}; gv=ez((u-1.5)/.4); eat=u-2.0; hug=ez((u-3.6)/.5)
    fig(c,'nabil',400,GY-20,S,1,203,(-34,0),(34,0),(-50,115),(55,115),0,.08,'kind',u,.4)
    fig(c,'zaki',x,GY+16,S,-1,L(203,120,kn),*(w.get('lf') or (L(-36,-60,kn),0),w.get('rf') or (L(36,56,kn),0)),(L(64,60,hug),L(62,64,hug)),(L(L(84,140,gv),142,hug),L(L(56,34,gv),6+8*math.sin(u*6),hug)),.1*kn,.05,'kind',u,.2,None if eat>0 else (lambda c:bread(c,0,-12,1.05)))
    dog(c,L(600,622,gv),GY+44,.9,1,'sit','stand',ez((u-1.6)/.3)*(1-ez((u-3.5)/.4)),u,'happy',1.3,ear=.45,mouth=.5*abs(math.sin(u*11))*(0<eat<1.5),hold=(lambda c:bread(c,26,0,.9*(1-.8*cl(eat/1.5)))) if 0<eat<1.5 else None)
    if eat>.3: hearts(c,690,GY-300,u)
    butterfly(c,900,960,u,'F2A0C0'); c.restore(); c.identity_matrix(); moral(c,u-2.5,'Be kind today,','kindness remembers')
SH=[(4.6,d1),(5.4,d2),(4.4,d3),(5,d4),(4,d5),(5.8,d6),(6.8,d7)]
def audio(T,s):
    m=Fx(T); C4,D,E_,F_,G,A,B=261.6,293.7,329.6,349.2,392,440,493.9
    maj=[(G/2,B/2,D),(C4,E_,G),(D/2,F_*1.0595/2,A/2),(G/2,B/2,D)]; mn=[(A/2,C4,E_),(E_/2,G/2,B/2)]
    tune(m,.1,s[1],mn,.32,.14); tune(m,s[1]+.2,s[3]-.1,maj,.27,.17); m.pad(s[3],s[4]+1.4,[55,65.4,110],.045); tune(m,s[3]+.5,s[4]-.4,mn,.5,.13); tune(m,s[4]+1.5,s[5],mn,.2,.14); tune(m,s[5]+.2,s[6],maj,.4,.15); tune(m,s[6]+.1,T-1,maj,.27,.18)
    whine(m,.1); m.rise(.75,.3,250,520,.1); [m.thud(t) for t in(1.35,2.05)]; [m.pop(.95+i*.3,230+20*(i%2),.16) for i in range(5)]; whine(m,1.5); whine(m,3.1,.045); m.bird(3.9)
    whine(m,s[1]+.7,.045); m.noise(s[1]+1.48,.16,900,6000,.12); m.pop(s[1]+1.5,330); m.chime(s[1]+2.3); [m.noise(s[1]+2.95+i*.2,.09,700,4500,.07) for i in range(8)]; m.bird(s[1]+4.6)
    for i in range(3): m.step(s[2]+.15+i*.36)
    m.laugh(s[2]+1.45,8,290); m.laugh(s[2]+3,6,310,.16)
    crickets(m,s[3],s[4]+.3); crickets(m,s[4]+2.6,s[6]); 
    for i in range(5): m.step(s[3]+.75+i*.6)
    m.rise(s[3]+3.3,.3,500,800,.06); m.noise(s[3]+4.2,.7,60,220,.09,26)
    for b in BK: bark(m,s[4]+b)
    m.rise(s[4]+.45,.4,400,950,.1); m.thud(s[4]+.75); m.noise(s[4]+.72,.5,1200,6000,.09)
    for i in range(9): m.step(s[4]+1.4+i*.14)
    for i in range(5): m.step(s[5]+.45+i*.2)
    m.rise(s[5]+1.2,.3,350,600,.08); m.pop(s[5]+2.25,420); [m.step(s[5]+2.4+i*.18) for i in range(4)]; m.chime(s[5]+3.6); whine(m,s[5]+4.4,.03)
    for i in range(3): m.step(s[6]+.1+i*.35)
    [m.noise(s[6]+2.05+i*.2,.09,700,4500,.06) for i in range(7)]; bark(m,s[6]+3.7,.16); m.chime(s[6]+2.6); m.bird(s[6]+.6); m.bird(s[6]+4.8); return m.out()
if __name__=='__main__':
    st=[0]
    for d,_ in SH: st.append(st[-1]+d)
    if sys.argv[1:2]==['test']:
        ts=[float(x) for x in sys.argv[3:]] or [.3,1.4,2.2,3.6,st[1]+1,st[1]+2.1,st[1]+3.5,st[1]+5,st[2]+.8,st[2]+2.6,st[3]+1.8,st[3]+4.6,st[4]+.7,st[4]+1.7,st[4]+3.3,st[5]+1.5,st[5]+2.8,st[5]+5,st[6]+1.7,st[6]+5.5]
        hd(SH,None,sys.argv[2],ts); print(st)
    else: hd(SH,audio,'stick-bread.mp4')
