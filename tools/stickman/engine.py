import cairocffi as C, numpy as np, cv2, math, subprocess, os, wave
from PIL import Image, ImageDraw, ImageFont
W,H,F=1080,1920,30
cl=lambda x:max(0,min(1,x))
def ez(x): x=cl(x); return x*x*(3-2*x)
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
_c={}
def spr(t,s,col,w=700,ltr=False):
    k=(t,s,col,w)
    if k not in _c:
        f=ImageFont.truetype('Cairo.ttf',s,layout_engine=ImageFont.Layout.RAQM)
        f.set_variation_by_axes([w if a['maximum']>100 else 0 for a in f.get_variation_axes()])
        kw=dict(direction='ltr' if ltr else 'rtl',language='en' if ltr else 'ar'); b=f.getbbox(t,**kw)
        im=Image.new('L',(b[2]-b[0]+20,int(s*2.1))); ImageDraw.Draw(im).text((10-b[0],0),t,255,font=f,**kw)
        a=np.asarray(im).astype(np.uint16); o=np.zeros(a.shape+(4,),np.uint8)
        for i in range(3): o[...,i]=a*int(hx(col)[2-i]*255)//255
        o[...,3]=a
        _c[k]=(C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_ARGB32,o.shape[1],o.shape[0]),o.shape[1],o.shape[0])
    return _c[k]
def text(c,t,s,cx,y,col='FAF1DE',a=1,w=700,rev=1,ltr=False):
    if a<=0 or rev<=0:return
    p,pw,ph=spr(t,s,col,w,ltr); x=round(cx-pw/2); assert pw<1010,(t,pw)
    c.save()
    if rev<1: c.rectangle(x+pw*(1-rev),y,pw*rev,ph); c.clip()
    c.set_source_surface(p,x,y); c.paint_with_alpha(cl(a)); c.restore()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def ell(c,x,y,a,b): c.save(); c.translate(x,y); c.scale(a if abs(a)>.01 else .01,b if abs(b)>.01 else .01); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore()
def fill(c,h,a=1): c.set_source_rgba(*hx(h),a); c.fill()
def vgrad(c,a,b,y0=-200,y1=H+200):
    p=C.LinearGradient(0,y0,0,y1); p.add_color_stop_rgb(0,*hx(a)); p.add_color_stop_rgb(1,*hx(b)); c.set_source(p); c.paint()
def glow(c,x,y,r,h,a):
    p=C.RadialGradient(x,y,0,x,y,r); p.add_color_stop_rgba(0,*hx(h),a); p.add_color_stop_rgba(1,*hx(h),0); c.set_source(p); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
CH={'hajj':dict(name='مول المحل',tag='8FC79A',skin='D8A67E',shade='B98660',hair='E4E1DA',lip='A5665A',male=1),
    'hajar':dict(name='هاجر',tag='B9A3E3',skin='DDA67C',shade='C08A62',hair='3A2620',lip='B8595A',veil='7C6BB0'),
    'salma':dict(name='سلمى',tag='E9A15B',skin='E3AE86',shade='C98F69',hair='2B1A1C',lip='B5534F'),
    'yassine':dict(name='ياسين',tag='6FB1D6',skin='CF9A72',shade='B27E59',hair='1D1716',lip='99594A',male=1),
    'hind':dict(name='هند',tag='E26D7E',skin='EBBd98'.upper(),shade='D09C77',hair='6B2F22',lip='BE2F45')}
