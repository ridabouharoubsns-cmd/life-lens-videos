"""Fast way to write a long video (added 1 January 2027): shots, acting by keyframes, captions, music by chapters, render on all cores.
from kit import *        # brings stick.py, tube.py, ink.py and clean.py
F=Film('name.mp4')
@F.shot(4.5,z=(1,1.1),at=(540,1300),cap=[('Text on top',.2,3)],say=[('Hello!',300,800,.5,2.5,40)])   # say: text,x,y,from,to,tail dx
def _(c,u,d): room(c); act(c,'fig','sam',u,[(0,100),(1.5,400)],1600,pose=[(0,'stand'),(2,'wave')],mood=[(0,'smile'),(2,'laugh')])
F.music=lambda T,s: ...   returns Song.out()
F.go()     # python3 stNN.py test out.png 1 5 9 | python3 stNN.py check | python3 stNN.py"""
import stick,tube,ink
from stick import *
from tube import *
from ink import *
from ink import _hand
ihand=_hand
import stick as ST, tube as TU, ink as IK
from clean import Song
import sys,os,subprocess,multiprocessing as mp
_osc=C.Context.scale
def _safe(s,x,y=None): y=x if y is None else y; _osc(s,x if abs(x)>1e-3 else 1e-3,y if abs(y)>1e-3 else 1e-3)
C.Context.scale=_safe   # a pop-in that starts at size 0 must not break cairo
shand=ST.hand; mix=ST.mix
def at(u,tl,df=None):
    """value of a step timeline [(t,v),...] at time u (a plain value is returned as it is)"""
    if not isinstance(tl,list): return tl
    v=tl[0][1]
    for t,x in tl:
        if u>=t: v=x
    return v
def num_(u,tl,dur=.35):
    """number or tuple timeline, eased over dur after each key"""
    if not isinstance(tl,list): return tl
    v=tl[0][1]
    for t,x in tl[1:]:
        k=ez((u-t)/dur); v=tuple(L(a,b,k) for a,b in zip(v,x)) if isinstance(x,tuple) else L(v,x,k)
    return v
POSE=dict(stand=((-50,120),(50,120)),hold=((40,92),(100,50)),point=((-50,120),(155,-24)),up=((-108,-96),(108,-96)),wave=((-50,120),(118,-84)),hips=((-70,74),(70,74)),phone=((-40,112),(104,24)),carry=((92,58),(116,58)),
  push=((122,16),(146,26)),shrug=((-118,14),(118,14)),reach=((-44,112),(146,34)),head=((-88,-62),(88,-62)),give=((70,70),(146,30)),hug=((112,36),(120,74)),work=((60,92),(104,84)),low=((70,140),(110,136)),knees=((30,120),(64,112)),
  chin=((40,70),(56,-18)),heart_=((40,40),(54,34)),run=((-90,40),(90,20)),pull=((116,50),(140,56)),stop=((-50,110),(140,-50)),cheer=((-60,90),(112,-110)),clap=((80,10),(96,6)),sleep=((20,110),(44,110)),table=((70,56),(104,52)),look=((-50,118),(84,-58)))
def pose_(u,p,dur=.32):
    if isinstance(p,str): return POSE[p]
    if isinstance(p,tuple): return p
    g=lambda q:POSE[q] if isinstance(q,str) else q
    a,b=g(p[0][1])
    for t,x in p[1:]: x,y=g(x); k=cl((u-t)/dur); k=ez(k) if k>=1 or k<=0 else back(k,1,.9); a=(L(a[0],x[0],k),L(a[1],x[1],k)); b=(L(b[0],y[0],k),L(b[1],y[1],k))
    return a,b
