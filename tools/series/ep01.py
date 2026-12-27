from engine import *; import sys
Z=lambda c,u,d,a=1,b=1.06,cx=540,cy=850:(lambda s:(c.translate(cx,cy),c.scale(s,s),c.translate(-cx,-cy)))(a+(b-a)*u/d)
def window(c,x,y,w,h,day=False):
    c.save(); c.rectangle(x,y,w,h); c.clip()
    p=C.LinearGradient(0,y,0,y+h)
    for o,q in((0,'8CC8E8' if day else '0C1636'),(1,'FBE3B8' if day else '2E4478')): p.add_color_stop_rgb(o,*hx(q))
    c.set_source(p); c.paint()
    if day: glow(c,x+w*.7,y+h*.45,200,'FFF3C4',.9)
    else:
        ell(c,x+w*.68,y+h*.27,44,44); fill(c,'F5EBCB'); ell(c,x+w*.68-18,y+h*.27-8,38,38); fill(c,'132048')
        for i in range(16): ell(c,x+(i*97)%w,y+(i*61)%(h*.55),2.2,2.2); fill(c,'FFFFFF',.7)
    for i in range(7):
        bh=70+(i*53)%110; bx=x+i*w/7; c.rectangle(bx,y+h-bh,w/7+1,bh); fill(c,'D9A98A' if day else '0B1024')
        if not day and i%2: c.rectangle(bx+18,y+h-bh+24,14,18); fill(c,'F2C46A',.8)
    c.restore(); c.set_source_rgb(*hx('F4E6D2' if day else '2A2E4A')); c.set_line_width(18); c.rectangle(x,y,w,h); c.stroke(); c.set_line_width(9); c.move_to(x+w/2,y); c.line_to(x+w/2,y+h); c.stroke()
def room(c,day=False,blur=False):
    vgrad(c,'E9C9A0' if day else '171B38','F5E2C6' if day else '232846')
def phone(c,x,y,s,on,msg=True,t=9):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-215,-430,430,860,54); fill(c,'08090D'); rr(c,-198,-413,396,826,40); fill(c,'0F1016')
    if on>0:
        c.save(); rr(c,-198,-413,396,826,40); c.clip(); p=C.LinearGradient(0,-413,0,413); p.add_color_stop_rgba(0,*hx('38569C'),on); p.add_color_stop_rgba(1,*hx('8A4E86'),on); c.set_source(p); c.paint(); c.restore()
        text(c,'02:07',104,0,-350,'FFFFFF',on,600,ltr=True)
        if msg:
            a=ez((t-.3)/.3); c.translate(0,30*(1-a)); rr(c,-184,-110,368,226,30); c.set_source_rgba(.97,.97,1,.95*a); c.fill()
            text(c,'رقم غير مسجّل',28,70,-104,'5B6078',a,700); ell(c,-150,-72,9,9); c.set_source_rgba(.25,.75,.45,a); c.fill()
            text(c,'واش قلتيها ليها',44,0,-62,'15161F',a,800); text(c,'ولا مازال؟',44,0,8,'15161F',a,800)
    c.restore()