def person(c,who,x,y,s,t,top,look=0,brow=0,lid=0,mouth=0,tear=0,phone=0,smile=0):
    """bust, origin at the face centre; brow>0 worried, <0 hard; look -1..1"""
    k=CH[who]; fem=not k.get('male'); c.save(); c.translate(x,y+4*math.sin(t*1.7)); c.scale(s,s); dx=look*20
    if who=='salma':
        c.move_to(-150,-60); c.curve_to(-170,-260,170,-260,155,-50); c.curve_to(165,120,215,250,190,430); c.line_to(-190,430); c.curve_to(-215,250,-165,120,-150,-60); fill(c,k['hair'])
    if who=='hind':
        for i in range(15):
            a=math.pi*(-.18+1.36*i/14); ell(c,-165*math.cos(a),-55-150*math.sin(a)+(70 if i in(0,14) else 0),66,66); fill(c,k['hair'])
        for q in(-1,1):
            for j in range(3): ell(c,q*(165+8*j),40+58*j,60,56); fill(c,k['hair'])
    # neck, body
    c.rectangle(-52,110,104,170); fill(c,k['shade'])
    w=300 if fem else 350
    c.move_to(-60,225); c.curve_to(-120,265,-w+40,265,-w,390); c.line_to(-w-40,1700); c.line_to(w+40,1700); c.line_to(w,390); c.curve_to(w-40,265,120,265,60,225); c.curve_to(40,300,-40,300,-60,225); fill(c,top)
    c.move_to(-60,225); c.curve_to(-40,300,40,300,60,225); c.set_source_rgba(0,0,0,.22); c.set_line_width(9); c.stroke()
    if k.get('veil'):
        c.move_to(0,-245); c.curve_to(-190,-245,-200,-40,-172,70); c.curve_to(-160,190,-250,250,-235,400); c.curve_to(-120,470,120,470,235,400); c.curve_to(250,250,160,190,172,70); c.curve_to(200,-40,190,-245,0,-245); fill(c,k['veil'])
        c.set_source_rgba(0,0,0,.16); c.set_line_width(8); c.move_to(-120,205); c.curve_to(-40,300,90,310,215,300); c.stroke(); c.move_to(-60,215); c.curve_to(20,260,120,250,195,225); c.stroke()
    else:
        for q in(-1,1): ell(c,q*132-dx*.6,12,24,36); fill(c,k['shade'])
    if who=='hind':
        for q in(-1,1): ell(c,q*138-dx*.6,68,13,22); fill(c,'F0C75E')
    # face
    c.move_to(-132,-60); c.curve_to(-132,-205,132,-205,132,-60); c.curve_to(134,60,95,172,0,176); c.curve_to(-95,172,-134,60,-132,-60); fill(c,k['skin'])
    c.save(); c.move_to(-132,-60); c.curve_to(-132,-205,132,-205,132,-60); c.curve_to(134,60,95,172,0,176); c.curve_to(-95,172,-134,60,-132,-60); c.clip()
    ell(c,150+dx*2,30,85,240); fill(c,k['shade'],.45)
    if not fem:
        c.move_to(-140,20); c.curve_to(-100,70,-80,74,dx-52,70); c.curve_to(dx-20,54,dx+20,54,dx+52,70); c.curve_to(80,74,100,70,140,20); c.line_to(140,200); c.line_to(-140,200); fill(c,k['hair'],.93)
        ell(c,dx,98,42,22); fill(c,k['skin'])
    else:
        for q in(-1,1): ell(c,dx+q*78,50,30,18); fill(c,'E0705F',.2)
    c.restore()
    # hair front
    if who=='salma':
        c.move_to(-140,20); c.curve_to(-160,-230,150,-240,142,20); c.curve_to(128,-70,70,-120,-20,-140); c.curve_to(-80,-110,-125,-60,-140,20); fill(c,k['hair'])
    elif k.get('veil'):
        c.move_to(-150,40); c.curve_to(-175,-315,175,-315,150,40); c.curve_to(140,-60,95,-135,0,-138); c.curve_to(-95,-135,-140,-60,-150,40); fill(c,k['veil'])
    elif who=='hind':
        c.move_to(-138,-20); c.curve_to(-150,-225,150,-225,138,-20); c.curve_to(110,-100,60,-118,0,-112); c.curve_to(-60,-118,-110,-100,-138,-20); fill(c,k['hair'])
    else:
        c.move_to(-138,-10); c.curve_to(-165,-235,60,-265,120,-190); c.curve_to(160,-160,146,-60,138,-10); c.curve_to(126,-60,118,-95,96,-112); c.curve_to(20,-95,-60,-105,-108,-108); c.curve_to(-124,-80,-130,-50,-138,-10); fill(c,k['hair'])
    # eyes
    bl=1 if (t*0.31+len(who)*.13)%1>.965 else 0; op=max(.04,(1-lid)*(1-bl))
    for q in(-1,1):
        ex=dx+q*56; ey=-12
        c.save(); ell(c,ex,ey,33,23*op+1); c.clip(); c.set_source_rgb(.98,.97,.95); c.paint()
        ell(c,ex+look*11,ey+2,16,17); fill(c,'3A2418'); ell(c,ex+look*11,ey+2,8,9); fill(c,'0E0907'); ell(c,ex+look*11+6,ey-5,4.5,4.5); fill(c,'FFFFFF')
        c.restore()
        c.set_line_cap(1); c.set_source_rgb(.1,.06,.06); c.set_line_width(7 if fem else 4.5)
        c.move_to(ex-34,ey+2); c.curve_to(ex-20,ey-28*op,ex+20,ey-28*op,ex+34,ey+2); c.stroke()
        if fem: c.move_to(ex+q*33,ey+1); c.line_to(ex+q*45,ey-9); c.stroke()
        c.set_source_rgb(*hx(k['hair'])); c.set_line_width(9 if fem else 14)
        c.move_to(ex-q*32,-58-brow*17); c.curve_to(ex-q*8,-72-brow*6,ex+q*18,-72+brow*3,ex+q*38,-55+brow*7); c.stroke()
    c.set_source_rgba(*hx(k['shade']),1); c.set_line_width(6); c.move_to(dx*1.35+3,-5); c.curve_to(dx*1.5+13,28,dx*1.5+19,40,dx*1.4-4,43); c.stroke()
    if who=='hajj':
        c.move_to(-142,-108); c.curve_to(-140,-265,140,-265,142,-108); c.curve_to(60,-135,-60,-135,-142,-108); fill(c,'F7F3E8'); c.set_source_rgb(*hx('C9A15A')); c.set_line_width(7); c.move_to(-138,-120); c.curve_to(-60,-147,60,-147,138,-120); c.stroke()
        c.set_source_rgb(*hx('3A332C')); c.set_line_width(6)
        for q in(-1,1): ell(c,dx+q*56,-8,46,38); c.stroke()
        c.move_to(dx-10,-10); c.line_to(dx+10,-10); c.stroke()
    m=mouth; my=98
    if m>.08:
        ell(c,dx,my,27-5*m,6+17*m); fill(c,'4A1518'); c.save(); ell(c,dx,my,27-5*m,6+17*m); c.clip(); c.rectangle(dx-30,my-26,60,14); fill(c,'F5EFE6'); c.restore()
        ell(c,dx,my,27-5*m,6+17*m); c.set_source_rgb(*hx(k['lip'])); c.set_line_width(7); c.stroke()
    else:
        c.set_source_rgb(*hx(k['lip'])); c.set_line_width(10 if fem else 7); z=-9*brow*(brow>0)+12*smile; c.move_to(dx-28,my-z*.3); c.curve_to(dx-10,my+z,dx+10,my+z,dx+28,my-z*.3); c.stroke()
    if tear>0:
        z=ez(tear); c.set_source_rgba(.8,.93,1,.85); ell(c,dx-60,18+100*z,7,11); c.fill(); c.set_source_rgba(.8,.93,1,.35); c.set_line_width(6); c.move_to(dx-58,12); c.line_to(dx-60,18+100*z); c.stroke()
    if phone:
        q=phone; c.save(); c.translate(q*150,55); c.rotate(q*.16); rr(c,-24,-105,48,200,14); fill(c,'15161C'); c.restore()
        c.move_to(q*140,120); c.line_to(q*270,520); c.set_source_rgb(*hx(top)); c.set_line_width(105); c.stroke()
        ell(c,q*150,85,44,52); fill(c,k['skin'])
        for j in range(4): c.set_source_rgb(*hx(k['skin'])); c.set_line_width(21); c.move_to(q*165,48+24*j); c.line_to(q*118,42+24*j); c.stroke()
    c.restore()