def path(u,X):
    """[(t,x),...] -> x, distance walked, amount of stepping 0..1, direction"""
    if not isinstance(X,list): return X,0,0,0
    x=X[0][1]; dist=0; amp=0; dr=0
    for (t0,a),(t1,b) in zip(X,X[1:]):
        if u<t0: break
        if b!=a: dr=1 if b>a else -1
        k=cl((u-t0)/(t1-t0)); x=L(a,b,k); dist+=abs(b-a)*k
        if u<t1 and a!=b: amp=ez((u-t0)/.16)*ez((t1-u)/.22)
    return x,dist,amp,dr
INKM=dict(smile=dict(smile=.7),laugh=dict(smile=1,mouth=.5),joy=dict(smile=1,mouth=.45),sad=dict(brow=1,smile=-.3,eye=.7),cry=dict(brow=1,smile=-.3,eye=.5,tear=.7),shock=dict(brow=.6,mouth=.9,eye=1.1),calm=dict(smile=.2,eye=.85),angry=dict(brow=-1,mouth=.4),sleep=dict(eye=0),kind=dict(smile=.8,eye=.7),tender=dict(smile=.8,eye=.4),worry=dict(brow=.9,eye=1),brave=dict(brow=-.6),strain=dict(brow=-.5,eye=.3,mouth=.3),peace=dict(eye=0,smile=.6),talk=dict(mouth=.5,smile=.2))
MANM=dict(laugh='joy',kind='tender',calm='peace',angry='strain',hot='worry',shame='sad')
FIGM=dict(joy='laugh',cry='sad',tender='kind',worry='sad',brave='smile',strain='angry',peace='calm',sleep='calm',talk='laugh')
def act(c,kind,who,u,x,y,s=1,face=None,pose='stand',mood='smile',look=0,lean=0,tilt=0,sit=0,run=0,hip=None,t=None,**k):
    """kind fig (classic) | man (cinematic) | human (painted). x, face, pose, mood, look, lean, tilt, sit: value or timeline [(t,v),...]. Walks by itself when x changes."""
    X,dist,amp,dr=path(u,x); f=at(u,face) if face is not None else (dr or 1); lh,rh=pose_(u,pose); m=at(u,mood); ln=num_(u,lean)+(.10+.10*run)*amp; tl=num_(u,tilt); lk=num_(u,look); st=num_(u,sit); t=u if t is None else t
    sz=(P if kind=='fig' else CAST if kind=='man' else WHO)[who].get('size',1); SS=s*(sz if kind!='human' else 1); stp=(46 if kind=='fig' else 44 if kind=='man' else 30)*(1+.35*run); p=dist/(stp*SS); g=lambda q:(stp*math.sin(q),-max(0,(28 if kind!='human' else 13)*(1+run)*math.cos(q)))
    base=dict(fig=(34,205,132),man=(26,150,98),human=(11,205,112))[kind]; a=g(p); b=g(p+math.pi); lf=(L(-base[0],a[0],amp),a[1]*amp); rf=(L(base[0],b[0],amp),b[1]*amp); hp=hip if hip is not None else base[1]
    if amp>.3 and isinstance(pose,str) and pose=='stand': w=.9*math.sin(p)*amp; lh=(-50*(1-amp)-50*w,120-10*abs(w)); rh=(50*(1-amp)+56*w,120-10*abs(w))
    if st>0: lf=(L(lf[0],70 if kind!='man' else 62,st),0); rf=(L(rf[0],112 if kind!='man' else 96,st),0); hp=L(hp,base[2],st)
    y_=y-5*abs(math.cos(p))*amp*s
    if kind=='fig': fig(c,who,X,y_,s,f,hip=hp,lf=k.pop('lf',lf),rf=k.pop('rf',rf),lh=lh,rh=rh,lean=ln,tilt=tl,mood=FIGM.get(m,m),t=t,look=lk,**k)
    elif kind=='man': q=.84; man(c,who,X,y_,s,f,hip=hp,lean=ln,lf=k.pop('lf',lf),rf=k.pop('rf',rf),lh=(lh[0]*q,lh[1]*q),rh=(rh[0]*q,rh[1]*q),mood=MANM.get(m,m),t=t,look=lk if isinstance(lk,tuple) else (lk,0),tilt=tl,**k)
    else:
        q=.80; kk=dict(INKM[m]); [kk.pop(z,None) for z in k]; z=on12(u); lw=(lh[0]*.45,lh[1]*1.05) if abs(lh[1]-120)<14 and not st else (lh[0]*q,lh[1]*q+12); rw=(rh[0]*.45,rh[1]*1.05) if abs(rh[1]-120)<14 and not st else (rh[0]*q,rh[1]*q+12)
        human(c,who,X,y_,s,on12(t),f,lf=k.pop('lf',lf),rf=k.pop('rf',rf),lh=lw,rh=rw,lean=ln,hip=hp,look=lk if isinstance(lk,tuple) else (lk,0),tilt=tl,**kk,**k)
    return X