def s1(c,u,d):
    Z(c,u,d,1,1.07,760,1000); room(c); window(c,140,455,400,390); on=ez((u-1.3)/.2)
    c.rectangle(-60,1500,1200,600); fill(c,'12152B')
    rr(c,-80,880,840,420,50); fill(c,'4B3550')   # headboard
    rr(c,40,1060,330,170,60); fill(c,'C9C6DA'); rr(c,390,1060,320,170,60); fill(c,'BDBAD2')
    c.save(); c.rectangle(-100,0,1300,1260); c.clip(); c.translate(545,1105); c.rotate(.1); c.scale(.62,.62); c.translate(-545,-1105); person(c,'yassine',545,1105,1,u,'6C7386',0,0,1); c.restore()
    r=ez((u-2.3)/.8); c.save(); c.rectangle(-100,0,1300,1260); c.clip(); person(c,'salma',210,1120-95*r,.66,u,'2F7F86',.9*r,.6*r,1-r); c.restore()
    c.move_to(-60,1240); c.curve_to(200,1190,500,1250,770,1215); c.line_to(790,1640); c.line_to(-60,1640); fill(c,'39497F')
    c.move_to(-60,1240); c.curve_to(200,1190,500,1250,770,1215); c.set_source_rgb(*hx('6476B4')); c.set_line_width(26); c.stroke()
    rr(c,800,1235,300,40,12); fill(c,'7A5340'); rr(c,825,1270,250,330,10); fill(c,'5C3D31'); ell(c,950,1390,11,11); fill(c,'D9B36A')
    j=3*math.sin(u*150) if 1.3<u<1.75 or 2<u<2.45 else 0
    if on: glow(c,940+j,1215,430,'8FB4FF',.55*on)
    rr(c,865+j,1217,150,18,8); fill(c,'0A0B10'); 
    if on: rr(c,870+j,1211,140,8,4); fill(c,'CFE0FF',on)
    c.identity_matrix(); a=ez(u/.4)*(1-ez((u-d+.3)/.3)); text(c,'الميساج الأخير',104,540,120,'FFF1D6',a,900); 
    p,w,_=spr('الجزء 1',46,'171320',800); rr(c,540-w/2-22,372-60,w+44,78,39); c.set_source_rgba(*hx('E9A15B'),a); c.fill(); text(c,'الجزء 1',46,540,308,'171320',a,800)
def s2(c,u,d):
    Z(c,u,d,1,1.08,540,900); vgrad(c,'0D1024','1A1D38'); glow(c,540,900,900,'6E8FE0',.4); phone(c,540,930,1.62,1,True,u)
def night_close(who,lines,**k):
    def f(c,u,d):
        c.save(); Z(c,u,d,1,1.07,540,800); room(c); window(c,*((640,260,330,480) if who=='salma' else (90,260,330,480)))
        rr(c,-80,1010,1300,900,60); fill(c,'4B3550'); L=-1 if who=='salma' else 1
        kk={a:(v(u) if callable(v) else v) for a,v in k.items() if a!='thought'}
        glow(c,540+L*420,1150,760,'86A8FF',.28 if not k.get('thought') else .1)
        person(c,who,540,800,1.55,u,'2F7F86' if who=='salma' else '6C7386',mouth=0 if k.get('thought') else talk(u,lines),**kk)
        c.set_source_rgba(.06,.08,.25,.24); c.paint(); c.restore(); dialog(c,who,lines,u,d,k.get('thought',False))
    return f
def s6(c,u,d):
    Z(c,u,d,1.02,1.1,540,950); vgrad(c,'171B38','232846'); r=ez((u-.9)/.55); on=1-ez((u-1.2)/.2)
    c.rectangle(-100,1000,1300,1100); fill(c,'5C3D31')
    for i in range(6): c.rectangle(-100,1060+i*150,1300,5); fill(c,'4A3027')
    if on: glow(c,540,960,800,'8FB4FF',.45*on)
    q=abs(math.cos(math.pi*r)); c.save(); c.translate(540,960); c.rotate(-.12); c.scale(max(.05,q),1)
    if r<.5: phone(c,0,0,.95,1)
    else:
        rr(c,-205,-409,410,818,52); fill(c,'20222C'); rr(c,-175,-375,150,170,36); fill(c,'12131A')
        for a,b in((-130,-325),(-130,-255),(-68,-290)): ell(c,a,b,25,25); fill(c,'2F3444'); ell(c,a,b,13,13); fill(c,'0A0B12')
    c.restore()
    # hand
    h=ez((u-.2)/.6)*(1-ez((u-1.9)/.7)); c.save(); c.translate(1250-430*h,1230); c.rotate(-.35); c.set_line_cap(1)
    c.set_source_rgb(*hx('6C7386')); c.set_line_width(190); c.move_to(260,60); c.line_to(700,220); c.stroke()
    c.set_source_rgb(*hx('CF9A72')); c.set_line_width(120); c.move_to(120,10); c.line_to(260,60); c.stroke(); ell(c,60,-10,105,88); c.fill()
    c.set_line_width(44)
    for j in range(4): c.move_to(30,-60+36*j); c.line_to(-110+12*abs(j-1),-88+38*j); c.stroke()
    c.restore(); c.identity_matrix(); dialog(c,None,['ياسين قلب التيليفون على وجهو'],u,d)
