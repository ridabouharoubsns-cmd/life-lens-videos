from stick import *; import sys
L=lambda a,b,k:a+(b-a)*k
def day(c,t,g='8CC261',far='A9D27E'): sky(c,'6EC3EA','E4F5EC'); sun(c,860,300,82,t); cloud(c,(t*14)%1300-100,360,1); cloud(c,(t*9+600)%1300-100,520,.7); houses(c); land(c,g,far,'6FA54A'); grass(c,'5E9A42',t); butterfly(c,250,1010,t,'F2A0C0'); butterfly(c,820,930,t+2,'FFE07A')
def a1(c,u,d):
    c.save(); c.translate(540,1300); z=1.12-.1*ez(u/2); c.scale(z,z); c.translate(-540,-1300); day(c,u); g=ez((u-1.1)/.5); sprout(c,560,GY,.05+.75*g) if g>0 else None
    c.save(); ell(c,560,GY+4,62,17); fill(c,'7A4E30'); c.restore(); q=ez((u-1.7)/.5)
    dig=22*math.sin(u*14)*(u<1)
    if u<1.7: fig(c,'nabil',330,GY,1.05,1,128,(-70,0),(60,0),(110,90),(150,120+dig),.55,.1,'smile',u)
    else: fig(c,'nabil',320,GY,1.05,1,L(128,200,q),(-60,0),(50,0),(-20,120),(92,L(110,30,q)),L(.55,.12,q),.05,'smile',u,0,can(q)); 
    if u>2.1: drops(c,560,GY-262,u)
    if g>.3: c.set_source_rgba(1,1,1,1)
    c.restore()
def a2(c,u,d):
    day(c,u+4); sprout(c,430,GY,.8); fig(c,'nabil',215,GY,1,1,200,(-50,0),(50,0),(-20,120),(88,40),.1,0,'smile' if u<1.6 else 'sad',u,0,can(1)); 
    if u<1.6: drops(c,440,GY-255,u,8)
    x=L(1250,790,ez(u/1.4)); w=walk(u) if u<1.4 else {}
    lh=u>1.5; b=10*math.sin(u*22)*lh
    fig(c,'zaki',x,GY+b*.5,1,-1,205,rh=(150,-8+b) if lh else (40,110),lh=(30,60) if lh else (-50,110),lean=-.12*lh,tilt=-.12*lh,mood='laugh' if lh else 'smile',t=u,**w)
def parasol(c,x,y,t,tear=0):
    c.set_source_rgb(*hx(INK)); c.set_line_width(16); c.move_to(x,y); c.line_to(x,y-470); c.stroke()
    n=6
    for i in range(n):
        a0,a1=math.pi+math.pi*i/n,math.pi+math.pi*(i+1)/n
        if tear and i in(1,2,4): continue
        c.move_to(x,y-600); c.line_to(x+250*math.cos(a0),y-440+130*(math.sin(a0)+0)*.5); c.line_to(x+250*math.cos(a1),y-440+130*math.sin(a1)*.5); c.close_path(); out(c,('E2574C','FFF3D6')[i%2],7)
def a3(c,u,d):
    n=min(3,int(u/1.6)); k=(u-1.6*n)/1.6; an=math.pi*(1-min(1,k)); dark=max(0,1-1.9*math.sin(math.pi*min(1,k)))
    sk=(('6EC3EA','FBE9F0'),('3FB2EE','DFF6F2'),('E8A45C','FBE3BC'),('5B7288','A9BAC6'))[n]; gr=(('8CC261','B4DA8A','5E9A42'),('7CBF55','A9D27E','4F9138'),('C9A350','DDBB74','A5762E'),('6E9468','8FAE92','547A50'))[n]
    sky(c,*sk); 
    if n<3: sun(c,540+470*math.cos(an),960-640*math.sin(an),74,u)
    else: [cloud(c,(x+u*30)%1300-100,y,z,'8C9DAC') for x,y,z in((100,330,1.7),(520,260,2),(980,360,1.7),(320,470,1.3),(800,500,1.3))]
    if n<3: cloud(c,(u*40+200)%1300-100,430,.9)
    houses(c); land(c,gr[0],gr[1],'6FA54A'); grass(c,gr[2],u,n<2); g=min(1,u/d)
    if g<.22: sprout(c,430,GY,.8+3*g)
    else: tree(c,430,GY,.17+.36*ez((g-.22)/.7),u,0,'o' if n==2 else 'g',n in(1,3))
    fig(c,'nabil',200,GY,.95,1,200,(-50,0),(50,0),(-20,120),(88,30),.1,0,'smile',u,0,can(1) if n<3 else None); 
    if n<3: drops(c,420,GY-245,u,7)
    parasol(c,800,GY+30,u); rr(c,660,GY-70,270,34,12); out(c,'8A5A38',7)
    fig(c,'zaki',800,GY-6,.92,-1,86,(120,0),(170,0),(-70,60),(70,-8),-.35,0,'laugh' if n%2 else 'calm',u,0,glass)
    if n==0: fall(c,u,('FFC4DA','FFFFFF'),18,110,10)
    if n==2: fall(c,u,('D9772E','EDA03C','B5562A'),34,190,17)
    if n==3: rain(c,u)
    if dark>0: c.set_source_rgba(.05,.07,.25,.6*dark); c.paint()
    c.identity_matrix(); al=ez(k*6)*(1-ez((k-.85)*7)) if n<3 else ez(k*6); rr(c,330,176,420,140,50); c.set_source_rgba(.06,.09,.12,.72*al); c.fill(); text(c,('Spring','Summer','Autumn','Winter')[n],88,540,168,'FFFFFF',al,900,ltr=True)