def still(c,key,f,x0=-300,y0=-300,x1=1400,y1=2300):
    """draw a heavy background once and keep it as a picture"""
    def mk(): s=C.ImageSurface(C.FORMAT_ARGB32,x1-x0,y1-y0); k=C.Context(s); k.translate(-x0,-y0); f(k); return s
    put(c,once(('still',key),mk),x0,y0)
def tw(s,sz,w=900): return spr(s,sz,'FFFFFF',w,True)[1]
def fit(ls,sz,mx):
    while max(tw(l,sz) for l in ls)>mx: sz-=2
    return sz
def sub(c,s,u,t0,t1=99,y=176,sz=84,style='box'):
    """words on top of the picture; '|' makes a second line"""
    a=ez((u-t0)/.25)*(1-ez((u-t1)/.25)); ls=s.split('|')
    if a<=0: return
    sz=fit(ls,sz,930)
    if style=='ink':
        p=C.LinearGradient(0,y-215,0,y+430); p.add_color_stop_rgba(0,.05,.07,.12,.50*a); p.add_color_stop_rgba(.55,.05,.07,.12,.34*a); p.add_color_stop_rgba(1,.05,.07,.12,0); c.set_source(p); c.rectangle(0,0,1080,y+430); c.fill()
        for i,l in enumerate(ls): text(c,l,sz,543,y+4+1.4*sz*i,'0A0E16',.6*a,800,ltr=True); text(c,l,sz,540,y+1.4*sz*i,'F8F5EC',a,800,ltr=True)
        return
    w=max(tw(l,sz) for l in ls)+90; h=sz*(.36+1.24*len(ls)); rr(c,540-w/2,y,w,h,46); c.set_source_rgba(.06,.09,.12,.74*a); c.fill(); [text(c,l,sz,540,y-8+1.24*sz*i,'FFFFFF',a,900,ltr=True) for i,l in enumerate(ls)]
def bub(c,s,x,y,u,t0,t1=99,tx=0,sz=68,col='FFFFFF',ink='241A1E'):
    """speech bubble, x,y = middle; the tail points down to x+tx; '|' makes a new line"""
    k=back(u-t0,.32)*(1-ez((u-t1)/.18))
    if u<t0 or k<.04: return
    ls=s.split('|'); sz=fit(ls,sz,860); w=max(tw(l,sz) for l in ls)+80; h=sz*(.5+1.2*len(ls)); x0=max(36+w/2,min(1044-w/2,x)); tx+=x-x0; tx=max(-w/2+60,min(w/2-60,tx)); c.save(); c.translate(x0+tx,y+h/2+40); c.scale(k,k); c.translate(-x0-tx,-y-h/2-40)
    def sh(): r=min(46,h/2); l,t_=x0-w/2,y-h/2; c.new_sub_path(); c.arc(l+w-r,t_+r,r,-math.pi/2,0); c.arc(l+w-r,t_+h-r,r,0,math.pi/2); c.line_to(x0+tx+26,t_+h); c.line_to(x0+tx+(8 if tx>=0 else -8),t_+h+48); c.line_to(x0+tx-26,t_+h); c.arc(l+r,t_+h-r,r,math.pi/2,math.pi); c.arc(l+r,t_+r,r,math.pi,1.5*math.pi); c.close_path()
    sh(); c.set_source_rgb(*hx(col)); c.fill_preserve(); c.set_source_rgb(*hx(INK)); c.set_line_width(8); c.set_line_join(1); c.stroke(); [text(c,l,sz,x0,y-h/2+sz*(-.02+1.2*i),ink,1,900,ltr=True) for i,l in enumerate(ls)]; c.restore()