def kitchen(c):
    vgrad(c,'F1D3A6','F8E8CF')
    for i in range(9):
        for j in range(3): rr(c,-40+i*130,900+j*130,122,122,8); fill(c,('3F8E8C','E8B45C','F7EFE0')[(i+j*2)%3],.75)
    window(c,600,250,380,470,True)
    rr(c,60,300,400,30,8); fill(c,'9A6A48')
    for i,q in enumerate(('C8574B','3F8E8C','E8B45C')): rr(c,95+i*120,205,80,96,16); fill(c,q)
    c.rectangle(-60,1290,1300,800); fill(c,'8A5A3C'); c.rectangle(-60,1290,1300,34); fill(c,'B27C55')
def teapot(c,x,y,t):
    ell(c,x,y,80,68); fill(c,'C9CED6'); c.move_to(x+60,y-10); c.line_to(x+135,y-70); c.set_source_rgb(*hx('C9CED6')); c.set_line_width(22); c.stroke(); ell(c,x,y-72,32,20); fill(c,'AEB5C0'); ell(c,x,y-96,10,12); fill(c,'8D95A3')
    c.new_sub_path(); c.arc(x-80,y-5,42,1.6,4.7); c.set_source_rgb(*hx('8D95A3')); c.set_line_width(14); c.stroke()
    for i in range(4):
        z=(t*.35+i/4)%1; ell(c,x+140+18*math.sin(z*6+i),y-90-190*z,16+20*z,20+20*z); fill(c,'FFFFFF',.32*(1-z))
def s8(c,u,d):
    c.save(); Z(c,u,d,1,1.06,400,900); kitchen(c); person(c,'salma',400,830,1.12,u,'D9983F',.5,.8,.18,phone=1)
    c.rectangle(-60,1380,1300,800); fill(c,'8A5A3C'); c.rectangle(-60,1380,1300,30); fill(c,'B27C55'); teapot(c,810,1330,u); c.restore()
    a=ez(u/.3)*(1-ez((u-d+.3)/.3)); text(c,'الصباح',110,540,1500,'FFF7E8',a,900)
def salon(c):
    vgrad(c,'5A2438','8C4050'); rr(c,90,280,330,420,165); fill(c,'E8B45C',.9); rr(c,112,302,286,376,143); fill(c,'F2D9A8'); glow(c,850,430,420,'FFD089',.6); 
    c.move_to(760,480); c.line_to(940,480); c.line_to(900,330); c.line_to(800,330); fill(c,'FFE3AE')
    rr(c,-80,1000,1300,900,80); fill(c,'2F5F73')
    for i in range(5): rr(c,-20+i*230,1030,210,190,40); fill(c,('E8B45C','C8574B')[i%2],.75)
def s9(c,u,d):
    L=['هند... ياسين كيخوني']
    c.save(); c.rectangle(0,0,W,955); c.clip(); c.translate(0,-330); kitchen(c); person(c,'salma',540,830,1.25,u,'D9983F',.35,1,.15,talk(u,L),tear=cl((u-1.4)/2),phone=1); c.restore()
    c.save(); c.rectangle(0,965,W,955); c.clip(); c.translate(0,640); salon(c); person(c,'hind',540,790,1.15,u,'A3263C',-.3,.3 if u>1.6 else 0,0,phone=-1); c.restore()
    c.rectangle(0,952,W,16); fill(c,'FFF1D6'); c.save(); c.translate(0,235); dialog(c,'salma',L,u,d); c.restore()
def s10(c,u,d):
    c.save(); Z(c,u,d,1.05,1.22,540,780); salon(c); g=ez((u-1.1)/.35); person(c,'hind',540,800,1.55,u,'A3263C',.2-1.1*g,.5,.0+.15*g,phone=-1 if 0 else 1); c.set_source_rgba(.1,0,.05,.12+.2*u/d); c.paint(); c.restore()
    dialog(c,'hind',['. . .'],u-.4,d-.4)