def hot(c,t): sky(c,'F08A3C','FBD98A'); sun(c,560,330,190,t,'FFE05A'); hills(c,'E5B377'); land(c,'D9995A','E5B377','B87538'); cracks(c,.8); fall(c,t,('E9C48A','C98A4B'),16,30,6)
def haze(c,t):
    for i in range(5): y=1230+i*36; c.move_to(-20,y); [c.line_to(x,y+9*math.sin(x*.02+t*5+i)) for x in range(-20,1120,30)]; c.set_source_rgba(1,.95,.75,.2); c.set_line_width(9); c.stroke()
def a4(c,u,d):
    hot(c,u); haze(c,u); te=u>1.2; parasol(c,560,GY+20,u,te)
    if te:
        for i in range(4): z=u-1.2; c.save(); c.translate(560+(i-1.5)*150*z,GY-480+240*z*z-120*z); c.rotate(z*4+i); c.move_to(0,-50); c.line_to(45,40); c.line_to(-45,40); c.close_path(); out(c,('E2574C','FFF3D6')[i%2],6); c.restore()
    c.save(); s=1+.02*math.sin(u*40)*(1.2<u<1.7); c.translate(540,1300); c.scale(s,s); c.translate(-540,-1300)
    fig(c,'zaki',560,GY,1.05,1,185,(-44,0),(44,0),(-24,150),(40,150 if u<2.2 else 20),.3,.12,'hot',u); c.restore()
def a5(c,u,d):
    k=ez(u/d); c.save(); c.translate(-260*k,0); sky2=0; c.save(); c.translate(260*k,0); hot(c,u); c.restore(); haze(c,u)
    ell(c,930,GY+8,430,60); fill(c,'5E9A42'); tree(c,960,GY,1.0,u)
    fig(c,'nabil',900,GY+20,.92,-1,70,(110,0),(160,0),(-60,60),(66,0),-.18,0,'calm',u,0,glass)
    fig(c,'zaki',L(60,520,ez(u/(d-.6))),GY+30,.95,1,180,lean=.34,tilt=.12,mood='hot' if u<d-1 else 'shame',t=u,lh=(10,150),rh=(40,150),**(walk(u,6) if u<d-.6 else {})); c.restore()
def shade(c,u):
    hot(c,u); ell(c,560,GY+20,640,110); fill(c,'5E9A42'); grass(c,'4C8A38',u,0); tree(c,560,GY-10,1.25,u); 
def a6(c,u,d):
    shade(c,u); g=u>1.3; s=ez((u-2.3)/.7)
    fig(c,'nabil',330,GY+60,1.05,1,80,(100,0),(150,0),(-60,70),(L(70,140,ez((u-1.1)/.4)),L(0,-20,ez((u-1.1)/.4))),0,0,'kind',u,.3,None if s>.1 else (glass if g else None))
    fig(c,'zaki',L(930,770,s),GY+60,1.05,-1,L(190,80,s),(L(-34,100,s),0),(L(34,150,s),0),(-40,120),(L(40,80,s),L(140,-4,s)),L(.2,0,s),L(.18,0,s),'shame' if s<.4 else 'kind',u,0,glass if s>.1 else None)
