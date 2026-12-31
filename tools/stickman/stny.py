from tube import *
Lp=L; Y=1600; S1=1.32; RO='FFC98A'; RN='BFE8FF'
def stick_(c): c.move_to(8,-40); c.curve_to(4,-70,44,-74,42,-44); stroke(c,INK,20); c.move_to(8,-40); c.curve_to(4,-70,44,-74,42,-44); stroke(c,'9A6A3E',10); bar(c,8,-40,4,138,11,'9A6A3E')
def orb(c,x,y,t,s=1,a=1): glow(c,x,y,300*s,'FFE07A',.6*a); [(c.save(),c.translate(x,y),c.rotate(t*.6+i*math.pi/4),c.move_to(-7*s,0),c.line_to(0,-(92+10*math.sin(t*5+i))*s),c.line_to(7*s,0),c.close_path(),c.set_source_rgba(1,.95,.65,.5*a),c.fill(),c.restore()) for i in range(8)]; ell(c,x,y,34*s,34*s); fill(c,'FFF6C0',a); ell(c,x,y,22*s,22*s); fill(c,'FFFFFF',a)
def e1(c,u,d):
    cam(c,u,d,1.0,1.12,470,1430); nycity(c,u,56); c.save(); hill(c,u,.10); x=Lp(150,470,u/d); gy=lambda q:1540+.10*(540-q)+28; b=6*math.sin(u*4.2)
    dr=ez((u-1.5)/.5); 
    man(c,'old',x,gy(x),S1,1,132+b*.4,.42,lh=(-34,-12),rh=(96,66),ha=(-1.2,1.5),mood='strain' if u<1.4 else 'worry' if u<3.6 else 'tender',look=(0,.4),t=u,rim=RO,body=plate('2026'),hold=stick_,**stride(u,3.6,34)); hx_,hy=reach('old',x,gy(x),S1,1,(-34,-12),132,.42); sack(c,hx_-96,hy+150+b,1.35,-.22+.03*math.sin(u*4.2),0,u); hand(c,hx_,hy+b*.5,-1.2,CAST['old']['col'],RO,0,1.45)
    # small sorrows leak out and he does not leave them behind
    for i in range(4): z=((u-.6-i*.85)/1.7); 0<z<1 and sorrow(c,(1,0,2,3)[i],hx_-150-40*z,hy-30-250*z+60*math.sin(z*5),.95,min(1,4*z,3*(1-z)),u+i)
    c.restore(); c.identity_matrix(); pill(c,'The last minutes of 2026',ez((u-.2)*4),210,76)
def stone(c,x,y): rr(c,x-120,y-92,240,104,40); out(c,'5E6A92',9); rr(c,x-90,y-80,120,22,11); fill(c,'FFFFFF',.16)
def e2(c,u,d):
    cam(c,u,d,1.12,1.2,600,1440); nycity(c,u+5,57); hill(c,u); stone(c,800,Y+16); q=u-1.35; tr=7*math.sin(u*34)*(u<3.4)
    man(c,'new',790+tr*.4,Y+10,S1*1.12,-1,112,.10,lf=(36,-8),rf=(64,-4),lh=(46,54),rh=(58,44),mood='worry' if u<3.6 else 'sad',look=(.3,-.4) if u>1.2 else (0,.6),t=u,rim=RN,body=plate('2027',-1,col='2E4A9A'),shadow=0)
    x=Lp(60,390,eout(u,1.25)); kn=ez((u-3.3)/.7); mv=u<1.1; man(c,'old',x,Y+40,S1,1,Lp(140,98,kn),.18+.12*kn,lh=(-30,100),rh=(Lp(70,118,kn),Lp(70,24,kn)),mood='tender' if u<3.6 else 'talk',look=(.8,.3),t=u,rim=RO,body=plate('2026'),**(stride(u,7,36) if mv else dict(lf=(Lp(-26,-74,kn),0),rf=(Lp(30,52,kn),0)))); sack(c,130,Y+30,1.25,-.08,0,u)
    c.identity_matrix(); bubble(c,'What if they don\'t like me?',560,705,(u-1.3) if u<3.45 else 0,130,68); bubble(c,'I was scared too, little one.',500,700,u-3.7,-170,66)
