from stick import *; from stick import _env
S=.92; BT=60/132
def dance(c,who,x,y,u,s=S,o=0,st=0,mood='laugh',amp=1):
    """st: 0 step-side with arms up, 1 hands on hips bounce, 2 twist; one bounce per beat"""
    p=u/BT*math.pi/1+o; b=abs(math.sin(p/1)); q=math.sin(p); f=1 if math.sin(p/4+o)>-.0 or st==1 else -1
    if st==0: k=dict(lh=(-118,-84+30*q),rh=(118,-84-30*q),lean=.10*q)
    elif st==1: k=dict(lh=(-72,96),rh=(72,96),lean=.12*q)
    else: k=dict(lh=(-100*q-20,40-50*q),rh=(100*q+20,40+50*q),lean=.06*q)
    fig(c,who,x+22*q*amp,y-26*b*amp,s,f,205-10*(1-b),lf=(-44-10*q,-26*max(0,q)),rf=(44-10*q,-26*max(0,-q)),tilt=-.12*q,mood=mood,t=u+o,look=.2,**k)
def passer(c,who,u,t0,d,x0,x1,y,mood='calm',ph=0,s=S):
    q=(u-t0)/d
    if 0<q<1: x=L(x0,x1,q); fig(c,who,x,y,s,1 if x1>x0 else -1,lh=(-60,90),rh=(84,30) if ph else (60,90),lean=.16,tilt=.12*ph,mood=mood,t=u,look=.5,hold=(lambda c:phone(c)) if ph else (lambda c:(rr(c,-44,0,88,64,10),out(c,'8A5A38',6),bar(c,-14,-4,14,-4,6,'5A3320'))) if who=='vic' else None,**gait(x-x0,s))
def d1(c,u,d):
    c.save(); zm(c,L(1.08,1.18,ez(u/d)),470,1640); metro(c,u,0); passer(c,'theo',u,.2,2.0,1200,-150,GY-60,'calm',1); passer(c,'iris',u,1.9,2.2,-150,1250,GY-64,'calm',1)
    violincase(c,720,GY+90,.85,1); fiddler(c,'jun',430,GY+10,S,u,1,'kind' if u<2.8 else 'sad'); notes(c,560,1120,u,3,260,('B9C6D8','D5DEEA'))
    passer(c,'vic',u,.5,2.1,-200,1300,GY+150,'angry'); passer(c,'lena',u,2.3,2.0,1280,-200,GY+150,'calm',1); c.restore()
    pill(c,'Nobody stopped.',ez((u-1.6)*4),180,90); bubble(c,'Late! Late!',max(210,min(870,-160+1500*(u-.5)/2.1)),860,(u-.95) if u<2.1 else 0,20,68)
def d2(c,u,d):
    sn=u-1.15; hit=sn>0; low=ez((u-2.5)/.6); c.save(); zm(c,L(1.45,1.52,ez(u/d)),520,1330); shake(c,sn,7); metro(c,u+5,0); violincase(c,760,GY+90,.85,1)
    fiddler(c,'jun',430,GY+10,S,u,1 if not hit else 0,'calm' if not hit else 'shock' if sn<1.1 else 'sad',4 if not hit else 3,sn if hit else None,low=low,hipd=8*low)
    if 0<sn<.5: k=eout(sn,.4); [(c.move_to(560+60*k*math.cos(a),1165+60*k*math.sin(a)),c.line_to(560+(60+70*k)*math.cos(a),1165+(60+70*k)*math.sin(a)),stroke(c,'FFF3B8',9*(1-k)+1)) for a in[i*math.pi/4 for i in range(8)]]
    c.restore(); bubble(c,'PING!',700,640,sn if sn<1.2 else 0,-90,100); bubble(c,'Nobody was listening...',540,600,u-3.0,-30,66)