def endcard(c,u,l1,l2,style='box'):
    if style=='ink': p=C.LinearGradient(0,0,0,900); p.add_color_stop_rgba(0,.06,.06,.10,.55*ez(u)); p.add_color_stop_rgba(1,.06,.06,.10,0); c.set_source(p); c.paint(); endtext(c,u,l1,l2); return
    a=ez(u/.5); z=min(fit([l1],82,860),fit([l2],82,860)); rr(c,60,230,960,330,46); c.set_source_rgba(.06,.09,.12,.78*a); c.fill(); text(c,l1,z,540,265,'FFF3D6',a,900,ltr=True); text(c,l2,z,540,385,'FFD24A',ez((u-.7)/.5),900,ltr=True); b=ez((u-1.3)/.5); rr(c,390,584,300,96,44); c.set_source_rgba(.06,.09,.12,.5*b); c.fill(); text(c,'Life Lens',56,540,574,'FFFFFF',b,800,ltr=True)
class Film:
    def __init__(s,out,style='box'): s.out=out; s.style=style; s.SH=[]; s.music=None
    def shot(s,d,z=(1,1.08),at=(540,1300),cap=(),say=(),end=None,gr=None,grain_=None,shk=()):
        """z zoom from, to; at zoom centre; cap [(text,from,to)]; say [(text,x,y,from,to,tail)]; end (t,line1,line2); gr (colour,amount); shk times of impacts"""
        def deco(f):
            def g(c,u,dd):
                c.save(); zm(c,L(z[0],z[1],ez(u/d)),*at); [shake(c,u-q,14) for q in shk if 0<=u-q<1]; f(c,u,dd); c.restore(); c.save(); c.identity_matrix()
                if gr: tint(c,*gr)
                (s.style=='ink' if grain_ is None else grain_) and grain(c,u)
                for q in cap: sub(c,q[0],u,q[1],q[2] if len(q)>2 else 99,y=q[3] if len(q)>3 else 176,sz=q[4] if len(q)>4 else 84,style=s.style)
                for q in say: bub(c,q[0],q[1],q[2],u,q[3],q[4] if len(q)>4 else 99,q[5] if len(q)>5 else 0,q[6] if len(q)>6 else 68)
                if end and u>end[0]: endcard(c,u-end[0],end[1],end[2],s.style)
                c.restore()
            s.SH.append((d,g)); return f
        return deco
    def starts(s):
        st=[0]
        for d,_ in s.SH: st.append(st[-1]+d)
        return st
    def go(s):
        st=s.starts(); T=st[-1]; a=sys.argv[1:]
        if a and a[0]=='test':
            ts=[float(x) for x in a[2:]] or [v+f*d for v,(d,_) in zip(st,s.SH) for f in(.3,.85)]
            k=10**9 if len(a)>2 else 20
            for j in range(0,len(ts),k): hd(s.SH,None,a[1].replace('.png',f'{j//k}.png') if len(ts)>k else a[1],ts[j:j+k])
            print('T',round(T,1),[round(x,1) for x in st]); return
        if a and a[0]=='check':
            for i,(d,f) in enumerate(s.SH):
                for j in range(int((d+.33)*14)+1):
                    sf=C.ImageSurface(C.FORMAT_ARGB32,1080,1920)
                    try: f(C.Context(sf),j/14,d)
                    except Exception as e: print('shot',i+1,'u',j/14,repr(e)); raise
            au=s.music(T,st); m=au.mean(1); print('ok',round(T,1),'s peak',round(float(abs(au).max()),2),'level per 3 s:',[round(20*math.log10(np.sqrt((m[i:i+132300]**2).mean())+1e-6)) for i in range(0,len(m),132300)]); return
        render_(s,st,T)