def e3(c,u,d):
    cam(c,u,d,1.1,1.16,540,1420); nycity(c,u+10,58); hill(c,u); op=u>1.5; sack(c,520,Y+50,1.5,.03*math.sin(u*24)*(1.1<u<1.6),op,u)
    if op:
        for i in range(9): z=((u-1.5-i*.32)/3.0); 0<z and sorrow(c,(0,2,1,4,3,0,1,2,4)[i],520+(120+190*min(1,z))*math.sin(i*2.4+z*2)*min(1,z*1.6),Y-250-640*ez(min(1,z*.9)),1.1+.15*math.sin(i),min(1,5*z,(4.4-z*1)),u+i)
    man(c,'old',210,Y+40,S1,1,140,.10,lh=(-30,96),rh=(116,30) if u<1.5 else (110,10),mood='brave' if u<1.5 else 'sad' if u<3.6 else 'talk',look=(.8,-.3) if op else (.8,.3),t=u,rim=RO,body=plate('2026')); man(c,'new',855,Y+36,S1*1.12,-1,146,.08,lh=(-20,96),rh=(80,-10) if u>1.7 else (92,46),mood='worry' if u<1.7 else 'shock' if u<3.4 else 'sad',look=(.3,-1) if op else (.4,.2),t=u,rim=RN,body=plate('2027',-1,col='2E4A9A'))
    c.identity_matrix(); pill(c,"Everyone's hard days",ez((u-1.9)*4)*(1-ez((u-3.7)*5)),210,82); bubble(c,'I am taking them with me.',540,330,u-3.9,-230,72)
def e4(c,u,d):
    cam(c,u,d,1.2,1.42,560,1340); nycity(c,u+16,59); hill(c,u); g=ez((u-.5)/.7); ps=ez((u-1.7)/1.0); sack(c,60,Y+40,1.3,-.1,0,u)
    rh=(Lp(24,124,ps),Lp(50,40,ps)); hx_,hy=reach('old',330,Y+40,S1,1,rh,100,.24); X,YY=hx_+34,hy-46; hold=u>2.6
    man(c,'old',330,Y+40,S1,1,100,.24,lf=(-74,0),rf=(52,0),lh=(Lp(20,116,ps),Lp(62,56,ps)),rh=rh,ha=(-.3,-.3),mood='peace' if u<1.6 else 'talk' if 1.9<u<4.4 else 'tender',look=(.8,.4),t=u,rim='FFE08A',body=plate('2026'))
    man(c,'new',765,Y+36,S1*1.12,-1,146,.06,lh=(Lp(-20,112,ez((u-2.2)/.5)),Lp(96,18,ez((u-2.2)/.5))),rh=(Lp(24,108,ez((u-2.2)/.5)),Lp(96,-2,ez((u-2.2)/.5))),ha=(-.4,-.4),mood='worry' if u<1 else 'shock' if u<2.7 else 'smile' if u<3.8 else 'joy',look=(.6,.4),t=u,rim='FFE9A8',body=plate('2027',-1,col='2E4A9A'))
    g>0 and orb(c,Lp(X,X+30,ez((u-2.7)/.5)),YY-14*math.sin(u*2.5),u,Lp(.3,1.05,g),g); c.identity_matrix(); bubble(c,'You carry this one: hope.',500,560,u-1.9,-130,72)
def e5(c,u,d):
    k=u/3.0; n=3-int(u); f=u-int(u); hit=u>3; c.save(); zm(c,1+.06*(1-ez(f*3))*(not hit),540,1000); sky(c,'151040','7A4590'); stars(c,u,80); hit and show(c,u-3.05,7,.2,9,250,1500,1.5); glow(c,540,1130,760,'FFE6A0',.5); shake(c,u-3,12)
    c.rectangle(170,560,740,1500); out(c,'40387A',14); c.move_to(110,590); c.line_to(540,150); c.line_to(970,590); c.close_path(); out(c,'5F3C80',14); [(rr(c,250+i*230,1560,120,300,60),out(c,'FFD777',9)) for i in range(3)]
    m=59+min(1,ez(cl((u-2.75)/.25))) if u>2.75 else 59+.0*k; clockface(c,540,1080,330,11 if not hit else 12,m if not hit else 0); c.restore()
    if not hit:
        z=back(f,.3); c.save(); c.translate(540,1080); c.scale(.4+.6*z,.4+.6*z); ell(c,0,0,175,175); fill(c,'1A1440',.86); text(c,str(n),250,0,-262,'FFD94A',1,900,ltr=True); c.restore()
    else: pill(c,'Happy New Year!',back(u-3.05,.3),250,112)