def dialog(c,who,lines,t,dur,thought=False):
    a=ez(t/.25)*(1-ez((t-dur+.2)/.2)); n=len(lines); h=100+100*n; y=1345
    if a<=0:return
    k=CH.get(who); c.save()
    rr(c,60,y,960,h,38); c.set_source_rgba(.045,.045,.075,.86*a); c.fill()
    if thought: rr(c,60,y,960,h,38); c.set_source_rgba(*hx(k['tag']),.7*a); c.set_line_width(4); c.set_dash([16,14]); c.stroke(); c.set_dash([])
    if k:
        p,pw,_=spr(k['name'],42,'14121A',800); rr(c,985-pw-36,y-38,pw+36,76,26); c.set_source_rgba(*hx(k['tag']),a); c.fill(); text(c,k['name'],42,985-pw/2-18,y-40,'14121A',a,800)
    per=.045; q=t-.2
    for i,l in enumerate(lines):
        d=len(l)*per; text(c,l,66,540,y+48+100*i,'FFF7E8' if not thought else 'F3D9BB',a,700,cl(q/d)); q-=d
    c.restore()
def talk(t,lines):
    d=sum(map(len,lines))*.045
    return abs(math.sin(t*13))*.75*(.6+.4*math.sin(t*5.1)) if .2<t<d+.2 else 0