def mop(u,sw=1): return lambda c:(c.rotate(.12+.2*sw*math.sin(u*6)),broom(c))
def d3(c,u,d):
    c.save(); zm(c,L(1.1,1.2,ez((u-1)/2.5)),560,1640); metro(c,u+10,.0+.15*ez((u-2)/2)); violincase(c,560,GY+110,.8,1); x,w=go(1090,800,u-.35,1.1,S); cl_=ez((u-1.6)/.25)*(1-ez((u-3.0)/.2))
    turn=u>1.7; low=1-ez((u-4.3)/.45); fiddler(c,'jun',300,GY+10,S,u,0,'sad' if u<1.9 else 'shock' if u<2.7 else 'sad' if u<4.0 else 'kind',3,9,low=low,face=1 if turn else 1)
    p=abs(math.sin(u*11))
    fig(c,'rosa',x,GY+20,S,-1,lh=(L(70,96,cl_),L(60,24,cl_)),rh=(L(96,96+26*p,cl_),L(40,20-22*p,cl_)),lean=.06,mood='smile' if u<3.4 else 'kind' if u<4.2 else 'laugh',t=u,look=.35,hold=mop(u,.4) if cl_<.05 else None,**(w if .35<u<1.4 else {}))
    if cl_>.05: c.save(); c.translate(960,GY-190); c.rotate(.16); broom(c); c.restore()
    c.restore(); bubble(c,'I was. Please, play!',640,770,(u-1.55) if u<3.0 else 0,130,70); bubble(c,'It is broken.',330,770,(u-3.05) if u<4.15 else 0,-20,70); bubble(c,'3 strings are enough!',620,770,u-4.2,150,66)
def d4(c,u,d):
    w=.15+.45*ez(u/4); c.save(); zm(c,L(1.12,1.08,ez(u/3)),540,1640); metro(c,u+16,w)
    # two people at the back slow down and look
    a,wa=go(1240,920,u-1.6,1.5,.8); b,wb=go(-160,110,u-2.4,1.3,.8); fig(c,'theo',a,GY-70,.8,-1,mood='smile' if u<3.2 else 'shock',t=u,look=.4,**(wa if 1.6<u<3.1 else {})); fig(c,'iris',b,GY-70,.8,1,mood='smile' if u<3.8 else 'shock',t=u,look=.4,**(wb if 2.4<u<3.7 else {}))
    violincase(c,470,GY+150,.8,1); fiddler(c,'jun',290,GY+20,S,u,1.1,'calm' if u<1.6 else 'smile',3,9,lean=.05*math.sin(u/BT*math.pi/1)); notes(c,430,1130,u,8,620)
    st=u>.9; X=720+70*math.sin(max(0,u-.9)*1.7); tw=math.cos(max(0,u-.9)*math.pi/BT/2); q=math.sin(u/BT*math.pi); f=1 if tw>=0 else -1
    j=abs(q)*26*st; fig(c,'rosa',X,GY+60-j,S,(-1 if not st else f),lh=(L(-50,-120,ez((u-.9)/.3)),L(100,-70+20*q,ez((u-.9)/.3))),rh=(94,30+10*q*st),lf=(-40,-30*max(0,q)*st),rf=(40,-30*max(0,-q)*st),lean=.10*q*st,tilt=-.12*q*st,mood='smile' if u<1.2 else 'laugh',t=u,look=.3,hold=mop(u,.7*st)); c.restore()
    pill(c,'One person danced.',ez((u-1.5)*4),180,86)
def d5(c,u,d):
    w=.6+.2*ez(u/3); c.save(); zm(c,1.1,540,1640); metro(c,u+22,w); fiddler(c,'jun',150,GY-50,.82,u,1.2,'laugh',3,9,lean=.05*math.sin(u*7)); notes(c,300,1130,u+3,9,760)
    # Momo pulls Lena, then both dance; Vic taps his foot and lets go of his bag
    pl=u<1.5; tg=.10*abs(math.sin(u*9))*pl
    if pl: fig(c,'momo',520+20*ez(u)-14*abs(math.sin(u*9)),GY+70,1,-1,lh=(-110,-40),rh=(100,-10),lean=.22,mood='laugh',t=u,look=.4,lf=(-50,0),rf=(56,0)); fig(c,'lena',690-16*abs(math.sin(u*9)),GY+50,S,-1,lh=(-40,100),rh=(118,70),lean=.05+tg,mood='shock' if u<1.0 else 'smile',t=u,look=.4)
    else: dance(c,'momo',470,GY+90,u,1,0,0); dance(c,'lena',655,GY+40,u,S,1.57,2,'smile' if u<2.4 else 'laugh')
    dr=u>2.7; tp=max(0,math.sin(u/BT*math.pi*1))*22*(u>1.2)*(not dr); dr2=eout(u-2.7,.3)
    if not dr: fig(c,'vic',885,GY+110,S,-1,rf=(40,-tp),lh=(-50,100),rh=(50,110),mood='angry' if u<1.3 else 'calm' if u<2.1 else 'smile',t=u,look=.4,hold=lambda c:(rr(c,-44,0,88,64,10),out(c,'8A5A38',6),bar(c,-14,-4,14,-4,6,'5A3320')))
    else: c.save(); c.translate(985,GY+96); c.rotate(.2); rr(c,-44,-66+0,88,64,10); out(c,'8A5A38',6); c.restore(); dance(c,'vic',860,GY+110,u,S,.6,0); puff(c,985,GY+100,u-2.95,5,'D5DEEA')
    c.restore(); pill(c,'Then two. Then three.',ez((u-1.6)*4),180,82)