def e6(c,u,d):
    cam(c,u,d,1.0,1.08,540,1430); nycity(c,u+24,Lp(0,2,u/d),.95,1,12); show(c,u+.5,16,.36,5,260,760,1.0); hill(c,u,.05); k=ez((u-.15)/2.6); 
    # the old year lets the sorrows go: they rise and turn into fireworks and stars
    op=u>.7; sack(c,235,Y+52,1.35,0,op,u); cols=FWC
    for i in range(6):
        v=u-.8-i*.36; z=v/1.0; x=235+(i*137%520)*max(0,min(1,z)); y=Y-230-(620+90*(i%3))*ez(max(0,min(1,z)))
        if 0<z<1: sorrow(c,(0,1,2,3,4,0)[i],x,y,1.15*(1-.4*z),1,u+i)
        elif z>=1: firework(c,x,y,v-1.0,cols[(i*2)%6],.9,20,i+30)
    x=Lp(560,1240,ein(u-.7,3.2)) if u>.7 else 560; man(c,'old',420,Y+56,S1,1,150,.0,lh=(-104,-86) if op else (-40,80),rh=(104,-90) if 1.0<u<2.4 else (112,-56+22*math.sin(u*8)) if u>2.4 else (60,60),mood='joy' if u>.9 else 'smile',look=(.5,-.5),t=u,rim='FFD0A0',body=plate('2026'))
    r=u>.7; man(c,'new',x,Y+30+.05*(540-x),S1*1.12,1,146,.05+.2*r,lh=(-60,40),rh=(84,-46),mood='joy',t=u,rim='FFF0B0',body=plate('2027',1,col='2E4A9A'),**(stride(u,13,50) if r else {})); hx_,hy=reach('new',x,Y+30,S1*1.12,1,(84,-46),146,.05+.2*r); orb(c,hx_+6,hy-52,u,.85); c.identity_matrix()
def e7(c,u,d):
    z=ez((u-.35)/.9); c.save(); cam(c,1,1,1,Lp(1.12,1.75,z)*(1-.27*ez((u-6.2)/.8)),540,1235); nycity(c,u+30,Lp(2,4,u/d),.95,1,12); show(c,u+2.2,30,.42,8,240,820,.9); hill(c,u); wv_=u>4.4 and u<6.2
    man(c,'old',Lp(540,430,ez((u-6.2)/.8)),Y+50,S1,1,150,0,lh=(-52,104),rh=(Lp(50,100,ez((u-.6)/.4)),Lp(100,-14+10*math.sin(u*5),ez((u-.6)/.4)*(1-ez((u-3.0)/.4)))) if u<3.6 else (Lp(50,-8,ez((u-3.6)/.4)),Lp(100,66,ez((u-3.6)/.4))),ha=(1.5,-1.0 if u<3.2 else 2.9),mood='smile' if u<.8 else 'talk' if u<1.9 or 2.2<u<3.8 or 4.2<u<5.6 else 'tender' if u<6.4 else 'joy',look=(-1,0),tilt=.05*math.sin(u*1.8),t=u,rim='FFD0A0',body=plate('2026'))
    if u>6.1: k=back(u-6.1,.5); man(c,'new',745,Lp(2100,Y+66,k),S1*1.2,-1,150,-.02,lh=(-60,90),rh=(92,-80+18*math.sin(u*9)),mood='joy',t=u,rim='FFF0B0',body=plate('2027',-1,col='2E4A9A')); orb(c,870,Y-330+12*math.sin(u*3),u,.7,ez((u-6.4)/.4))
    c.restore(); bubble(c,'Hey, you.',540,560,(u-.9) if u<2.1 else 0,20,104); bubble(c,'You made it through 2026.',540,560,(u-2.3) if u<4.2 else 0,20,74); bubble(c,'I am so proud of you.',540,560,(u-4.4) if u<6.1 else 0,20,84); u>6.5 and moral(c,u-6.5,'Leave the pain behind.','Carry the hope on.')