def _part(s,st,T,n,i0,i1,fps,X=.32):
    cv2.setNumThreads(1); nz=np.random.default_rng(2).integers(0,3,(H,W,1),dtype=np.uint8).repeat(3,2)
    def shot(i,u):
        b=np.zeros((H,W,4),np.uint8); sf=C.ImageSurface.create_for_data(memoryview(b).cast('B'),C.FORMAT_ARGB32,W,H); c=C.Context(sf); c.save(); s.SH[i][1](c,u,s.SH[i][0]); c.restore(); c.identity_matrix(); vign(c); sf.flush(); return cv2.cvtColor(b,cv2.COLOR_BGRA2RGB)
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {fps} -i - -c:v libx264 -crf {s.crf} -preset veryfast -pix_fmt yuv420p {s.out}.p{n}.ts'.split(),stdin=subprocess.PIPE)
    for k in range(i0,i1):
        t=k/fps; i=max(j for j in range(len(s.SH)) if st[j]<=t+1e-6); u=t-st[i]; f=shot(i,u)
        if i and u<X: q=ez(u/X); f=cv2.addWeighted(shot(i-1,u+s.SH[i-1][0]),1-q,f,q,0)
        if t>T-.4: f=cv2.convertScaleAbs(f,alpha=max(0,(T-t)/.4))
        p.stdin.write(cv2.add(f,nz).tobytes())
    p.stdin.close(); assert p.wait()==0
def render_(s,st,T,fps=60,N=None):
    s.crf=int(os.environ.get('CRF','21')); N=N or os.cpu_count(); au=s.music(T,st); w=wave.open(s.out+'.wav','wb'); w.setparams((2,2,44100,0,'NONE','')); w.writeframes((au*32767).astype('<i2').tobytes()); w.close()
    n=round(T*fps); q=6*N; cuts=[round(n*i/q) for i in range(q+1)]; ctx=mp.get_context('fork')
    with ctx.Pool(N,maxtasksperchild=1,initializer=None) as pool: pass
    jobs=list(range(q)); run={}
    while jobs or run:
        while jobs and len(run)<N: j=jobs.pop(0); pr=ctx.Process(target=_part,args=(s,st,T,j,cuts[j],cuts[j+1],fps)); pr.start(); run[j]=pr
        for j,pr in list(run.items()):
            pr.join(.2)
            if pr.exitcode is not None: assert pr.exitcode==0,('part',j); del run[j]
    subprocess.run(f'ffmpeg -v error -y -i concat:{"|".join(f"{s.out}.p{i}.ts" for i in range(q))} -i {s.out}.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest {s.out}'.split(),check=True); [os.remove(f'{s.out}.p{i}.ts') for i in range(q)]; os.remove(s.out+'.wav'); print('done',s.out)