def s11(c,u,d):
    L=['...وشكون قالها ليك؟']
    c.save(); Z(c,u,d,1.2,1.3,540,780); salon(c); person(c,'hind',540,800,1.55,u,'A3263C',.25,-.5,.18,talk(u,L),phone=1,smile=0); c.set_source_rgba(.1,0,.05,.32); c.paint(); c.restore(); dialog(c,'hind',L,u,d)
def s12(c,u,d):
    vgrad(c,'0B0D1C','2A1428'); glow(c,540,700,700,'C8574B',.28)
    text(c,'يتبع...',190,540,430,'FFF1D6',ez((u-.2)/.5),900); a=ez((u-1)/.5)
    text(c,'واش هند عارفة',78,540,880,'F3C98F',a,800); text(c,'شي حاجة ومخبياها؟',78,540,990,'F3C98F',a,800)
    text(c,'جاوبو فالتعليقات',52,540,1130,'FAF1DE',ez((u-1.6)/.5),600); text(c,'Life Lens',62,540,1330,'E9A15B',ez((u-2)/.5),800,ltr=True)

def bed(who,lines,z=1.55,x=540,**k):
    def f(c,u,d):
        th=k.get('thought',False); c.save(); Z(c,u,d,1,1.07,540,800); room(c); window(c,*((640,260,330,480) if who=='salma' else (90,260,330,480)))
        rr(c,-80,1010,1300,900,60); fill(c,'4B3550'); L=-1 if who=='salma' else 1
        glow(c,540+L*420,1150,760,'86A8FF',.1 if th else .28)
        kk={a:(v(u) if callable(v) else v) for a,v in k.items() if a!='thought'}
        person(c,who,x,800,z,u,'2F7F86' if who=='salma' else '6C7386',mouth=0 if th else talk(u,lines),**kk)
        c.set_source_rgba(.06,.08,.25,.24); c.paint(); c.restore(); dialog(c,who,lines,u,d,th)
    return f
def day(who,lines,z=1.4,**k):
    def f(c,u,d):
        th=k.get('thought',False); c.save(); Z(c,u,d,1,1.06,540,800); 
        if who=='hind': salon(c)
        else:
            if who=='yassine': c.save(); c.translate(1080,0); c.scale(-1,1); kitchen(c); c.restore()
            else: kitchen(c)
        kk={a:(v(u) if callable(v) else v) for a,v in k.items() if a!='thought'}
        person(c,who,540,810,z,u,{'salma':'D9983F','yassine':'34506E','hind':'A3263C'}[who],mouth=0 if th else talk(u,lines),**kk)
        if who=='yassine' and k.get('lid')==.05:
            for i,(a,b) in enumerate(((-88,-95),(70,-88))): 
                q=cl((u-1.2-i*.5)/1.5); ell(c,540+z*a,810+z*(b+70*q),8,12); fill(c,'E8F6FF',.9*(q>0))
        c.restore(); dialog(c,who,lines,u,d,th)
    return f