def a7(c,u,d):
    day(c,u+9); tree(c,880,GY-40,.78,u); g=ez((u-.7)/.5); ell(c,470,GY+4,60,16); fill(c,'7A4E30'); sprout(c,470,GY,.05+.75*g)
    q=ez((u-1.2)/.5); fig(c,'zaki',690,GY,1,-1,L(128,200,q),(-60,0),(50,0),(110,L(90,40,q)),(120,L(120,60,q)),L(.55,.1,q),.05,'kind',u)
    fig(c,'nabil',215,GY,1,1,200,(-50,0),(50,0),(-20,120),(94,30),.1,0,'kind',u,0,can(1)); drops(c,450,GY-255,u,8)
    c.identity_matrix(); a=ez((u-1.9)/.5); rr(c,60,230,960,330,46); c.set_source_rgba(.06,.09,.12,.78*a); c.fill(); text(c,'What you plant today',80,540,265,'FFF3D6',a,900,ltr=True); text(c,'shades you tomorrow',80,540,385,'FFD24A',ez((u-2.5)/.5),900,ltr=True); text(c,'Life Lens',56,540,590,'FFFFFF',ez((u-3)/.5),800,ltr=True)
def zm(f,k=1.2,cx=540):
    def g(c,u,d): c.translate(cx,1640); c.scale(k,k); c.translate(-cx,-1640); f(c,u,d)
    return g
SH=[(5,zm(a1,1.22,450)),(4.6,zm(a2,1.2)),(6.4,zm(a3,1.16,520)),(4.2,zm(a4,1.35)),(4.8,zm(a5,1.12)),(5,a6),(6.4,zm(a7,1.18))]
def audio(T,s):
    m=Fx(T); C4,D,E_,F_,G,A,B=261.6,293.7,329.6,349.2,392,440,493.9
    def tune(t,end,ch,b,v=.17):
        i=0
        while t<end-.2:
            q=ch[(i//8)%len(ch)]; m.pluck(t,q[(0,2,1,2,0,2,1,2)[i%8]]*(1 if i%8 else .5),v*(1.2 if i%4==0 else .8)); i+=1; t+=b
    maj=[(C4,E_,G),(G/2*1,B/2*1,D),(A/2,C4,E_),(F_/2,A/2,C4)]; mn=[(A/2,C4,E_),(D/2,F_/2,A/2)]
    tune(.1,s[3],maj,.25); m.pad(s[3],s[4]+1,[55,58.3,110],.05); tune(s[4]+.3,s[5],mn,.42,.15); tune(s[5]+.2,T-1,maj,.27,.18)
    for t in(.5,2.8,6.8,s[6]+.5,s[6]+2.4): m.bird(t)
    for i in range(5): m.step(.1+i*.22)
    m.pop(1.2,420); m.noise(2.1,2.8,1500,6500,.028,9)
    for i in range(4): m.step(s[1]+.15+i*.38)
    m.laugh(s[1]+1.55,8,290); m.laugh(s[1]+3.1,7,310)
    m.noise(s[2]+4.8,1.8,700,7500,.07)
    for i in range(4): m.pop(s[2]+i*1.6+.1,380+90*i,.2); m.rise(s[2]+i*1.6+.1,1,260,520+60*i,.045)
    m.laugh(s[2]+1.6,5,300,.12); m.noise(s[2],4.7,1500,6500,.014,9)
    m.noise(s[3],s[5]-s[3],3500,7000,.012,14); m.noise(s[3]+1.15,.5,300,4000,.2); m.thud(s[3]+1.2); m.rise(s[3]+1.3,.9,700,180,.09)
    for i in range(8): m.step(s[4]+.2+i*.52)
    m.noise(s[4],4.8,200,700,.03,.4); m.chime(s[5]+1.35); m.pop(s[5]+2.6,300); m.bird(s[5]+3.4); m.noise(s[5],5,300,900,.012,.5)
    m.pop(s[6]+.75,420); m.noise(s[6]+.3,4,1500,6500,.022,9); m.chime(s[6]+2.5); return m.out()
if sys.argv[1:]==['test']:
    st=[0]
    for d,_ in SH: st.append(st[-1]+d)
    hd(SH,None,'st.png',[.7,4,st[1]+2.4,st[2]+.8,st[2]+2.4,st[2]+4,st[2]+5.7,st[3]+2,st[4]+2.6,st[5]+1.7,st[5]+4,st[6]+4.5]); print(st[-1])
else: hd(SH,audio,'stick-tree.mp4')