def render(shots,audio,out,only=None):
    st=[];s=0
    for d,f in shots: st.append(s); s+=d
    T=s
    def fr(t):
        i=max(j for j,x in enumerate(st) if x<=t+1e-6); u=t-st[i]; d,f=shots[i]
        b=np.zeros((H,W,4),np.uint8); sf=C.ImageSurface.create_for_data(memoryview(b).cast('B'),C.FORMAT_ARGB32,W,H); c=C.Context(sf)
        f(c,u,d); k=max(1-ez(u/.16),1-ez((d-u)/.16) if i==len(shots)-1 else 0)
        if k>0: c.identity_matrix(); c.set_source_rgba(0,0,0,k); c.paint()
        sf.flush(); return cv2.cvtColor(b,cv2.COLOR_BGRA2RGB)
    if only:
        ims=[cv2.resize(fr(t),(432,768),interpolation=3) for t in only]
        for j in range(0,len(ims),4): Image.fromarray(np.hstack(ims[j:j+4])).save(f't{j//4}.png')
        return
    au=audio(T,st); w=wave.open('a.wav','wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes((au*32767).astype('<i2').tobytes()); w.close()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -i a.wav -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(round(T*F)): p.stdin.write(fr(i/F).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename('tmp.mp4',out)
# --- sound
SR=44100
class Mix:
    def __init__(s,T): s.T=T; s.a=np.zeros(int(T*SR))
    def add(s,t,y):
        i=int(t*SR); y=y[:max(0,len(s.a)-i)]; s.a[i:i+len(y)]+=y
    def piano(s,t,f,v=.16,d=2.6):
        x=np.arange(int(d*SR))/SR; s.add(t,v*np.minimum(x/.005,1)*np.exp(-2*x)*sum(np.sin(2*np.pi*f*n*x)*np.exp(-n*.9*x)/n**1.6 for n in(1,2,3,4)))
    def pad(s,t0,t1,fs,v=.05):
        x=np.arange(int((t1-t0)*SR))/SR; e=np.minimum(1,x/1.2)*np.minimum(1,(t1-t0-x)/1.2); s.add(t0,v*e*sum(np.sin(2*np.pi*f*x)+.6*np.sin(2*np.pi*f*1.004*x)+.25*np.sin(4*np.pi*f*x) for f in fs))
    def buzz(s,t,d=.45):
        x=np.arange(int(d*SR))/SR; s.add(t,.13*np.sign(np.sin(2*np.pi*155*x))*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.05)*(.7+.3*np.sin(2*np.pi*24*x)))
    def heart(s,t):
        for o,v in((0,.55),(.24,.38)):
            x=np.arange(int(.22*SR))/SR; s.add(t+o,v*np.sin(2*np.pi*(58*x-60*x*x))*np.exp(-17*x)*np.minimum(1,x/.004))
    def ring(s,t):
        x=np.arange(int(.9*SR))/SR; s.add(t,.07*np.sin(2*np.pi*425*x)*np.minimum(1,x/.02)*np.minimum(1,(.9-x)/.02))
    def thud(s,t):
        x=np.arange(int(1.6*SR))/SR; s.add(t,.6*np.sin(2*np.pi*(62*x-9*x*x))*np.exp(-3.2*x)*np.minimum(1,x/.004))
    def out(s):
        n=len(s.a); s.a[-SR:]*=np.linspace(1,0,SR); return np.tanh(s.a*1.25)*.85