def crowd(c,u,f=1):
    dance(c,'theo',900,GY-50,u,.82,.4,0); dance(c,'iris',640,GY-60,u,.82,2.1,2); dance(c,'vic',330,GY-40,u,.82,1.2,1)
    violincase(c,540,GY+215,.72,26)
    dance(c,'lena',905,GY+90,u,S,1.57,0); q=math.sin(u/BT*math.pi); dance(c,'momo',735,GY+150,u,1,0,0)
    fiddler(c,'jun',200,GY+90-10*abs(q),S,u,1.25,'laugh',3,9,lean=.06*q); fig(c,'rosa',500,GY+110-26*abs(q),S,1 if math.cos(u*math.pi/BT/2)>=0 else -1,lh=(-120,-70+20*q),rh=(94,30+10*q),lf=(-40,-30*max(0,q)),rf=(40,-30*max(0,-q)),lean=.1*q,tilt=-.12*q,mood='laugh',t=u,look=.3,hold=mop(u,.7))
TP=[(120,'student','smile'),(430,'adam','laugh'),(700,'nora','laugh'),(1000,'hamid','laugh'),(1300,'salma','laugh')]
def d6(c,u,d):
    c.save(); zm(c,L(1.2,1.04,ez(u/2.2)),540,1600); metro(c,u+27,.85,L(1500,-200,eout(u-.7,2.2)) if u>.7 else None,TP); crowd(c,u); notes(c,520,1080,u+1,10,560); c.restore(); pill(c,'And the whole station!',ez((u-2.2)*4),180,82)
def d7(c,u,d):
    c.save(); zm(c,L(1.12,1.0,ez(u/2.4)),540,1700); metro(c,u+32,1,-200,TP,sg=1-ez((u-1.2)/.4)); crowd(c,u+d6_len); notes(c,520,1080,u+6,10,560); fall(c,u,('E2574C','F5C83A','3F8FC9','F7A8C0','6CC25F'),30,200,12); c.restore(); moral(c,u-1.5,'Be the first to smile.','Others will follow.') if u>1.5 else None
d6_len=4.6
SH=[(4.6,d1),(4.8,d2),(5.6,d3),(5.45,d4),(4.55,d5),(d6_len,d6),(6.6,d7)]
def violin(m,t,f,v,d=.5):
    x=_env(d+.12); D=d+.12; vb=np.minimum(1,np.maximum(0,x-.12)/.2)*.006*np.sin(2*np.pi*5.8*x); ph=2*np.pi*f*(x+vb/ (2*np.pi)*1); e=np.minimum(1,x/.05)*np.minimum(1,(D-x)/.12)
    y=sum(np.sin(n*ph+n*.6*vb*40)/n*(1.3 if n in(2,3,5) else 1)*np.exp(-n*f/5200) for n in range(1,12)); m.add(t,v*e*y)
def acc(m,t,f,v): x=_env(.2); m.add(t,v*np.minimum(1,x/.015)*np.minimum(1,(.2-x)/.07)*sum(np.sin(2*np.pi*f*n*x*(1+.002*n))/n for n in(1,2,3,4,5)))
def clap(m,t,v=.12): [m.noise(t+q,.05,900,5000,v) for q in(0,.012,.022)]
def bass(m,t,f,v): x=_env(.4); m.add(t,v*np.minimum(1,x/.006)*np.exp(-6*x)*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)))
def mel(m,t0,end,seq,b,v):
    t=t0; i=0
    while t<end-.2: n,l=seq[i%len(seq)]; n!='-' and violin(m,t,N_(n),v,min(l*b,end-t)*.95); t+=l*b; i+=1