def lock(c,u,d):
    Z(c,u,d,1,1.06,540,850); vgrad(c,'0D1024','1A1D38'); glow(c,540,850,900,'6E8FE0',.35)
    j=22*math.sin(u*45)*(1-ez((u-2.5)/.45)) if u>2.5 else 0
    c.save(); c.translate(540,850); c.scale(1.4,1.4); phone(c,0,0,1,0); rr(c,-198,-413,396,826,40); fill(c,'1B2444')
    bad=u>2.5; text(c,'الكود غالط' if bad else 'دخل الكود',42,0,-330,'FF8A80' if bad else 'FFFFFF',1,700)
    n=int(cl((u-.7)/1.5)*4+.01)
    for i in range(4):
        ell(c,-75+50*i+j,-215,13,13)
        if i<n: fill(c,'FF8A80' if bad else 'FFFFFF')
        else: c.set_source_rgb(1,1,1); c.set_line_width(3); c.stroke()
    order=[1,4,0,8]
    for i in range(9):
        x=-115+115*(i%3); y=-90+112*(i//3); hot=any(i==order[q] and 0<u-.7-.375*q<.3 for q in range(4)) and not bad
        ell(c,x,y,46,46); fill(c,'FFFFFF',.55 if hot else .14); text(c,str(i+1),46,x,y-46,'FFFFFF',1,600,ltr=True)
    c.restore(); c.identity_matrix(); dialog(c,'salma',['بدّل الكود...'],u-2.8,d-2.8,True)
def receipt(c,u,d):
    Z(c,u,d,1,1.14,540,760); c.set_source_rgb(*hx('8A5A3C')); c.paint()
    for i in range(14): c.rectangle(-100,i*150,1300,5); fill(c,'774A30')
    ell(c,900,330,150,150); fill(c,'F7EFE0'); ell(c,900,330,112,112); fill(c,'7A3B1E'); ell(c,900,330,112,112); c.set_source_rgba(1,1,1,.2); c.set_line_width(8); c.stroke()
    c.save(); c.translate(500,800); c.rotate(-.07); c.rectangle(-292,-410,600,840); fill(c,'000000',.25); c.rectangle(-300,-420,600,840); fill(c,'FBF7EC')
    text(c,'محل المجوهرات',62,0,-385,'2A2320',1,800); c.set_source_rgb(.6,.55,.5); c.set_line_width(4); c.set_dash([14,12])
    for y in(-240,150): c.move_to(-250,y); c.line_to(250,y); c.stroke()
    c.set_dash([]); text(c,'خاتم ديال النسا',54,0,-215,'2A2320',1,700)
    c.new_sub_path(); c.arc(0,20,62,0,6.3); c.set_source_rgb(*hx('D9A53A')); c.set_line_width(17); c.stroke(); c.move_to(-32,-62); c.line_to(32,-62); c.line_to(0,-22); c.close_path(); fill(c,'9FE0EE')
    text(c,'المجموع',46,150,175,'2A2320',1,600); text(c,'4200 درهم',58,-110,165,'B23A2E',1,900); text(c,'شكرا على زيارتكم',38,0,310,'7A6F66',1,600)
    c.restore(); c.identity_matrix(); dialog(c,None,['ياسين نسا ورقة فوق الطبلة'],u,d)
SH=[('open',4.6,s1),('msg',4.2,s2),('a1',3.6,bed('salma',['ياسين...','شكون هادي؟'],look=.7,brow=.8)),
('a2',4.2,bed('yassine',['غير وحدة من الخدمة','نعسي'],look=lambda u:-.6 if u<2 else .7,brow=-.2,lid=.35)),
('a3',4,bed('salma',['من الخدمة؟','فالجوج د الليل؟'],1.75,look=.7,brow=-.5)),
('a4',4.4,bed('yassine',['عندنا مشكل فالمشروع','غدا ونهضرو'],1.7,look=.8,brow=-.4,lid=.2)),
('flip',4,s6),
('think',6,bed('salma',['ست سنين...','وعمرو ما خبا عليا التيليفون'],look=-.2,brow=1,lid=.2,tear=lambda u:cl((u-2)/2.8),thought=True)),
('wait',4.8,bed('salma',['تسنيت حتى نعس','وهزيت التيليفون ديالو'],1.4,look=lambda u:.9 if u<2.4 else -.7,brow=.3,thought=True)),
('lock',6,lock),
('code',5.6,bed('salma',['الكود كان عيد ميلادي','دابا ما بقاش'],1.8,look=0,brow=1,lid=.25,tear=lambda u:cl((u-2.2)/2.4),thought=True)),
('morning',3.4,s8),
('b1',4.4,day('salma',['صباح الخير','بدلتي كود التيليفون؟'],look=.7,brow=-.3)),
('b2',4.6,day('yassine',['هاه؟... آه','الشركة طلباتها منا'],look=lambda u:-.6 if u<1 else .8,brow=.6)),
('b3',3.8,day('salma',['وعلاش كتعرق؟'],1.65,look=.7,brow=-.7,lid=.15)),
('b4',4.2,day('yassine',['تعطلت على الخدمة','بسلامة'],1.6,look=.9,brow=.9,lid=.05)),
('receipt',5.4,receipt),
('ring',5.4,day('salma',['خاتم؟','وأنا ما عطاني والو...'],1.6,look=-.3,brow=1,tear=lambda u:cl((u-2)/2.5),thought=True)),
('call',4.2,s9),('silence',3.8,s10),('c1',4,s11),
('c2',4.6,day('salma',['لقيت عندو ورقة','ديال خاتم'],1.5,look=.4,brow=.9,lid=.1,phone=1)),
('c3',4.2,day('hind',['واش خاتم الذهب؟'],1.55,look=-.5,brow=.5,phone=1)),
('c4',4.6,day('salma',['هند...','أنا ما قلتش ليك ذهب'],1.85,look=.2,brow=-.6,phone=1)),
('shock',3.2,day('hind',['. . .'],1.9,look=lambda u:0 if u<.7 else -.9,brow=1,phone=1)),
('end',5.8,s12)]
shots=[(d,f) for _,d,f in SH]
def audio(T,st):
    m=Mix(T); s={n:t for (n,_,_),t in zip(SH,st)}; A,Cc,D,E_,Fq,G=220,261.6,293.7,329.6,174.6,196
    m.pad(0,s['morning'],[55,110],.05); m.pad(s['a1'],s['flip'],[130.8,164.8],.022); m.pad(s['flip'],s['wait'],[87.3,130.8],.035); m.pad(s['wait'],s['morning'],[82.4,123.5],.04)
    m.buzz(1.3); m.buzz(2); m.piano(s['msg']+.3,E_*2,.13); m.piano(s['msg']+.6,A*2,.13)
    def run(a,b,q,g=.92,v=.11):
        t=a;i=0
        while t<b-.3: m.piano(t,q[i%len(q)],v); i+=1; t+=g
    run(s['a1'],s['flip'],[A,Cc,E_,D,Cc,A,G,E_])
    m.thud(s['flip']+1.35)
    for k in range(5): m.heart(s['think']+.2+k*1.05)
    run(s['think']+.5,s['wait'],[Cc,E_,A*2,G*2],1.3,.12); run(s['wait']+.3,s['lock'],[A,E_/2],1.2,.12)
    for k in range(4): m.piano(s['lock']+.7+.375*k,1100,.05,.3)
    m.buzz(s['lock']+2.5,.35); m.thud(s['lock']+2.9)
    run(s['code']+.3,s['morning'],[A,Cc,E_,Cc,A],1.05,.13)
    m.pad(s['morning'],s['receipt'],[174.6,220,261.6],.022); run(s['morning']+.3,s['b1'],[Fq*2,A*2,Cc*2],.7,.09)
    run(s['b1'],s['receipt'],[A,D,Fq*2,E_,D,Cc],1.0,.09)
    m.thud(s['receipt']+.15); m.pad(s['receipt'],s['call'],[73.4,110,174.6],.04); run(s['receipt']+.6,s['call'],[D,Fq*2,A*2,E_*2,D*2],1.25,.12)
    m.ring(s['call']-1.6); run(s['call']+.2,s['silence'],[Fq*2,A*2,Cc*2,E_],.95,.1)
    m.pad(s['silence'],T,[55,82.4,116.5],.05)
    for k in range(4): m.heart(s['silence']+.4+k*.85)
    m.thud(s['c1']); m.piano(s['c1']+.05,116.5,.2); run(s['c1']+.6,s['c4'],[A,Cc,E_,D],1.15,.11)
    for k in range(9): m.heart(s['c4']+.1+k*.8)
    m.thud(s['c4']+1); m.thud(s['shock']); m.piano(s['shock'],116.5,.2); m.piano(s['shock'],A,.14); m.thud(s['end']+.2)
    run(s['end']+.6,T-1,[A,Cc,E_,D,A],.75,.13); return m.out()
if sys.argv[1:]==['test']:
    pick={'open':3.6,'a4':3,'wait':3,'lock':4.6,'code':4,'b1':3,'b2':3.2,'b4':2.6,'receipt':3,'ring':4,'c2':3,'c3':2,'c4':3,'shock':2,'call':2.6,'end':3.5}
    st=0;at=[]
    for n,d,_ in SH:
        if n in pick: at.append(st+pick[n])
        st+=d
    print(st); render(shots,audio,None,at)
else: render(shots,audio,'almessage-alakhir-01.mp4')