# ---- music by chapters
SCALE=dict(maj=(0,2,4,5,7,9,11),min=(0,2,3,5,7,8,10),dor=(0,2,3,5,7,9,10),harm=(0,2,3,5,7,8,11),mix=(0,2,4,5,7,9,10))
class Band:
    """B=Band(T,'D','min',b=.3); pi=B.S.inst(0); B.sec(t0,t1,[1,6,3,7],arp=(pi,(0,1,2,3,2,1),.5,60),pad=(st,50),bass=(cb,(0,None,2,None),80),lead=(fl,'5:2 6 5|3:4|4 3 2:2|1:4',75,5)); return B.S.out()
    chords and melody are scale steps (1..7, 8 = next octave, b = half a step down, # = up); one melody bar per chord; drum: soft | swing | march | four"""
    def __init__(s,T,key='C',mode='maj',b=.3): s.S=Song(T); s.T=T; s.key=key; s.mode=mode; s.b=b
    def note(s,d,oc=4,key=None,mode=None):
        d=str(d); a=d.count('#')-d.count('b'); n=int(d.strip('#b')); q=SCALE[mode or s.mode]; from clean import num; return num((key or s.key)+str(oc))+q[(n-1)%7]+12*((n-1)//7)+a
    def sec(s,t0,t1,ch,b=None,bb=4,arp=None,pad=None,bass=None,lead=None,drum=None,key=None,mode=None,grow=0,stab=None):
        b=b or s.b; bars=lead[1].split('|') if lead else ['']; i=0; t=t0; N=lambda d,o:s.note(d,o,key,mode)
        while t<t1-.12:
            r=ch[i%len(ch)]; e=min(t1,t+bb*b); k=1+grow*(t-t0)/max(.1,t1-t0); tri=[r,r+2,r+4,r+7,r+9,r+11,r+14]
            if pad: pad[0].n(t,[N(x,pad[2] if len(pad)>2 else 3) for x in tri[:3]],e-t+.1,pad[1]*k)
            if stab: [stab[0].n(t+q*b,[N(x,stab[3] if len(stab)>3 else 4) for x in tri[:3]],b*.5,stab[2]*k) for q in stab[1] if t+q*b<e-.05]
            if bass:
                for q,x in enumerate(bass[1]):
                    tt=t+q*bb*b/len(bass[1])
                    if x is not None and tt<e-.05: bass[0].n(tt,N(tri[x],2),bb*b/len(bass[1])*1.05,bass[2]*k)
            if arp:
                q=0; tt=t
                while tt<e-.04:
                    x=arp[1][q%len(arp[1])]
                    if x is not None: arp[0].n(tt,N(tri[x],arp[4] if len(arp)>4 else 3),arp[2]*b*2.4,(arp[3]+(8 if q==0 else 0))*k)
                    q+=1; tt+=arp[2]*b
            if lead:
                tt=t
                for w in bars[i%len(bars)].split():
                    a,l=(w.split(':')+['1'])[:2]; l=float(l)
                    if a!='-' and tt<t1-.1: [lead[0].n(tt,N(z,lead[3] if len(lead)>3 else 4),min(l*b*.98,t1-tt+.1),lead[2]*k) for z in a.split('+')]
                    tt+=l*b
            if drum:
                D=s.S.drum
                for q in range(int(bb*2)):
                    tt=t+q*b/2
                    if tt>=e-.03: break
                    if drum=='soft': q%2==0 and D.n(tt,42,.1,38 if q%4 else 50); q%8==4 and D.n(tt,37,.1,50)
                    if drum=='four': q%4==0 and D.n(tt,36,.1,74); q%4==2 and D.n(tt,42,.1,52); q%8==4 and D.n(tt,38,.1,46); q%2 and D.n(tt,42,.1,30)
                    if drum=='swing': q%4==0 and D.n(tt,42,.1,46); q%4==2 and (D.n(tt,42,.1,56),D.n(tt+b*.17,42,.1,34)); q%8==4 and D.n(tt,37,.1,54)
                    if drum=='march': D.n(tt,38,.1,(64,30,40,30)[q%4]); q%4==0 and D.n(tt,41,.1,80)
                    if drum=='tom': (q%8 in(0,3,6)) and D.n(tt,(41,45,43)[(0,3,6).index(q%8)],.2,84)
            t+=bb*b; i+=1
    def end(s,t,inst,oc=3,vel=70,d=2.5): [inst.n(t+.07*i,s.note(x,oc),d,vel) for i,x in enumerate((1,3,5,8,10))]