SH=[(4.6,e1),(5.6,e2),(5.4,e3),(5.0,e4),(4.3,e5),(5.0,e6),(10.6,e7)]
def bong(m,t,v=.2):
    x=np.arange(int(3.2*SR))/SR; m.add(t,v*np.minimum(1,x/.004)*sum(a*np.sin(2*np.pi*f*x)*np.exp(-d_*x) for f,a,d_ in((196,1,1.1),(392.8,.6,1.6),(466,.45,2),(588,.35,2.5),(785,.25,3.2),(1180,.12,5))))
def boom(m,t,v=.2): m.rise(t-.6,.6,500,1500,.025); m.noise(t,.7,40,420,v); m.noise(t+.12,1.1,2500,8000,v*.16,17)
def audio(T,s):
    m=Fx(T); m.noise(0,s[4],120,520,.03,.25); A=[CH_('A2 E3 C4 E4'),CH_('F2 C3 A3 C4'),CH_('C3 G3 E4 G4'),CH_('G2 D3 B3 D4')]; B=[CH_('C3 G3 E4 G4'),CH_('G2 D3 B3 D4'),CH_('A2 E3 C4 E4'),CH_('F2 C3 A3 C4')]
    play(m,lambda m,t,f,v:m.piano(t,f,v,2.6),.1,s[4]-.2,A,.40,(0,1,2,3,2,1),.10,6); [strings(m,.1+i*2.4,f,2.6,.045) for i,f in enumerate(CH_('A3 F3 C4 G3 A3 F3 C4 G3')) if .1+i*2.4<s[4]-1]
    [m.step(.2+i*.43) for i in range(10)]; [m.step(s[1]+.1+i*.22) for i in range(5)]; [m.pop(q,300,.10) for q in(.7,1.5,2.3,3.2)]
    m.pop(s[1]+1.35,620,.13); m.pop(s[1]+3.75,240,.15); m.noise(s[2]+1.2,.4,300,3000,.07); [m.pop(s[2]+1.5+i*.32,360+50*(i%4),.08) for i in range(9)]; m.pop(s[2]+3.95,240,.15); m.chime(s[3]+.6); m.pad(s[3]+.5,s[4]+.3,[130.8,196,329.6],.035); m.pop(s[3]+1.95,240,.12); m.chime(s[3]+2.75)
    for i in range(3): m.thud(s[4]+i); m.pluck(s[4]+i,N_('C5'),.25); m.rise(s[4]+i+.5,.4,300+120*i,500+160*i,.03)
    t0=s[4]+3; [bong(m,t0+i*1.25,.20-.012*i) for i in range(5)]; [boom(m,t0+.15+i*.44,.13 if i<13 else .055) for i in range(38) if t0+.15+i*.44<T-1.5]
    m.noise(t0,5,400,2600,.045,5); m.laugh(t0+.4,7,420,.09); m.laugh(t0+.9,7,250,.08); m.laugh(s[5]+1.4,6,520,.08)
    play(m,lambda m,t,f,v:m.piano(t,f,v,2.2),t0+.05,T-1.4,B,.24,(0,1,2,3,2,1,2,3),.105,8); t=t0+.05; M=[('E5',2),('G5',2),('C6',3),('B5',1),('D5',2),('G5',2),('B5',3),('A5',1),('C5',2),('E5',2),('A5',3),('G5',1),('A5',2),('G5',2),('F5',2),('E5',2)]
    while t<T-1.6:
        for n,l in M:
            if t<T-1.6: bell(m,t,N_(n),.045); strings(m,t,N_(n)/2,l*.24+.12,.04)
            t+=l*.24
    m.pad(t0,T,[130.8,196,261.6],.03); [m.pop(s[6]+q,240,.13) for q in(.95,2.35,4.45)]; m.chime(s[6]+6.2); m.laugh(s[6]+6.4,6,480,.10); bong(m,T-2.2,.10); return m.out()
if __name__=='__main__': main(SH,audio,'cine-newyear.mp4')