SAD=[('A4',2),('C5',1),('E5',2),('D5',1),('C5',2),('B4',1),('A4',3)]
JOY=[('A4',1),('C#5',1),('E5',1),('A5',2),('G#5',1),('F#5',1),('E5',1),('D5',1),('C#5',2),('E5',1),('D5',1),('B4',1),('D5',1),('F#5',2),('E5',1),('D5',1),('C#5',1),('B4',1),('A4',3)]
def audio(T,s):
    m=Fx(T); b3=.34
    m.noise(0,s[2],80,500,.05,.4); m.noise(s[2],T-s[2]-.3,80,400,.03,.4); mel(m,.1,s[1]+1.12,SAD,.36,.075)
    [m.step(.2+i*.17) for i in range(24)]; [m.step(.3+i*.21) for i in range(18)]; m.pop(.95,260,.15)
    q=s[1]+1.15; bell(m,q,2637,.16); m.pluck(q,1318,.3); m.rise(q,.35,1800,300,.09); m.pop(s[1]+3,250,.14); m.pad(s[1]+1.6,s[2]+2,[110,164.8,261.6],.035)
    play(m,keys,s[1]+2.4,s[3]-1.0,[CH_('A3 C4 E4'),CH_('F3 A3 C4'),CH_('D3 F3 A3'),CH_('E3 G#3 B3')],.42,(0,1,2,1),.09,4); [m.step(s[2]+.4+i*.25) for i in range(5)]; [clap(m,s[2]+1.7+i*.285,.10) for i in range(5)]; m.pop(s[2]+1.55,420,.15); m.pop(s[2]+3.05,260,.15); m.pop(s[2]+4.2,460,.16); m.chime(s[2]+4.35)
    A=[CH_('A2 E3 A3 C#4 E4'),CH_('A2 E3 A3 C#4 E4'),CH_('D3 A2 A3 D4 F#4'),CH_('E3 B2 G#3 B3 E4')]; t0=s[3]; bt=BT; g=(T-.9-t0)
    # waltz: three quick notes to a bar, the bar = 1 dance beat x 1.5
    u=bt/1.0*.75; mel(m,t0+.05,T-1.3,JOY,u*.78,.07); t=t0+.05; i=0; bar_=3*u*.78
    while t<T-1.3:
        c_=A[(i//2)%4]; lv=min(1,.45+.13*(t-t0)/2.2); bass(m,t,c_[i%2],.2*lv)
        if t>t0+2.2:
            for j in(1,2): [acc(m,t+j*bar_/3,f,.028*lv) for f in c_[2:]]
        if t>s[4]+.2: clap(m,t+bar_/3,.07*lv); clap(m,t+2*bar_/3,.05*lv)
        if t>s[5]: shaker(m,t,t+bar_-.01,bar_/6,.02)
        t+=bar_; i+=1
    if 1: violin(m,T-1.25,N_('A5'),.07,.9); [acc(m,T-1.25,f,.03) for f in A[0][2:]]; bass(m,T-1.25,110,.22)
    m.pop(s[3]+1.0,520,.14); m.laugh(s[3]+1.6,6,360,.12); m.laugh(s[4]+.3,7,470,.13); m.thud(s[4]+2.95); m.pop(s[4]+2.95,200,.18); m.laugh(s[4]+3.1,6,200,.14)
    m.noise(s[5]+.5,2.3,120,1600,.10); m.rise(s[5]+1.6,1.0,900,500,.03); m.chime(s[5]+3.0); m.laugh(s[5]+3,7,300,.11); [clap(m,s[6]+q_*.11+.03*(q_%3),.055) for q_ in range(28)]; m.laugh(s[6]+.6,7,420,.12); m.laugh(s[6]+.8,7,220,.12); m.chime(s[6]+1.7); return m.out()
if __name__=='__main__': main(SH,audio,'stick-violin.mp4')
