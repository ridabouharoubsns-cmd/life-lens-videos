from engine import *; import random
INK='241A1E'
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=max(1e-3,math.hypot(dx,dy)); m=l1+l2-.5
    if d>m: b=(a[0]+dx/d*m,a[1]+dy/d*m); d=m; dx,dy=b[0]-a[0],b[1]-a[1]
    k=max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))); t=math.atan2(dy,dx)+bend*math.acos(k); return (a[0]+l1*math.cos(t),a[1]+l1*math.sin(t)),b
def limb(c,a,b,bend,w=19,L=88,shoe=None,hand=None):
    e,b=ik(a,b,L,L,bend); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*hx(INK)); c.set_line_width(w); c.move_to(*a); c.line_to(*e); c.line_to(*b); c.stroke(); c.set_source_rgba(1,.9,.85,.2); c.set_line_width(w*.26); c.move_to(a[0]-w*.2,a[1]); c.line_to(e[0]-w*.2,e[1]); c.line_to(b[0]-w*.2,b[1]); c.stroke()
    if hand: ell(c,b[0],b[1],16,16); fill(c,INK)
    if shoe: ell(c,b[0]+15,b[1]-4,34,17); fill(c,INK); ell(c,b[0]+15,b[1]-6,28,12); fill(c,shoe)
    return b
def out(c,col,w=8):
    c.set_source_rgb(*hx(col)); c.fill_preserve(); x0,y0,x1,y1=c.path_extents(); p=C.LinearGradient(x0,y0,x0+(x1-x0)*.9,y1)
    p.add_color_stop_rgba(0,1,1,1,.30); p.add_color_stop_rgba(.42,1,1,1,0); p.add_color_stop_rgba(.58,.16,.05,.22,0); p.add_color_stop_rgba(1,.16,.05,.22,.34); c.set_source(p); c.fill_preserve()
    c.set_line_join(1); c.set_source_rgb(*hx(INK)); c.set_line_width(w); c.stroke()
P={'nabil':dict(top='E8A33D',hat='fez',shoe='C2452D',skin='F9E2BE'),'zaki':dict(top='8A5BB5',hat='straw',shoe='2F8F83',skin='E9BD8E'),
   'thief':dict(top='566079',hat='cap',shoe='3A3A4C',skin='E3C39B',mask=1)}
# ---- looks: mix cut + hair + hat + beard + glasses + size + colours for new people
def _dress(c,k): c.move_to(-34,-70); c.line_to(34,-70); c.curve_to(56,-10,72,40,84,74); c.line_to(-84,74); c.curve_to(-72,40,-56,-10,-34,-70); c.close_path(); out(c,k['top']); c.rectangle(-36,-78,72,16); out(c,k.get('trim','FFF3D6'),5)
def _suit(c,k): c.move_to(-20,-170); c.line_to(20,-170); c.line_to(0,-96); c.close_path(); out(c,'FFFFFF',5); c.move_to(-7,-164); c.line_to(7,-164); c.line_to(9,-108); c.line_to(0,-94); c.line_to(-9,-108); c.close_path(); fill(c,k.get('trim','C2452D')); [(ell(c,0,q,5,5),fill(c,INK)) for q in(-70,-40)]
def _hood(c,k): c.move_to(-24,-172); c.curve_to(-20,-140,20,-140,24,-172); c.set_source_rgb(*hx(k.get('trim','FFF3D6'))); c.set_line_width(12); c.stroke(); rr(c,-26,-62,52,40,12); out(c,k.get('trim','FFF3D6'),5)
def _overall(c,k): c.rectangle(-30,-112,60,122); out(c,k.get('trim','3F6FA8'),6); [(c.move_to(q*24,-112),c.line_to(q*20,-168),c.set_source_rgb(*hx(k.get('trim','3F6FA8'))),c.set_line_width(12),c.stroke()) for q in(-1,1)]
def _apron(c,k): rr(c,-30,-120,60,140,14); out(c,k.get('trim','FFFFFF'),6)
CUT=dict(dress=_dress,suit=_suit,hoodie=_hood,overall=_overall,apron=_apron,plain=lambda c,k:None)
def _hc(k): return k.get('haircol','3A2620')
def _long(c,k,t): w=7*math.sin(t*2.2); c.move_to(-92,-20); c.curve_to(-110,-130,110,-130,94,-20); c.curve_to(110,60,100+w,130,70+w,150); c.line_to(-104+w,150); c.curve_to(-120,90,-100,40,-92,-20); out(c,_hc(k),8)
def _fringe(c,k,t): c.move_to(-90,-14); c.curve_to(-96,-116,96,-116,92,-16); c.curve_to(70,-62,20,-58,-8,-70); c.curve_to(-40,-44,-74,-44,-90,-14); out(c,_hc(k),7)
def _bunb(c,k,t): ell(c,-34,-104,36,34); out(c,_hc(k),7)
def _curlb(c,k,t): [(ell(c,104*math.cos(a),-14+92*math.sin(a),36,36),out(c,_hc(k),7)) for a in[math.pi*(.92+.29*i) for i in range(5)]]
def _curlf(c,k,t): [(ell(c,-62+31*i,-66-14*math.sin(i*math.pi/4),25,24),fill(c,_hc(k))) for i in range(5)]
def _short(c,k,t): c.move_to(-91,-10); c.curve_to(-104,-124,60,-140,92,-34); c.curve_to(60,-66,0,-52,-44,-58); c.curve_to(-70,-50,-78,-30,-91,-10); out(c,_hc(k),7)
def _spike(c,k,t): c.move_to(-88,-22); [c.line_to(-80+i*20,(-122 if i%2 else -78)) for i in range(9)]; c.line_to(88,-24); c.curve_to(50,-62,-50,-62,-88,-22); out(c,_hc(k),7)
def _tails(c,k,t): [(c.save(),c.translate(q*96,-10),c.rotate(q*(-.35+.12*math.sin(t*4))),ell(c,0,52,24,56),out(c,_hc(k),7),ell(c,0,0,13,13),out(c,k.get('trim','E2574C'),5),c.restore()) for q in(-1,1)]
def _veilb(c,k,t): c.move_to(-104,0); c.curve_to(-112,-128,112,-128,106,0); c.curve_to(110,70,84,120,60,132); c.line_to(-76,132); c.curve_to(-104,100,-108,50,-104,0); out(c,_hc(k),8)
def _veilf(c,k,t): c.move_to(-96,10); c.curve_to(-104,-112,104,-112,96,10); c.curve_to(84,-58,40,-70,8,-70); c.curve_to(-40,-70,-80,-54,-96,10); out(c,_hc(k),6)
HAIR=dict(long=(_long,_fringe),bun=(_bunb,_fringe),curly=(_curlb,_curlf),short=(None,_short),spiky=(None,_spike),pigtails=(_tails,_fringe),scarf=(_veilb,_veilf))
HAIR={a:((b[0] or (lambda c,k,t:None)),b[1]) for a,b in HAIR.items()}
def _beanie(c,k,t): c.move_to(-88,-30); c.curve_to(-92,-140,92,-140,88,-30); c.close_path(); out(c,k.get('hatcol','C2452D'),8); rr(c,-96,-50,192,30,14); out(c,'FFF3D6',7); ell(c,0,-118,20,20); out(c,'FFF3D6',6)
def _hard(c,k,t): c.move_to(-82,-40); c.curve_to(-80,-132,80,-132,82,-40); c.close_path(); out(c,k.get('hatcol','F5B82E'),8); rr(c,-100,-52,208,22,11); out(c,k.get('hatcol','F5B82E'),7)
def _chef(c,k,t): [(ell(c,q,-122,38,34),out(c,'FFFFFF',7)) for q in(-40,40,0)]; c.rectangle(-52,-112,104,54); out(c,'FFFFFF',7)
def _crown(c,k,t): c.move_to(-60,-62); c.line_to(-66,-124); c.line_to(-32,-94); c.line_to(0,-134); c.line_to(32,-94); c.line_to(66,-124); c.line_to(60,-62); c.close_path(); out(c,'F5C83A',7)
def _grad(c,k,t): c.rectangle(-52,-96,104,44); out(c,'2B2F4A',7); c.move_to(-104,-96); c.line_to(0,-132); c.line_to(104,-96); c.line_to(0,-62); c.close_path(); out(c,'2B2F4A',7); c.move_to(0,-98); c.line_to(76,-84); c.line_to(76,-40); c.set_source_rgb(*hx('F5C83A')); c.set_line_width(6); c.stroke()
HAT=dict(beanie=_beanie,hardhat=_hard,chef=_chef,crown=_crown,grad=_grad,none=lambda c,k,t:None)
P.update(
 mia=dict(top='E2574C',cut='dress',hair='long',haircol='2B1B1A',hat='none',shoe='F5C83A',skin='F3CBA0'),
 leo=dict(top='3F8FC9',cut='hoodie',hair='spiky',haircol='7A4A24',hat='none',shoe='E2574C',skin='F9DEC0'),
 grandpa=dict(top='7A8F5A',cut='plain',beard='F1F1F1',hair='short',haircol='E4E4E4',hat='none',glasses=1,shoe='6B4A33',skin='F0C9A2'),
 grandma=dict(top='A56BB0',cut='dress',hair='bun',haircol='DADADA',hat='none',glasses=1,shoe='6B4A33',skin='F3D0AE',size=.94),
 amira=dict(top='2F8F83',cut='dress',hair='scarf',haircol='F2A0B5',hat='none',shoe='7A3B5A',skin='E9BD8E'),
 boss=dict(top='2F3B57',cut='suit',hair='short',haircol='1E1A1C',hat='none',shoe='1E1A1C',skin='F3CBA0',size=1.06),
 worker=dict(top='F2F2E8',cut='overall',trim='3F6FA8',hat='hardhat',shoe='8A5A38',skin='C98F62',beard='3A2620'),
 chef=dict(top='FFFFFF',cut='apron',trim='E2574C',hat='chef',shoe='2B2F4A',skin='F3CBA0'),
 kid=dict(top='F5B82E',cut='plain',hair='curly',haircol='2B1B1A',hat='none',shoe='3F8FC9',skin='A86F45',size=.72),
 lila=dict(top='F28BB0',cut='dress',hair='pigtails',haircol='B5622B',hat='none',shoe='8A5BB5',skin='F9DEC0',size=.72),
 sam=dict(top='4FA66A',cut='hoodie',hair='curly',haircol='1E1614',hat='none',shoe='F2F2E8',skin='8A5A3A'),
 king=dict(top='B5303A',cut='suit',trim='F5C83A',beard='8A5A38',hair='short',haircol='8A5A38',hat='crown',shoe='6B2A2A',skin='F3CBA0',size=1.05),
 student=dict(top='5B74C9',cut='plain',hair='short',haircol='3A2620',hat='grad',glasses=1,shoe='1E1A1C',skin='E9BD8E'),
 skier=dict(top='E8803A',cut='hoodie',hat='beanie',hatcol='3F6FA8',shoe='3F6FA8',skin='F9DEC0'))
def fig(c,who,x,y,s=1,face=1,hip=205,lf=(-34,0),rf=(34,0),lh=(-50,120),rh=(50,120),lean=0,tilt=0,mood='smile',t=0,look=0,hold=None,hold2=None):
    """hold / hold2 = drawing in the front / back hand; x,y = ground point; feet from ground point; hands from the shoulder"""
    k=P[who]; br=math.sin(t*2.6+len(who)); hip+=2.5*br; lh=(lh[0],lh[1]+3*br); rh=(rh[0],rh[1]+3*br); tilt+=.025*math.sin(t*1.7+len(who)); s*=k.get('size',1); c.save(); c.translate(x,y); c.save(); c.scale(s,s); [(ell(c,10,5,130-14*i,19-3*i),fill(c,'1A1030',.075)) for i in range(4)]; c.restore(); c.scale(s*face,s)
    hp=(0,-hip); sh=(hp[0]+165*math.sin(lean),hp[1]-165*math.cos(lean)); bd=-1
    limb(c,(hp[0]-8,hp[1]),lf,bd,20,112,k['shoe'])
    A=lambda h:(sh[0]+h[0],sh[1]+22+h[1])
    b1=limb(c,A((-6,0)),A(lh),1,18,86,None,1)
    if hold2: c.save(); c.translate(*b1); hold2(c); c.restore()
    limb(c,(hp[0]+8,hp[1]),rf,bd,20,112,k['shoe'])
    c.save(); c.translate(*hp); c.rotate(lean); c.move_to(-46,14); c.curve_to(-50,-70,-44,-140,-26,-172); c.line_to(26,-172); c.curve_to(44,-140,50,-70,46,14); c.close_path(); out(c,k['top'])
    cut=k.get('cut')
    if cut in CUT: CUT[cut](c,k)
    c.set_source_rgba(*hx('FFF3D6'),0 if cut in CUT else .85); c.set_line_width(6)
    if who=='nabil': c.move_to(0,-165); c.line_to(0,8); c.stroke()
    else:
        for q in(-120,-80,-40): c.move_to(-44,q); c.line_to(44,q); c.stroke()
    c.restore()
    c.save(); c.translate(sh[0]+14*math.sin(lean),sh[1]-88); c.rotate(tilt+lean*.5); HAIR.get(k.get('hair'),(None,))[0] and HAIR[k['hair']][0](c,k,t); ell(c,0,0,92,86); out(c,k['skin'],9); ell(c,-34,-30,30,20); fill(c,'FFFFFF',.35)
    lx=16+look*20
    if k.get('mask'):
        c.save(); ell(c,0,0,87,81); c.clip(); c.rectangle(-100,-34,200,50); fill(c,'2E2A3A'); c.restore()
        for q in(-1,1): ell(c,lx+q*30,-9,18,20); fill(c,'FFFFFF')
    def eye(q,h=17): ell(c,lx+q*30,-8,10,h); fill(c,INK); ell(c,lx+q*30+3,-13,3.5,4); fill(c,'FFFFFF')
    def arc(x,y,w,h,lw=7): c.move_to(x-w,y); c.curve_to(x-w*.4,y+h,x+w*.4,y+h,x+w,y); c.set_source_rgb(*hx(INK)); c.set_line_cap(1); c.set_line_width(lw); c.stroke()
    def brow(q,a,b): c.move_to(lx+q*30-15,a if q<0 else b); c.line_to(lx+q*30+15,b if q<0 else a); c.set_source_rgb(*hx(INK)); c.set_line_width(7); c.stroke()
    bl=(t*.37+len(who)*.2)%1>.95
    if mood in('smile','calm','sad','shame','kind'):
        for q in(-1,1):
            if bl or mood=='calm': arc(lx+q*30,-6,12,9)
            else: eye(q,17 if mood!='shame' else 11)
        if mood in('smile','kind','calm'): arc(lx,28,24,20)
        else: arc(lx,42,18,-14); [brow(q,-34,-46) for q in(-1,1)]
        if mood=='kind': [ (ell(c,lx+q*52,20,14,8),fill(c,'EE7F6A',.5)) for q in(-1,1)]
    elif mood=='laugh':
        for q in(-1,1): arc(lx+q*30,-4,14,-16)
        o=.75+.25*math.sin(t*22); c.move_to(lx-34,20); c.curve_to(lx-30,20+58*o,lx+30,20+58*o,lx+34,20); c.close_path(); out(c,'8E2430',6); ell(c,lx,20+34*o,15,8); fill(c,'F08A7A')
    elif mood=='angry':
        for q in(-1,1): eye(q,13); brow(q,-46,-26)
        o=.6+.4*math.sin(t*19); c.move_to(lx-26,44); c.curve_to(lx-20,44-34*o,lx+20,44-34*o,lx+26,44); c.close_path(); out(c,'8E2430',6)
    elif mood=='shock':
        for q in(-1,1): ell(c,lx+q*32,-10,23,26); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*hx(INK)); c.set_line_width(6); c.stroke(); ell(c,lx+q*32+2,-8,7,8); fill(c,INK); brow(q,-46,-54)
        ell(c,lx,44,15,20); out(c,'8E2430',6)
    elif mood=='hot':
        for q in(-1,1): ell(c,lx+q*30,-6,12,8); fill(c,INK); brow(q,-26,-38)
        ell(c,lx,34,20,15); out(c,'8E2430',6); rr(c,lx-10,36,20,32+4*math.sin(t*8),10); out(c,'F08A7A',5)
        for i in range(4):
            z=(t*.8+i*.27)%1; ell(c,-74+i*48,-40+100*z,7,11); fill(c,'63BDEB',1-z*.6)
    if k.get('hair') in HAIR and HAIR[k['hair']][1]: HAIR[k['hair']][1](c,k,t)
    if k.get('beard'): c.move_to(-62,34); c.curve_to(-50,130,64,140,86,22); c.curve_to(60,62,-20,66,-62,34); out(c,k['beard'],6)
    if k.get('glasses'):
        c.set_source_rgb(*hx(INK)); c.set_line_width(5); [(ell(c,lx+q*30,-8,23,23),c.stroke()) for q in(-1,1)]; c.move_to(lx-7,-8); c.line_to(lx+7,-8); c.stroke()
    if k['hat'] in HAT: HAT[k['hat']](c,k,t)
    elif k['hat']=='fez': c.move_to(-46,-66); c.line_to(-34,-134); c.line_to(34,-134); c.line_to(46,-66); c.curve_to(20,-80,-20,-80,-46,-66); out(c,'C2452D',8); c.move_to(0,-134); c.line_to(-30-6*math.sin(t*4),-120); c.line_to(-40-9*math.sin(t*4),-88); c.set_source_rgb(*hx(INK)); c.set_line_width(5); c.stroke()
    elif k['hat']=='cap': c.move_to(-84,-34); c.curve_to(-84,-128,84,-128,84,-34); c.curve_to(40,-52,-40,-52,-84,-34); out(c,'2E2A3A',8)
    elif k['hat']=='straw': ell(c,0,-60,122,22); out(c,'EBCB7A',8); c.move_to(-54,-64); c.curve_to(-50,-142,50,-142,54,-64); c.close_path(); out(c,'EBCB7A',8); c.move_to(-54,-74); c.line_to(54,-74); c.set_source_rgb(*hx('2F8F83')); c.set_line_width(13); c.stroke()
    c.restore()
    h2=A(rh); 
    if hold: e,h3=ik(A((6,0)),h2,86,86,1); c.save(); c.translate(*h3); hold(c); c.restore()
    limb(c,A((6,0)),h2,1,18,86,None,1); c.restore()
def can(pour=0):
    def f(c):
        c.rotate(.55*pour); rr(c,-10,-6,92,70,10); out(c,'4C8FB8',7); c.move_to(80,30); c.line_to(138,-14); c.set_source_rgb(*hx(INK)); c.set_line_width(20); c.stroke(); c.move_to(80,30); c.line_to(138,-14); c.set_source_rgb(*hx('4C8FB8')); c.set_line_width(9); c.stroke()
    return f
def glass(c): rr(c,-15,-46,34,46,6); out(c,'E3F2D0',6); c.rectangle(-9,-30,22,24); fill(c,'B7862E'); ell(c,2,-36,12,6); fill(c,'4E9A4A')
def pot(c): c.move_to(-34,-8); c.line_to(34,-8); c.line_to(24,46); c.line_to(-24,46); c.close_path(); out(c,'C8693B',7); sprout(c,0,-8,.8)
def drops(c,x,y,t,n=12):
    for i in range(n): z=(t*2.2+i/n)%1; ell(c,x+22*z+9*math.sin(i*7),y+150*z,5,10); fill(c,'63BDEB',.95)
def sprout(c,x,y,g):
    c.save(); c.translate(x,y); c.scale(g,g); c.set_source_rgb(*hx('3F7D3A')); c.set_line_cap(1); c.set_line_width(13); c.move_to(0,0); c.curve_to(6,-30,-6,-60,0,-92); c.stroke()
    for q,h in((-1,-60),(1,-80)): c.save(); c.translate(0,h); c.rotate(q*.55); ell(c,q*36,-8,36,17); out(c,'6DBE4F',6); c.restore()
    c.restore()
LEAF=dict(g=('3F8E45','4FA64E','6CC25F','B6E78E'),o=('B5562A','D9772E','EDA03C','FBD27A'))
def tree(c,x,y,g,t,dry=0,pal='g',fruit=1):
    K=LEAF[pal]; o=9/g**.5; c.save(); c.translate(x,y); c.scale(g,g); c.move_to(-74,8); c.curve_to(-26,-40,-30,-300,-46,-420); c.line_to(46,-420); c.curve_to(28,-300,20,-50,84,8); c.curve_to(40,-4,-30,-4,-74,8); c.close_path(); out(c,'8A5A38',o)
    for i in range(5): c.move_to(-18+9*i,-40-20*i); c.curve_to(-22+9*i,-120,-14+9*i,-190,-20+9*i,-260+12*i); c.set_source_rgba(.22,.12,.08,.35); c.set_line_width(5); c.stroke()
    for a,b in((-46,-560),(120,-540)): c.move_to(0,-360); c.line_to(a,b); c.set_source_rgb(*hx('8A5A38')); c.set_line_width(34); c.stroke()
    B=[(-215,-550,140),(215,-550,140),(-300,-600,95),(300,-610,95),(-125,-690,160),(130,-700,160),(0,-800,145),(0,-570,180)]
    w=lambda i:9*math.sin(t*1.5+i*.8)
    def blob(i,a,b,q,e):
        c.new_sub_path()
        for n in range(37): an=n*math.pi/18; R=(q+e)*(1+.045*math.sin(an*9+i)); (c.line_to if n else c.move_to)(a+w(i)+R*math.cos(an),b+R*math.sin(an))
        c.close_path()
    for i,(a,b,q) in enumerate(B): blob(i,a,b,q,o); fill(c,INK)
    for i,(a,b,q) in enumerate(B): blob(i,a,b,q,0); fill(c,K[0])
    for i,(a,b,q) in enumerate(B): blob(i,a-q*.10,b-q*.12,q*.84,0); fill(c,K[1])
    for i,(a,b,q) in enumerate(B): blob(i,a-q*.2,b-q*.26,q*.56,0); fill(c,K[2],.9)
    for i,(a,b,q) in enumerate(B):
        for n in range(5): an=2.6+n*.45; c.save(); c.translate(a+w(i)+q*.5*math.cos(an)-q*.12,b+q*.5*math.sin(an)-q*.2); c.rotate(an); ell(c,0,0,q*.11,q*.05); fill(c,K[3],.85); c.restore()
    if fruit:
        for i in range(11): a,b=-280+i*56,-610-120*math.sin(i*2.1); ell(c,a+w(i),b,17,17); out(c,'F58A2A',5/g**.5)
    c.restore()
def sky(c,a,b): vgrad(c,a,b,0,1500)
def sun(c,x,y,r,t,h='FFD24A',rays=1):
    c.save(); c.translate(x,y); c.rotate(t*.05)
    for i in range(9):
        c.rotate(math.pi*2/9); p=C.LinearGradient(0,0,r*9,0); p.add_color_stop_rgba(0,1,.96,.7,.17); p.add_color_stop_rgba(1,1,.96,.7,0); c.set_source(p); c.move_to(0,0); c.line_to(r*9,-r*1.1); c.line_to(r*9,r*1.1); c.close_path(); c.fill()
    c.restore()
    glow(c,x,y,r*3.4,h,.55); c.save(); c.translate(x,y); c.rotate(t*.25)
    for i in range(12*rays): c.rotate(math.pi/6); c.move_to(r*1.18,-14); c.line_to(r*1.55,0); c.line_to(r*1.18,14); c.close_path(); fill(c,h)
    c.restore(); p=C.RadialGradient(x-r*.3,y-r*.35,0,x,y,r); p.add_color_stop_rgb(0,1,.97,.72); p.add_color_stop_rgb(1,*hx(h)); ell(c,x,y,r,r); c.set_source(p); c.fill_preserve(); c.set_source_rgb(*hx('E08A2E')); c.set_line_width(8); c.stroke()
def cloud(c,x,y,s,h='FFFFFF'):
    for a,b,q in((-60,14,46),(0,-6,62),(66,14,48),(10,30,56)): ell(c,x+a*s,y+b*s,q*s,q*s); fill(c,'8FB4CF',.55)
    for a,b,r in((-60,0,46),(0,-24,62),(66,0,48),(10,14,56)): ell(c,x+a*s,y+b*s,r*s,r*s); fill(c,h,.95)
def hills(c,far='A9D27E'):
    for yy,am,col,al in((1190,70,'7FA8C9',.55),(1245,48,far,.75)):
        c.move_to(-60,1500); [c.line_to(x,yy-am*math.sin(x*.0052+yy)-am*.4*math.sin(x*.013+yy*.7)) for x in range(-60,1160,24)]; c.line_to(1160,1500); c.close_path(); fill(c,col,al)
def land(c,g,far,line,t=0):
    c.move_to(-50,1330); c.curve_to(200,1220,420,1300,600,1260); c.curve_to(820,1200,980,1290,1140,1250); c.line_to(1140,2000); c.line_to(-50,2000); fill(c,far)
    p=C.LinearGradient(0,1395,0,1920); R=hx(g); p.add_color_stop_rgb(0,*[min(1,v*1.1+.03) for v in R]); p.add_color_stop_rgb(1,*[v*.74 for v in R])
    c.move_to(-60,1405); [c.line_to(x,1402+7*math.sin(x*.011)) for x in range(-60,1180,30)]; c.line_to(1160,2100); c.line_to(-60,2100); c.close_path(); c.set_source(p); c.fill()
def houses(c):
    hills(c)
    for x,w,h,col in((60,150,180,'E9C9A0'),(200,120,130,'D9A06E'),(830,170,170,'E9C9A0'),(980,140,220,'CF8A5C')):
        c.rectangle(x,1330-h,w,h+80); out(c,col,6); rr(c,x+w/2-18,1330-h+40,36,50,18); fill(c,'5A3A34')
def grass(c,col,t=0,fl=1):
    q=random.Random(3)
    for i in range(80):
        y=1425+(i/80)**1.3*480; x=q.randint(-20,1100); k=.5+(y-1425)/420; w=5*math.sin(t*1.8+x*.02)*k
        for a in(-9,0,9): c.move_to(x+a*.5*k,y); c.curve_to(x+a*.6*k,y-14*k,x+a*k+w*.5,y-22*k,x+a*1.5*k+w,y-32*k)
        c.set_source_rgb(*[v*(1.12-.3*(i%3)/2) for v in hx(col)]); c.set_line_cap(1); c.set_line_width(3+2.4*k); c.stroke()
        if fl and i%5==0:
            for b in range(5): ell(c,x+w+8*k*math.cos(b*1.257),y-40*k+8*k*math.sin(b*1.257),6*k,6*k); fill(c,('FFFFFF','FFD6E8','FFF0A6')[i%3])
            ell(c,x+w,y-40*k,4.5*k,4.5*k); fill(c,'F2A93B')
def cracks(c,a):
    r=random.Random(8); c.set_source_rgba(*hx('8A4B26'),a); c.set_line_width(6)
    for i in range(26):
        x,y=r.randint(-20,1080),r.randint(1430,1900); c.move_to(x,y)
        for j in range(3): x+=r.randint(18,70); y+=r.randint(-34,34); c.line_to(x,y)
        c.stroke()
walk=lambda t,v=8:dict(lf=(46*math.sin(t*v),-max(0,26*math.cos(t*v))),rf=(-46*math.sin(t*v),-max(0,-26*math.cos(t*v))))
GY=1580
# sounds
class Fx(Mix):
    def pluck(s,t,f,v=.2,d=1.1):
        n=int(SR/f); rng=np.random.default_rng(int(f)); b=rng.uniform(-1,1,n); b=np.convolve(np.r_[b,b[:3]],np.ones(4)/4,'valid')[:n]; N=int(d*SR); o=np.empty(N); 
        for i in range(0,N,n): q=min(n,N-i); o[i:i+q]=b[:q]; b=.992*.5*(b+np.roll(b,1))
        s.add(t,v*o*np.minimum(1,(N-np.arange(N))/2000))
    def noise(s,t,d,lo,hi,v,am=0):
        N=int(d*SR); z=np.fft.rfft(np.random.default_rng(int(t*50)).normal(size=N)); f=np.fft.rfftfreq(N,1/SR); z[(f<lo)|(f>hi)]=0; y=np.fft.irfft(z,N); y/=y.std()+1e-9; x=np.arange(N)/SR
        if am: y*=.6+.4*np.sin(2*np.pi*am*x)
        s.add(t,v*y*np.minimum(1,x/min(.3,d/4))*np.minimum(1,(d-x)/min(.4,d/3)))
    def step(s,t): s.noise(t,.07,120,900,.12)
    def pop(s,t,f=500,v=.25):
        x=np.arange(int(.14*SR))/SR; s.add(t,v*np.sin(2*np.pi*(f*x+f*4*x*x))*np.exp(-22*x)*np.minimum(1,x/.003))
    def laugh(s,t,n=7,f=300,v=.2):
        for i in range(n):
            x=np.arange(int(.115*SR))/SR; g=f*(1.18-.05*i)*(1-.9*x); ph=2*np.pi*np.cumsum(g)/SR; y=sum(np.sin(k*ph)*np.exp(-((k*f-850)/520)**2) for k in range(1,9)); y+=.12*np.random.default_rng(i).normal(size=len(x)); s.add(t+i*.17,v*y*np.sin(np.pi*x/.115)**.7)
    def bird(s,t):
        for i in range(3): x=np.arange(int(.09*SR))/SR; s.add(t+i*.13,.05*np.sin(2*np.pi*(2700*x+300*np.sin(2*np.pi*22*x)/22))*np.sin(np.pi*x/.09))
    def rise(s,t,d,a,b,v=.1): x=np.arange(int(d*SR))/SR; s.add(t,v*np.sin(2*np.pi*(a*x+(b-a)*x*x/(2*d)))*np.sin(np.pi*x/d))
    def chime(s,t):
        for i,f in enumerate((1047,1319,1568,2093)): x=np.arange(int(1.2*SR))/SR; s.add(t+i*.08,.07*np.sin(2*np.pi*f*x)*np.exp(-4*x))

def fall(c,t,cols,n=26,v=150,sz=13):
    q=random.Random(11)
    for i in range(n): x0,ph=q.randint(0,1080),q.random()*2000; y=(ph+t*v*(.7+q.random()*.6))%2000-40; x=(x0+60*math.sin(t*1.3+i)-t*40)%1140-30; c.save(); c.translate(x,y); c.rotate(t*2+i); c.scale(1,.35+.65*abs(math.sin(t*2.3+i))); ell(c,0,0,sz,sz*.55); fill(c,cols[i%len(cols)],.92); c.restore()
def rain(c,t,n=110):
    q=random.Random(5); c.set_line_cap(1)
    for i in range(n): x0,ph,z=q.randint(-100,1200),q.random()*2000,.5+q.random()*.7; y=(ph+t*1900*z)%2050-60; x=x0-y*.12; c.move_to(x,y); c.line_to(x-7*z,y+58*z); c.set_source_rgba(.8,.92,1,.5*z); c.set_line_width(4*z); c.stroke()
    for i in range(16): z=(t*2.4+i*.37)%1; x,y=q.randint(0,1080),q.randint(1450,1880); ell(c,x,y,30*z,8*z); c.set_source_rgba(.85,.95,1,.7*(1-z)); c.set_line_width(4); c.stroke()
def butterfly(c,x,y,t,col):
    f=abs(math.sin(t*13)); c.save(); c.translate(x+70*math.sin(t*.9),y+34*math.sin(t*1.7)); c.rotate(.25*math.sin(t))
    for q in(-1,1): c.save(); c.scale(q*(.25+.75*f),1); ell(c,17,-9,17,14); out(c,col,4); ell(c,13,11,12,10); out(c,col,4); c.restore()
    ell(c,0,0,4,15); fill(c,INK); c.restore()
def vign(c,a=.26):
    p=C.RadialGradient(540,960,620,540,960,1250); p.add_color_stop_rgba(0,.05,.02,.12,0); p.add_color_stop_rgba(1,.05,.02,.12,a); c.set_source(p); c.paint()
def hd(SH,audio,out_,only=None,fps=60,X=.32):
    st=[0]
    for d,_ in SH: st.append(st[-1]+d)
    T=st[-1]; nz=np.random.default_rng(2).integers(0,3,(H,W,1),dtype=np.uint8).repeat(3,2)
    def shot(i,u):
        b=np.zeros((H,W,4),np.uint8); sf=C.ImageSurface.create_for_data(memoryview(b).cast('B'),C.FORMAT_ARGB32,W,H); c=C.Context(sf); c.save(); SH[i][1](c,u,SH[i][0]); c.restore(); c.identity_matrix(); vign(c); sf.flush(); return cv2.cvtColor(b,cv2.COLOR_BGRA2RGB)
    def fr(t):
        i=max(j for j in range(len(SH)) if st[j]<=t+1e-6); u=t-st[i]; f=shot(i,u)
        if i and u<X: k=ez(u/X); f=cv2.addWeighted(shot(i-1,u+SH[i-1][0]),1-k,f,k,0)
        if t>T-.4: f=cv2.convertScaleAbs(f,alpha=max(0,(T-t)/.4))
        return cv2.add(f,nz)
    if only:
        im=[cv2.resize(fr(t),(432,768),interpolation=3) for t in only]; im+=[im[0]*0]*(-len(im)%4 if len(im)>4 else 0); rows=[np.hstack(im[i:i+4]) for i in range(0,len(im),4)]; Image.fromarray(np.vstack(rows)).resize((1296,576*len(rows))).save(out_); return
    au=audio(T,st); w=wave.open('a.wav','wb'); w.setparams((2 if au.ndim==2 else 1,2,44100,0,'NONE','')); w.writeframes((au*32767).astype('<i2').tobytes()); w.close()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {fps} -i - -i a.wav -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(round(T*fps)): p.stdin.write(fr(i/fps).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename('tmp.mp4',out_)
# ---- natural motion helpers (u = seconds since the move starts, d = its length)
def ein(u,d): k=cl(u/d); return k*k*k                       # speeds up: falling, starting to run
def eout(u,d): k=1-cl(u/d); return 1-k*k*k                  # slows down: arriving, reaching
def back(u,d,s=1.7): k=cl(u/d)-1; return k*k*((s+1)*k+s)+1  # goes a little past the end, then settles
def spring(u,d,n=2.5): k=cl(u/d); return 1 if k>=1 else 1-math.exp(-5*k)*math.cos(2*math.pi*n*k)
def bounce(u,d):
    k=cl(u/d)
    for a,b in((1/2.75,0),(2/2.75,1.5),(2.5/2.75,2.25),(1.01,2.625)):
        if k<a: k-=b/2.75; return 7.5625*k*k+(0,.75,.9375,.984375)[(0,1.5,2.25,2.625).index(b)]
    return 1
def antic(u,d,a=.18): k=cl(u/d); return -a*math.sin(math.pi*k/.3) if k<.3 else back(k-.3,.7)  # small move the other way first
def jump(u,d,h):
    """returns (height above ground, hip change): crouch, leap, land heavy, recover"""
    k=cl(u/d)
    if k<.2: return 0,-55*ez(k/.2)
    if k<.75: q=(k-.2)/.55; return h*4*q*(1-q),18*math.sin(math.pi*q)
    return 0,-48*math.sin(math.pi*(k-.75)/.25)
def lag(f,u,s=.08): return f(max(0,u-s))                    # hands and head follow the body a moment later
def cam(c,u,d,z0=1,z1=1.12,x=540,y=1350): z=z0+(z1-z0)*ez(u/d); c.translate(x,y); c.scale(z,z); c.translate(-x,-y)
def shake(c,u,a=16): e=a*math.exp(-6*u) if u>=0 else 0; c.translate(e*math.sin(u*70),e*math.cos(u*55))

# ---- props added with videos 02 and 03
def tune(m,t,end,ch,b,v=.17):
    """plucked chords from t to end; ch = list of 3-note chords, b = seconds per note"""
    i=0
    while t<end-.2:
        q=ch[(i//8)%len(ch)]; m.pluck(t,q[(0,2,1,2,0,2,1,2)[i%8]]*(1 if i%8 else .5),v*(1.2 if i%4==0 else .8)); i+=1; t+=b
def bark(m,t,v=.34):
    for o,g in((0,1),(.24,.85)):
        x=np.arange(int(.17*SR))/SR; f=(430-900*x)*g; ph=2*np.pi*np.cumsum(f)/SR; y=sum(np.sin(k*ph)/k**.8 for k in range(1,7))+.5*np.random.default_rng(int(t*9)).normal(size=len(x)); m.add(t+o,v*.4*y*np.minimum(1,x/.008)*np.exp(-15*x))
def whine(m,t,v=.06):
    x=np.arange(int(.7*SR))/SR; f=760+170*np.sin(np.pi*x/.7)-160*x; ph=2*np.pi*np.cumsum(f)/SR; m.add(t,v*(np.sin(ph)+.3*np.sin(2*ph))*np.sin(np.pi*x/.7))
def crickets(m,a,b,v=.012):
    x=np.arange(int((b-a)*SR))/SR; g=(np.sin(2*np.pi*17*x)>.1)*((x%1.1)<.5); g=np.convolve(g,np.ones(200)/200,'same'); m.add(a,v*np.sin(2*np.pi*4300*x)*g)
def pill(c,s,a=1,y=176,sz=88):
    if a<=0: return
    w=spr(s,sz,'FFFFFF',900,True)[1]+90; rr(c,540-w/2,y,w,sz*1.6,50); c.set_source_rgba(.06,.09,.12,.72*a); c.fill(); text(c,s,sz,540,y-8,'FFFFFF',a,900,ltr=True)
def moral(c,u,l1,l2):
    """end panel; call after c.identity_matrix(); u = seconds since it should start"""
    a=ez(u/.5); rr(c,60,230,960,330,46); c.set_source_rgba(.06,.09,.12,.78*a); c.fill(); text(c,l1,80,540,265,'FFF3D6',a,900,ltr=True); text(c,l2,80,540,385,'FFD24A',ez((u-.7)/.5),900,ltr=True); b=ez((u-1.3)/.5); rr(c,390,584,300,96,44); c.set_source_rgba(.06,.09,.12,.5*b); c.fill(); text(c,'Life Lens',56,540,574,'FFFFFF',ez((u-1.3)/.5),800,ltr=True)
def bubble(c,s,x,y,u,tx=0,sz=60):
    """speech bubble centred on x,y with the tail tip tx px to the side, below"""
    k=back(u,.35)
    if u<=0 or k<.03: return
    w=spr(s,sz,INK,800,True)[1]+60; h=sz*1.9; c.save(); c.translate(x,y); c.scale(k,k); rr(c,-w/2,-h/2,w,h,40); out(c,'FFFFFF',7); c.move_to(tx*.4-22,h/2-5); c.line_to(tx,h/2+52); c.line_to(tx*.4+26,h/2-5); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*hx(INK)); c.set_line_width(7); c.stroke(); text(c,s,sz,0,-h/2+2,INK,1,800,ltr=True); c.restore()
def heart(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(0,22); c.curve_to(-46,-8,-22,-40,0,-14); c.curve_to(22,-40,46,-8,0,22); c.close_path(); fill(c,'E8506A',a); c.restore()
def puff(c,x,y,u,n=7,col='E9DCC2',d=.7):
    """dust at an impact, u = seconds since it"""
    if 0<u<d:
        for i in range(n): a=math.pi*(1+i/(n-1)); k=eout(u,d); ell(c,x+110*k*math.cos(a),y+45*k*math.sin(a),22*(1-k)+6,18*(1-k)+5); fill(c,col,.8*(1-k))
def block(c,x,y,w,h,i=0):
    """stone, x,y = bottom centre"""
    r=random.Random(i); rr(c,x-w/2+2,y-h+2,w-4,h-4,18); out(c,('B9B4AC','A9A59F','C4BCAE')[i%3],7)
    for _ in range(4): ell(c,x+r.uniform(-.3,.3)*w,y-h*r.uniform(.25,.8),5,3.5); fill(c,'6F6A66',.5)
def water(c,y,t,a=.86,cols=('3F7FA6','27506F')):
    for o,al,dy in((0,.5,-13),(1.7,1,0)):
        c.move_to(-400,2300); [c.line_to(x,y+dy+10*math.sin(x*.012+t*2.4+o)+5*math.sin(x*.031-t*3.1)) for x in range(-400,1700,20)]; c.line_to(1700,2300); c.close_path(); p=C.LinearGradient(0,y,0,y+600); p.add_color_stop_rgba(0,*hx(cols[0]),a*al); p.add_color_stop_rgba(1,*hx(cols[1]),min(1,a*al+.08)); c.set_source(p); c.fill()
    c.set_line_cap(1)
    for i in range(14): x=(i*173+t*40)%1700-300; yy=y+40+i*37%420; c.move_to(x,yy); c.curve_to(x+20,yy-8,x+44,yy-8,x+64,yy); c.set_source_rgba(1,1,1,.3); c.set_line_width(5); c.stroke()
def stars(c,t,n=60):
    r=random.Random(4)
    for i in range(n): x,y=r.randint(0,1080),r.randint(0,1050); ell(c,x,y,3+2*r.random(),3+2*r.random()); fill(c,'FFF6D8',.45+.45*math.sin(t*2+i))
def moon(c,x,y,r): glow(c,x,y,r*3.2,'FFF3C4',.4); ell(c,x,y,r,r); out(c,'FFF1C2',6); [(ell(c,x+a*r,y+b*r,q*r,q*r),fill(c,'E5D39B',.7)) for a,b,q in((-.35,-.2,.2),(.3,.3,.16),(.2,-.45,.11))]
def bread(c,x=0,y=0,s=1,half=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if half: c.move_to(-4,-26); c.curve_to(60,-30,62,26,-4,26); c.line_to(6,12); c.line_to(-6,0); c.line_to(6,-12); c.close_path(); out(c,'E2A55A',6); c.move_to(20,-14); c.line_to(30,10); c.set_source_rgb(*hx('B9762F')); c.set_line_width(5); c.stroke()
    else:
        ell(c,0,0,60,27); out(c,'E2A55A',6); c.set_source_rgb(*hx('B9762F')); c.set_line_width(5)
        for q in(-26,0,26): c.move_to(q-7,-14); c.line_to(q+7,10); c.stroke()
    c.restore()
DOG=dict(stand=((-70,-118),(55,-122),(112,-196),(48,0),(74,0),(-84,0),(-58,0)),sit=((-42,-54),(34,-128),(78,-212),(40,0),(64,0),(-6,0),(16,0)),
  lie=((-70,-48),(46,-46),(116,-56),(104,-8),(126,-6),(-34,-6),(-12,-6)),low=((-70,-98),(50,-96),(112,-112),(56,0),(82,0),(-84,0),(-58,0)),bark=((-74,-104),(52,-128),(116,-206),(66,0),(92,0),(-92,0),(-66,0)))
def dog(c,x,y,s=1,face=1,pose='stand',pose2=None,k=0,t=0,mood='happy',wag=1,run=0,ear=0,mouth=0,hold=None,col=None):
    """col=(body,dark,ear). x,y ground point. Pose blends to pose2 by k. mood happy|sad|alert|sleep; run = gait phase; ear 0 hangs, 1 up; mouth 0..1"""
    A,B=DOG[pose],DOG[pose2 or pose]; R,S,Hd,f1,f2,b1,b2=[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k) for a,b in zip(A,B)]
    if run:
        g=lambda p,o:(p[0]+42*math.sin(run+o),p[1]-max(0,30*math.cos(run+o))); f1,f2,b1,b2=g(f1,0),g(f2,.7),g(b1,3.1),g(b2,3.8); z=9*math.sin(run*2); R=(R[0],R[1]+z); S=(S[0],S[1]-z); Hd=(Hd[0],Hd[1]-z*.6)
    b=2.5*math.sin(t*3); S=(S[0],S[1]+b*.5); Hd=(Hd[0],Hd[1]+b)
    c.save(); c.translate(x,y); c.scale(s*face,s); [(ell(c,5,4,135-14*i,16-3*i),fill(c,'1A1030',.075)) for i in range(4)]
    c.set_line_cap(1); c.set_line_join(1); F_,D,E_=col or ('D39A5B','B97C42','8F5A2E')
    def line(pts,w,col): c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.set_source_rgb(*hx(col)); c.set_line_width(w); c.stroke()
    def leg(a,p,bd,col): e,p=ik(a,p,64,64,bd); line((a,e,p),35,INK); line((a,e,p),21,col); ell(c,p[0]+7,p[1]-7,20,12); out(c,'FFF0D6',6)
    lg=lambda i:((S[0]-4,S[1]+18),(f1,f2)[i],1) if i<2 else ((R[0],R[1]+12),(b1,b2)[i-2],-1)
    w=.5*math.sin(t*16)*wag; ta=(-2.2 if mood!='sad' else 2.6)+w; tp=(R[0]-28+70*math.cos(ta)*(1 if mood!='sad' else .7),R[1]-14+76*math.sin(ta)); q0=(R[0]-26,R[1]-10)
    for wd,col in((32,INK),(19,D)): c.move_to(*q0); c.curve_to(q0[0]-34,q0[1]-6,tp[0]-12,tp[1]+20,*tp); c.set_source_rgb(*hx(col)); c.set_line_width(wd); c.stroke()
    leg(*lg(0),D); leg(*lg(2),D)
    N=(Hd[0]-14,Hd[1]+16); line((R,S),104,INK); line((S,N),74,INK); line((R,S),88,F_); line((S,N),58,F_); line(((R[0]+6,R[1]+27),(S[0]-6,S[1]+27)),24,mix(F_,'FFFFFF',.35)); line(((R[0]-6,R[1]-26),(S[0]-20,S[1]-26)),9,mix(F_,'FFFFFF',.2))
    line((R,R),62,F_); leg(*lg(1),F_); leg(*lg(3),F_)
    c.save(); c.translate(*Hd); c.rotate(-.12*mouth); hx_=0
    if mouth>.05: c.move_to(20,24); c.line_to(74,26+26*mouth); c.line_to(30,46+16*mouth); c.close_path(); out(c,'8E2430',7)
    ell(c,0,0,54,50); out(c,F_,8); ell(c,46,14,36,23); out(c,'FFF0D6',7); ell(c,40,8,24,18); fill(c,'FFF0D6'); ell(c,76,2,12,10); fill(c,INK); ell(c,73,-1,3.5,3); fill(c,'FFFFFF')
    if mood=='sleep': c.move_to(8,-8); c.curve_to(14,0,26,0,32,-8); c.set_source_rgb(*hx(INK)); c.set_line_width(6); c.stroke()
    else:
        ell(c,20,-12,10,14 if mood!='alert' else 16); fill(c,INK); ell(c,23,-17,4,4.5); fill(c,'FFFFFF')
        if mood!='happy': a_,b_=((-34,-44) if mood=='sad' else (-46,-32)); c.move_to(8,a_); c.line_to(34,b_); c.set_source_rgb(*hx(INK)); c.set_line_width(6); c.stroke()
    if mood=='happy' and mouth<=.05: ell(c,50,40,9,15+3*math.sin(t*9)); out(c,'F08A7A',5)
    if hold: c.save(); c.translate(66,30); hold(c); c.restore()
    c.translate(-22,-26); c.rotate(.25-2.35*ear+.05*math.sin(t*2.5)); c.move_to(-16,-8); c.curve_to(-44,28,-30,74,-6,72); c.curve_to(18,66,20,20,16,-8); c.close_path(); out(c,E_,7); c.restore()
    line(((S[0]+4,S[1]-30),(S[0]+30,S[1]+4)),0.1,D); c.restore()

# ---- more places (each fills the frame; people stand near GY)
def city(c,t,night=0):
    sky(c,*(('141A3C','3E4E86') if night else ('7EC4EA','F6E7CF'))); (stars(c,t),moon(c,830,540,70)) if night else sun(c,860,500,74,t)
    q=random.Random(4)
    for L,col in((0,'2A3560' if night else 'A9BFD0'),(1,'1D2547' if night else '7C95AC')):
        x=-40
        while x<1100:
            w,h=q.randint(110,190),q.randint(300,680)-L*140; c.rectangle(x,1410-h,w,h+10); fill(c,col)
            for a in range(int(w//44)):
                for b in range(int(h//64)): c.rectangle(x+16+a*42,1430-h+b*62,20,30); fill(c,('FFD777' if q.random()<.45 else col) if night else 'DCEAF2',.9)
            x+=w+12
    c.rectangle(-40,1400,1200,90); fill(c,'5A6072' if night else 'C9C4BC'); c.rectangle(-40,1484,1200,600); fill(c,'2B2E3E' if night else '6E7280')
    for i in range(7): c.rectangle(i*200-60,1770,110,14); fill(c,'F5E9C8',.8)
def beach(c,t):
    sky(c,'4FB6E8','FCE9C9'); sun(c,220,330,84,t); cloud(c,(t*12+500)%1300-100,420,1); c.rectangle(-20,1060,1140,420); fill(c,'2F8FC2')
    for i in range(6): y=1090+i*58; c.move_to(-30,y); [c.line_to(x,y+8*math.sin(x*.02+t*2+i)) for x in range(-30,1120,24)]; c.set_source_rgba(1,1,1,.35); c.set_line_width(6); c.stroke()
    c.move_to(-30,2000); [c.line_to(x,1420+16*math.sin(x*.012+t*.8)) for x in range(-30,1130,24)]; c.line_to(1120,2000); c.close_path(); fill(c,'F2D9A0')
def snow(c,t,falling=1):
    sky(c,'9CC4E4','EEF5FA')
    for a,b,h in((-100,620,820),(420,1200,960),(200,840,620)): c.move_to(a,1420); c.line_to((a+b)/2,1420-h); c.line_to(b,1420); c.close_path(); fill(c,'8AA5C0'); m=(a+b)/2; y=1420-h; c.move_to(m,y); c.line_to(m+(b-m)*.32,y+h*.32); c.line_to(m+30,y+h*.24); c.line_to(m-20,y+h*.34); c.line_to(m-(m-a)*.3,y+h*.3); c.close_path(); fill(c,'FFFFFF')
    p=C.LinearGradient(0,1400,0,1920); p.add_color_stop_rgb(0,1,1,1); p.add_color_stop_rgb(1,.78,.87,.95); c.move_to(-20,1420); c.curve_to(300,1360,700,1450,1100,1390); c.line_to(1100,2000); c.line_to(-20,2000); c.close_path(); c.set_source(p); c.fill(); falling and fall(c,t,('FFFFFF',),60,170,9)
def room(c,wall='F3DDB8',floor='B57E4E',night=0):
    sky(c,wall,wall); c.rectangle(-20,1420,1140,600); fill(c,floor); [(c.rectangle(-20,1420+i*84,1140,5),fill(c,'000000',.12)) for i in range(7)]; c.rectangle(-20,1392,1140,30); fill(c,'FFFFFF',.7)
    c.rectangle(640,560,320,380); out(c,'1B2550' if night else '9AD3F0',16); c.move_to(800,560); c.line_to(800,940); c.move_to(640,750); c.line_to(960,750); c.set_source_rgb(*hx(INK)); c.set_line_width(10); c.stroke(); night and (c.set_source_rgba(.05,.07,.25,.35),c.paint())
def forest(c,t): sky(c,'8FCFC2','E9F5D8'); [tree(c,x,1430,z,t+i,0,'g',0) for i,(x,z) in enumerate(((60,.8),(330,.62),(620,.86),(900,.68),(1060,.9)))]; c.rectangle(-20,1410,1140,600); fill(c,'5E9A4A'); grass(c,'3F7D3A',t)

# ---- added with videos 04, 05, 06: people, helpers, places, props, instruments
P.update(
 vince=dict(top='6C7078',cut='suit',trim='3FA0A8',hair='short',haircol='C98A3A',hat='none',shoe='2B2F4A',skin='F9DEC0'),
 samsuit=dict(top='2F5D8A',cut='suit',trim='E2574C',hair='curly',haircol='1E1614',hat='none',shoe='1E1A1C',skin='8A5A3A'),
 noah=dict(top='3E5C8A',cut='hoodie',trim='E9D8B4',beard='F4F4F4',hat='beanie',hatcol='C2452D',shoe='5A3A28',skin='F0C9A2'),
 baker=dict(top='D9A066',cut='apron',trim='FFFFFF',hat='chef',beard='5A3320',shoe='7A3B2A',skin='E9BD8E',size=1.03),
 leo2=dict(top='3FA07A',cut='hoodie',trim='FFD24A',hair='spiky',haircol='B5622B',hat='none',shoe='E2574C',skin='F9DEC0',size=.84))
L=lambda a,b,k:a+(b-a)*k
def zm(c,z,x,y): c.translate(x,y); c.scale(z,z); c.translate(-x,-y)
def go(x0,x1,u,d,s=.9):
    """walk from x0 to x1 in d seconds without sliding feet: returns x and the lf/rf dict for fig"""
    k=cl(u/d); x=L(x0,x1,k); a=ez(u/.15)*ez((d-u)/.25); p=abs(x-x0)/(46*s); g=lambda q,r:(L(r,46*math.sin(q),a),-max(0,28*math.cos(q))*a); return x,dict(lf=g(p,-34),rf=g(p+math.pi,34))
def stroke(c,col,w): c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(*hx(col)); c.set_line_width(w); c.stroke()
def bar(c,x0,y0,x1,y1,w,col): c.move_to(x0,y0); c.line_to(x1,y1); stroke(c,INK,w+8); c.move_to(x0,y0); c.line_to(x1,y1); stroke(c,col,w)
def tint(c,h,a): c.set_source_rgba(*hx(h),a); c.paint()
def think(c,x,y,r,u,f,tx,ty):
    """round thought picture; f(c) draws a normal 1080x1920 scene; tx,ty = the head it belongs to"""
    k=back(u,.45)
    if u<=0 or k<.03: return
    for i,q in enumerate((.18,.36,.52)): ell(c,L(tx,x,q),L(ty,y,q),(11+7*i)*k,(11+7*i)*k); out(c,'FFFFFF',6)
    c.save(); c.translate(x,y); c.scale(k,k); ell(c,0,0,r+16,r+16); out(c,'FFFFFF',8); ell(c,0,0,r,r); c.clip(); z=r/330; c.scale(z,z); c.translate(-540,-1400); f(c); c.restore()
def umbrella(c,col='E2574C',op=1,r=165,h=265):
    """grip at 0,0; op 0 folded, 1 open (leans back over the holder: hold it with the hand about 125 forward)"""
    if op==1: c.rotate(-.2)
    c.move_to(0,-h); c.line_to(0,34); c.curve_to(0,62,-34,62,-32,34); stroke(c,INK,11)
    w=L(20,r,op); y=-h+L(150,42,op); c.move_to(0,-h-26); c.line_to(0,-h); stroke(c,INK,9)
    c.move_to(-w,y); c.curve_to(-w*.9,-h-60*op,w*.9,-h-60*op,w,y); n=4
    for i in range(n): x=w-2*w*i/n; c.curve_to(x-w*.12,y-20*op,x-w*.38,y-20*op,x-2*w/n,y)
    c.close_path(); out(c,col,8)
    if op>.5:
        for q in(-.5,0,.5): c.move_to(0,-h-8); c.curve_to(w*q*.9,-h-6,w*q*1.05,y-40,w*q,y-3); c.set_source_rgba(.1,.05,.1,.4); c.set_line_width(5); c.stroke()
def rainy(c,t,dry=(),n=120):
    """rain that stays out from under umbrellas: dry = [(x,y,half width)]"""
    c.save(); c.set_fill_rule(1); c.rectangle(-600,-600,2400,3400)
    for x,y,w in dry: c.move_to(x-w,y); c.curve_to(x-w,y-70,x+w,y-70,x+w,y); c.line_to(x+w*.8,1640); c.line_to(x-w*1.1,1640); c.close_path()
    c.clip(); rain(c,t,n); c.restore(); c.set_fill_rule(0)
    for x,y,w in dry:
        for i in range(7): z=(t*3+i*.37)%1; q=-1+2*((i*.618)%1); ell(c,x+q*w*.9,y-75+45*q*q-26*z,5,4); fill(c,'DDF1FF',.9*(1-z))
def lamp(c,x,y,on=1):
    if on: glow(c,x+70,y-640,330,'FFD98A',.5); c.move_to(x+40,y-640); c.line_to(x+100,y-640); c.line_to(x+300,y); c.line_to(x-160,y); c.close_path(); c.set_source_rgba(1,.87,.55,.13); c.fill()
    bar(c,x,y,x,y-660,14,'46506A'); c.move_to(x,y-650); c.curve_to(x,y-700,x+60,y-700,x+70,y-668); stroke(c,INK,20); c.move_to(x+30,y-640); c.line_to(x+48,y-676); c.line_to(x+92,y-676); c.line_to(x+110,y-640); c.close_path(); out(c,'FFE39A' if on else 'D8DDE4',7); rr(c,x-24,y-26,48,28,8); out(c,'46506A',7)
def street(c,t,m='night'):
    """city with a pavement people stand on (GY) and a road in front. m: night | day | dusk"""
    c.save(); city(c,t,m=='night')
    if m=='dusk': tint(c,'E8804A',.28)
    pv,ed,rd=dict(night=('59617F','8890AE','262A3E'),day=('D9D2C4','F3EDE0','6E7280'),dusk=('A08C8C','CDB8AE','4E4A5E'))[m]
    c.rectangle(-400,1396,1900,290); fill(c,pv)
    for i in range(14): x=-300+i*140; c.move_to(x+60,1396); c.line_to(x-20,1660); c.set_source_rgba(0,0,0,.16); c.set_line_width(5); c.stroke()
    c.rectangle(-400,1500,1900,5); fill(c,'000000',.14); c.rectangle(-400,1660,1900,34); fill(c,ed); c.rectangle(-400,1694,1900,800); fill(c,rd); [(c.rectangle(-300+i*260,1838,150,16),fill(c,'F5E9C8',.75)) for i in range(8)]
    c.restore()
def puddle(c,x,y,w,t): ell(c,x,y,w,w*.17); fill(c,'8FB6E0',.6); ell(c,x-w*.2,y-3,w*.45,w*.05); fill(c,'FFFFFF',.35)
def bench(c,x,y,w=250): [bar(c,x+q*w*.36,y,x+q*w*.36,y-66,14,'46506A') for q in(-1,1)]; rr(c,x-w/2,y-164,w,34,10); out(c,'B5743F',7); [bar(c,x+q*w*.36,y-80,x+q*w*.36,y-134,8,'46506A') for q in(-1,1)]; rr(c,x-w/2-8,y-84,w+16,26,10); out(c,'C98A4E',7)
def busstop(c,x,y): bar(c,x,y,x,y-520,12,'8890AE'); rr(c,x-66,y-620,132,132,24); out(c,'2F6FC0',8); text(c,'BUS',52,x,y-612,'FFFFFF',1,900,ltr=True)
def car(c,x,y,t,col='F0B93A'):
    glow(c,x-250,y-90,200,'FFF0B0',.6); c.move_to(x-230,y-40); c.curve_to(x-240,y-130,x-190,y-140,x-120,y-146); c.curve_to(x-80,y-236,x-70,y-240,x-30,y-240); c.line_to(x+50,y-240); c.curve_to(x+90,y-240,x+100,y-230,x+130,y-146); c.curve_to(x+220,y-140,x+232,y-110,x+226,y-40); c.close_path(); out(c,col,9)
    c.move_to(x-92,y-146); c.curve_to(x-64,y-214,x-20,y-214,x-6,y-214); c.line_to(x-6,y-146); c.close_path(); out(c,'BFE3F2',6); c.move_to(x+12,y-214); c.curve_to(x+64,y-214,x+80,y-196,x+100,y-146); c.line_to(x+12,y-146); c.close_path(); out(c,'BFE3F2',6); ell(c,x-218,y-96,16,18); out(c,'FFF3B8',6)
    for q in(-130,130):
        ell(c,x+q,y-34,46,46); out(c,'2B2B33',8); c.save(); c.translate(x+q,y-34); c.rotate(-t*14); ell(c,0,0,22,22); out(c,'CDD3DA',5); bar(c,-14,0,14,0,3,'8A929C'); c.restore()
def splash(c,x,y,u,s=1,d=.9,n=22,col='9FD0F2'):
    if 0<u<d:
        r=random.Random(3)
        for i in range(n): vx=r.uniform(-260,260); vy=r.uniform(500,1050); ell(c,x+vx*u*s,y-(vy*u-1500*u*u)*s,r.uniform(8,20)*s*(1-u/d*.5),r.uniform(9,22)*s*(1-u/d*.5)); fill(c,col,.9)
def paper(c,wet=0,s=1):
    c.save(); c.scale(s,s); c.rotate(-.1); c.move_to(-34,-92); c.line_to(34,-92+6*wet); c.line_to(36-10*wet,0); c.line_to(0,4+14*wet); c.line_to(-36+6*wet,-2); c.close_path(); out(c,'FFFFFF' if not wet else 'CFE0EA',6); c.save(); c.get_matrix().as_tuple()[0]<0 and c.scale(-1,1); text(c,'CV',34,0,-100,'2F5D8A',1,900,ltr=True); c.restore()
    for i in range(3): bar(c,-20,-38+13*i,20-8*(i%2),-38+13*i+3*wet*(i%2),0,'888888') if 0 else (c.move_to(-20,-38+13*i),c.line_to(20-8*(i%2),-38+13*i+5*wet*(i%2)),stroke(c,'8A96A4',4))
    c.restore()
def door(c,x,y,op=0,w=210,h=470,col='A86A3E',sign=None):
    rr(c,x-w/2-18,y-h-18,w+36,h+18,8); out(c,'FFF6E4',7); c.rectangle(x-w/2,y-h,w,h); out(c,'5C4A52' if op else col,7)
    c.save(); c.translate(x-w/2,0); c.scale(max(.12,1-.85*op),1); c.rectangle(0,y-h,w,h); out(c,col,7); [(rr(c,28,y-h+q,w-56,h*.36,8),c.set_source_rgba(.2,.08,.05,.35),c.set_line_width(6),c.stroke()) for q in(36,h*.52)]; ell(c,w-26,y-h*.47,11,11); out(c,'F4CC5A',5); c.restore()
    if sign: k=spr(sign,46,'FFFFFF',900,True)[1]+30; rr(c,x-k/2,y-h-118,k,80,14); out(c,'2F5D8A',7); text(c,sign,46,x,y-h-124,'FFFFFF',1,900,ltr=True)
def shovel(c,load=0,r=0):
    """held near the middle of the shaft"""
    c.save(); c.rotate(r); bar(c,-92,-78,86,72,9,'C98A4E'); bar(c,-106,-66,-78,-92,9,'C98A4E'); c.translate(92,78); c.rotate(.72)
    if load: ell(c,34,-20,44,26); out(c,'FFFFFF',6)
    c.move_to(-6,-38); c.line_to(76,-30); c.curve_to(92,-12,92,12,76,30); c.line_to(-6,38); c.close_path(); out(c,'E2574C',7); c.restore()
def pine(c,x,y,s,sn=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-16,-60,32,60); out(c,'7A4E30',7)
    for i,(w,b,h) in enumerate(((130,-50,170),(104,-150,150),(74,-240,140))):
        c.move_to(-w,b); c.line_to(0,b-h); c.line_to(w,b); c.curve_to(w*.4,b+22,-w*.4,b+22,-w,b); out(c,'3E7F6A',7)
        if sn: c.move_to(-w*.46,b-h*.54); c.line_to(0,b-h); c.line_to(w*.46,b-h*.54); c.curve_to(w*.2,b-h*.36,w*.1,b-h*.6,0,b-h*.42); c.curve_to(-w*.12,b-h*.6,-w*.2,b-h*.38,-w*.46,b-h*.54); fill(c,'FFFFFF')
    c.restore()
def cabin(c,x,y,t,s=1,lit=0,op=0,col='A8683F',smoke=1,win=None):
    """log cabin; win(c) may draw what is seen through the big window (window centre = 0,0, 190x170)"""
    c.save(); c.translate(x,y); c.scale(s,s)
    if smoke: [(ell(c,150+30*math.sin(k*4)+60*k,-640-190*k,18+34*k,16+30*k),fill(c,'FFFFFF',.6*(1-k))) for k in((t*.25+i/4)%1 for i in range(4))]
    c.rectangle(122,-640,58,170); out(c,'8C7F7A',7); rr(c,112,-660,78,30,14); out(c,'FFFFFF',7)
    c.rectangle(-270,-360,540,360); out(c,col,8); [(c.move_to(-268,-360+45*i),c.line_to(268,-360+45*i),c.set_source_rgba(.2,.08,.04,.35),c.set_line_width(6),c.stroke()) for i in range(1,8)]
    c.move_to(-330,-340); c.line_to(0,-600); c.line_to(330,-340); c.close_path(); out(c,'8A5230',8); c.move_to(-352,-330); c.curve_to(-340,-392,-60,-610,0,-640); c.curve_to(60,-610,340,-392,352,-330); c.curve_to(300,-300,280,-350,240,-352); c.curve_to(190,-420,60,-530,0,-560); c.curve_to(-60,-530,-190,-420,-240,-352); c.curve_to(-280,-350,-300,-300,-352,-330); out(c,'FFFFFF',8)
    door(c,150,0,op,140,270,'3F7F8A'); c.rectangle(-225,-290,210,180); out(c,'FFF6E4',7); c.rectangle(-212,-278,184,156); out(c,'FFDF8C' if lit else '5E7492',6)
    if win: c.save(); c.rectangle(-209,-275,178,150); c.clip(); c.translate(-120,-200); win(c); c.restore()
    c.move_to(-120,-278); c.line_to(-120,-122); c.move_to(-212,-200); c.line_to(-28,-200); stroke(c,INK,5); rr(c,-236,-116,232,26,13); out(c,'FFFFFF',6); c.restore()
WSKY=dict(dawn=('4A5C9C','F6B79A'),day=('7FBCE8','EAF5FC'),grey=('7C8CA4','CFD9E4'),dark=('1E2A55','6F7FB0'),gold=('F2A25E','FFE7C2'))
def winter(c,t,m='day',cl0=None,cl1=None,snowing=60,cab=1):
    """snowy village; the path between x=cl0 and x=cl1 is cleared"""
    c.save(); sky(c,*WSKY[m]); (stars(c,t,30) if m in('dawn','dark') else None)
    if m in('day','gold'): sun(c,250,420,76,t,'FFD24A',1)
    if m=='dawn': glow(c,760,1240,520,'FFD0A0',.7)
    far,near={'dawn':('6F78A8','C9CBE6'),'day':('8AA5C0','FFFFFF'),'grey':('8494A8','E3E9F0'),'dark':('3C4878','8F9CC8'),'gold':('B08A92','FFF1E0')}[m]
    for a,b,h in((-260,480,760),(420,1260,900),(120,860,560)): q=(a+b)/2; y=1420-h; c.move_to(a,1420); c.line_to(q,y); c.line_to(b,1420); c.close_path(); fill(c,far); c.move_to(q,y); c.line_to(q+(b-q)*.32,y+h*.32); c.line_to(q+30,y+h*.24); c.line_to(q-20,y+h*.34); c.line_to(q-(q-a)*.3,y+h*.3); c.close_path(); fill(c,near)
    c.move_to(-400,1420); c.curve_to(200,1290,700,1400,1500,1300); c.line_to(1500,2300); c.line_to(-400,2300); c.close_path(); fill(c,near)
    [pine(c,x,y,z) for x,y,z in((60,1400,.8),(330,1378,.6),(1010,1376,.95),(880,1370,.55))]
    if cab: cabin(c,600,1420,t,.62,m in('dawn','dark'))
    p=C.LinearGradient(0,1410,0,1920); a=hx({'dawn':'EDE6F6','day':'FFFFFF','grey':'F0F4F8','dark':'A8B4DC','gold':'FFF6EA'}[m]); b=hx({'dawn':'A9B2DC','day':'BFD6EA','grey':'B9C7D6','dark':'5C6AA0','gold':'E8C9B8'}[m]); p.add_color_stop_rgb(0,*a); p.add_color_stop_rgb(1,*b); c.move_to(-400,1412); [c.line_to(x,1408+9*math.sin(x*.009)) for x in range(-400,1520,40)]; c.line_to(1500,2300); c.line_to(-400,2300); c.close_path(); c.set_source(p); c.fill()
    if cl0 is not None and cl1>cl0:
        y=GY; c.save(); c.move_to(cl0,y-62); [c.line_to(x,y-62+6*math.sin(x*.03)) for x in range(int(cl0),int(cl1),20)]; c.curve_to(cl1+46,y-40,cl1+46,y+60,cl1,y+74); [c.line_to(x,y+74+7*math.sin(x*.025)) for x in range(int(cl1),int(cl0),-20)]; c.close_path(); c.set_source_rgb(1,1,1); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(*hx('B59E86' if m!='dark' else '77709A')); c.fill_preserve(); c.clip()
        r=random.Random(6)
        for j in range(4):
            for i in range(24): ell(c,-380+i*84+42*(j%2)+r.randint(-8,8),y-44+j*34,36,14); fill(c,('C9B49C','A8907A','BCA58C')[r.randint(0,2)] if m!='dark' else ('8880AC','6A6490','7C74A0')[r.randint(0,2)])
        c.restore()
    c.restore(); snowing and fall(c,t,('FFFFFF',),snowing,170,9)
def fling(c,x,y,u,dx=150):
    """snow thrown from a shovel"""
    if 0<u<.75:
        r=random.Random(2)
        for i in range(16): v,w,q=r.uniform(.4,1.7),r.uniform(.6,1.25),r.uniform(.5,1.25); ell(c,x+dx*v*u*2.2+r.randint(-16,16),y-(640*w*u-1150*u*u)+r.randint(-22,22),(17-9*u)*q,(15-8*u)*q); out(c,'FFFFFF',3)
def shore(c,t,m='day',wet=None):
    """side view: sea on the left, sand on the right; wet = x up to which the sand is dark"""
    c.save(); sky(c,*(('3FAEE6','FFF0CF') if m=='day' else ('E8705A','FFD98A')))
    if m=='day': sun(c,860,330,84,t); cloud(c,(t*14+80)%1400-150,430,1.05); cloud(c,(t*9+760)%1400-150,620,.7)
    else: sun(c,300,1000,120,t,'FFB03A'); cloud(c,(t*10+500)%1400-150,420,1,'FFC9A8')
    A,B=('2F9FCB','57BFDB') if m=='day' else ('B85A6A','E89A6A'); c.rectangle(-400,1080,1900,460); p=C.LinearGradient(0,1080,0,1450); p.add_color_stop_rgb(0,*hx(A)); p.add_color_stop_rgb(1,*hx(B)); c.set_source(p); c.fill()
    for i in range(6): y=1110+i*50; c.move_to(-400,y); [c.line_to(x,y+7*math.sin(x*.02+t*2+i)) for x in range(-400,1500,24)]; c.set_source_rgba(1,1,1,.33); c.set_line_width(5); c.stroke()
    x=(t*26+700)%1500-200; c.save(); c.translate(x,1108+4*math.sin(t*2)); c.rotate(.04*math.sin(t*2)); c.move_to(-46,-10); c.line_to(46,-10); c.line_to(30,14); c.line_to(-30,14); c.close_path(); out(c,'C2452D',5); c.move_to(2,-14); c.line_to(2,-100); c.line_to(46,-20); c.close_path(); out(c,'FFFFFF',5); c.restore()
    p=C.LinearGradient(0,1380,0,1920); p.add_color_stop_rgb(0,*hx('F8E3AE' if m=='day' else 'F5C48E')); p.add_color_stop_rgb(1,*hx('DDB673' if m=='day' else 'B87A5A')); c.move_to(-400,1440); c.curve_to(100,1430,500,1370,1500,1340); c.line_to(1500,2300); c.line_to(-400,2300); c.close_path(); c.set_source(p); c.fill()
    r=random.Random(9)
    for i in range(70): ell(c,r.randint(-300,1300),r.randint(1430,1900),5,3); fill(c,'B98C4E',.45)
    for x,y in((960,1790),(620,1850),(840,1455)): c.save(); c.translate(x,y); c.move_to(0,14); [c.line_to(24*math.cos(math.pi*(1+i/6)),14-34*(1+.12*(i%2))*math.sin(math.pi*i/6)) for i in range(7)]; c.close_path(); out(c,'F7A8A0',5); c.restore()
    if wet is not None: c.move_to(-400,1425); c.line_to(wet+70,1425); [c.line_to(wet+70-(y-1425)*.42+9*math.sin(y*.05),y) for y in range(1425,2000,15)]; c.line_to(-400,2000); c.close_path(); fill(c,'8A6434',.38)
    c.restore()
def seawave(c,e,h,t,m='day',a=.88):
    """water running up the sand from the left; e = x of the front at GY, h = height of the crest (0 = thin sheet)"""
    A,B=('49BDE0','1F7FB4') if m=='day' else ('D9807A','8E4A6E'); c.save()
    if h>8: # the crest behind the sheet
        c.move_to(-500,GY+30); c.line_to(-500,GY-h*.75); c.curve_to(e-420,GY-h*.8,e-260,GY-h*1.02,e-110,GY-h); c.curve_to(e+10,GY-h*.96,e+40,GY-h*.62,e-14,GY-h*.52); c.curve_to(e-20,GY-h*.72,e-90,GY-h*.7,e-104,GY-h*.42); c.curve_to(e-112,GY-h*.2,e-70,GY-10,e+20,GY+30); c.close_path(); p=C.LinearGradient(0,GY-h,0,GY+30); p.add_color_stop_rgba(0,*hx('A6E6F2' if m=='day' else 'FFC9A8'),a); p.add_color_stop_rgba(.4,*hx(A),a); p.add_color_stop_rgba(1,*hx(B),a); c.set_source(p); c.fill_preserve(); stroke(c,INK,8)
        for k in(.3,.52): c.move_to(e-480,GY-h*k); c.curve_to(e-340,GY-h*(k+.12),e-220,GY-h*(k+.06),e-150,GY-h*(k-.02)); c.set_source_rgba(1,1,1,.5); c.set_line_width(9); c.set_line_cap(1); c.stroke()
        for i in range(8): z=i/7; ell(c,e-120+150*z,GY-h*(1.0-.44*z*z)+5*math.sin(t*12+i),(17+9*math.sin(i*2.2))*min(1,h/160),(17+9*math.sin(i*2.2))*min(1,h/160)); out(c,'FFFFFF',4)
    X=lambda y:e+70-(y-1425)*.42+16*math.sin(y*.035+t*3)
    c.move_to(-500,1425); c.line_to(X(1425),1425); [c.line_to(X(y),y) for y in range(1430,2000,12)]; c.line_to(-500,2000); c.close_path(); p=C.LinearGradient(0,1425,0,1950); p.add_color_stop_rgba(0,*hx(A),.75); p.add_color_stop_rgba(1,*hx(B),.85); c.set_source(p); c.fill()
    for i in range(34): y=1428+i*15; ell(c,X(y)-8,y,15+6*math.sin(i*2.1+t*4),12+4*math.sin(i*1.3)); fill(c,'FFFFFF',.95)
    c.restore()
SND='EBC57E'
def castle(c,x,y,s=1,lvl=1,melt=0,g=1,t=0):
    """sand castle, x,y = bottom centre; melt 0..1 collapses it; g 0..1 builds it part by part"""
    if melt>.62: # only a soft heap is left
        q=s*(78,190,300)[lvl-1]; h=s*(150-96*ez((melt-.62)/.38)); c.save(); c.translate(x,y); c.move_to(-q,8); c.curve_to(-q*.6,-h*.2,-q*.5,-h*.9,-q*.15,-h*.75); c.curve_to(q*.1,-h*1.25,q*.4,-h*.9,q*.5,-h*.5); c.curve_to(q*.7,-h*.3,q*.8,0,q,8); c.close_path(); out(c,SND,7); [(ell(c,q*u,-h*.3*(1-abs(u)),5,3.5),fill(c,'B98C4E',.7)) for u in(-.5,-.2,.1,.35,.6)]; c.restore(); return
    c.save(); c.translate(x,y); c.scale(s*(1+.35*melt),s*(1-.86*melt)); w=[(0,120,130)] if lvl==1 else [(-90,96,170),(90,96,170),(0,130,120)] if lvl==2 else [(-190,92,190),(190,92,190),(-88,100,260),(88,100,260),(0,430,110)]
    n=len(w)
    for i,(a,b,h) in enumerate(w):
        k=back(g*n-i,1) if g<1 else 1
        if k<=.02: continue
        h*=k; c.move_to(a-b*.56,6); c.line_to(a-b*.46,-h); c.line_to(a+b*.46,-h); c.line_to(a+b*.56,6); c.close_path(); out(c,SND,7); m=3 if b<200 else 9
        for j in range(m): q=b/(m*1.35); rr(c,a-b*.5+j*(b-q)/(m-1) if m>1 else a,-h-24*k,q,30*k,5); out(c,SND,6)
        if b<200 and h>140 and melt<.5: rr(c,a-13,-h*.72,26,40,13); fill(c,'8A5F2E')
        if b<200 and melt<.4 and (lvl!=2 or i<2):
            c.move_to(a,-h-20); c.line_to(a,-h-92*k); stroke(c,INK,6); f=8*math.sin(t*7+i); c.move_to(a,-h-92*k); c.line_to(a+52,-h-76*k+f); c.line_to(a,-h-56*k); c.close_path(); out(c,('E2574C','3F8FC9','F5B82E','4FA66A')[i%4],5)
    if g>=1 and lvl>1 and melt<.6: rr(c,-24,-66,48,72,22); out(c,'8A5F2E',6)
    if g>=1 and lvl>2: [(ell(c,-150+60*i,-34,11,9),out(c,('F7A8A0','FFFFFF')[i%2],4)) for i in(0,1,4,5)]
    c.restore()
def bucket(c,col='E2574C',full=1): c.move_to(-36,0); c.line_to(36,0); c.line_to(26,64); c.line_to(-26,64); c.close_path(); out(c,col,7); full and (ell(c,0,0,36,13),out(c,SND,5)); c.move_to(-36,2); c.curve_to(-34,-50,34,-50,36,2); stroke(c,INK,6)
def spade(c,col='3F8FC9'): bar(c,0,-46,0,30,9,'F5C83A'); c.move_to(-22,28); c.line_to(22,28); c.curve_to(24,66,10,82,0,88); c.curve_to(-10,82,-24,66,-22,28); c.close_path(); out(c,col,6)
def icecream(c): c.move_to(-18,-14); c.line_to(18,-14); c.line_to(0,40); c.close_path(); out(c,'E2A55A',5); ell(c,0,-28,25,23); out(c,'F7A8C0',6); ell(c,-2,-56,19,18); out(c,'FFF3D6',6)
def bulb(c,x,y,u):
    k=back(u,.35)
    if u>0: glow(c,x,y,170*k,'FFE27A',.6); c.save(); c.translate(x,y); c.scale(k,k); [(c.save(),c.rotate(i*math.pi/4+.39),c.move_to(0,-74),c.line_to(0,-94),stroke(c,'F5B82E',9),c.restore()) for i in range(8)]; ell(c,0,-6,42,42); out(c,'FFE27A',7); rr(c,-20,32,40,30,8); out(c,'B9C6D2',6); c.restore()
def crab(c,x,y,t,s=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-1,1):
        for i in range(3): c.move_to(q*30,-20); c.line_to(q*(52+6*i),-26+12*i); c.line_to(q*(60+4*i),2+3*math.sin(t*18+i*2)); stroke(c,INK,7)
        c.move_to(q*34,-34); c.line_to(q*56,-60+5*math.sin(t*6)); stroke(c,INK,8); ell(c,q*60,-70+5*math.sin(t*6),17,15); out(c,'E8603C',5); c.move_to(q*14,-46); c.line_to(q*14,-66); stroke(c,INK,5); ell(c,q*14,-70,9,9); out(c,'FFFFFF',4); ell(c,q*14+2,-70,3.5,4); fill(c,INK)
    ell(c,0,-28,46,28); out(c,'E8603C',7); c.move_to(-10,-20); c.curve_to(-4,-12,4,-12,10,-20); stroke(c,INK,5); c.restore()
# instruments: bell = music box, mari = marimba, keys = soft electric piano
def _env(d): return np.arange(int(d*SR))/SR
def bell(m,t,f,v=.1): x=_env(2.2); m.add(t,v*np.minimum(1,x/.002)*(np.sin(2*np.pi*f*x)*np.exp(-2.4*x)+.35*np.sin(2*np.pi*3.01*f*x)*np.exp(-6*x)+.12*np.sin(2*np.pi*5.4*f*x)*np.exp(-12*x)))
def mari(m,t,f,v=.2): x=_env(.6); m.add(t,v*np.minimum(1,x/.002)*(np.sin(2*np.pi*f*x)*np.exp(-9*x)+.3*np.sin(2*np.pi*3.9*f*x)*np.exp(-26*x)))
def keys(m,t,f,v=.1): x=_env(1.8); m.add(t,v*np.minimum(1,x/.006)*(1+.18*np.sin(2*np.pi*4.5*x))*np.exp(-2.2*x)*(np.sin(2*np.pi*f*x+.9*np.exp(-4*x)*np.sin(2*np.pi*2*f*x))+.25*np.sin(np.pi*f*x)))
def play(m,inst,t,end,ch,b,pat=(0,1,2,1),v=.12,per=8):
    """inst(m,time,freq,vol) plays pattern pat over chords ch (freq lists, None in pat = rest), per notes a chord"""
    i=0
    while t<end-.15: q=ch[(i//per)%len(ch)]; p=pat[i%len(pat)]; p is not None and inst(m,t,q[p%len(q)]*(1+(p>=len(q))),v*(1.15 if i%4==0 else .85)); i+=1; t+=b
def shaker(m,a,b,st,v=.03):
    t=a; i=0
    while t<b: m.noise(t,.06,5000,12000,v*(1 if i%2 else .55)); t+=st; i+=1
N_=lambda s:440*2**((dict(C=-9,D=-7,E=-5,F=-4,G=-2,A=0,B=2)[s[0]]+(s.count('#')-s.count('b')))/12+int(s[-1])-4)
CH_=lambda s:[N_(q) for q in s.split()]
def main(SH,audio,out_):
    """python3 stNN.py test out.png t1 t2 ... | python3 stNN.py"""
    import sys
    st=[0]
    for d,_ in SH: st.append(st[-1]+d)
    if sys.argv[1:2]==['test']: print([round(x,2) for x in st]); hd(SH,None,sys.argv[2],[float(x) for x in sys.argv[3:]] or [st[i]+SH[i][0]*k for i in range(len(SH)) for k in(.35,.8)])
    else: hd(SH,audio,out_)
# ---- added with video 07: two families, a home at night, table things
P.update(
 adam=dict(top='4C7A9E',cut='plain',hair='short',haircol='5A3A22',hat='none',glasses=1,shoe='3A3A4C',skin='F3CBA0'),
 nora=dict(top='B55A6E',cut='dress',hair='long',haircol='A5502B',hat='none',shoe='F2F2E8',skin='F9DEC0'),
 tim=dict(top='F2C14E',cut='hoodie',trim='E2574C',hair='short',haircol='A5502B',hat='none',shoe='3F8FC9',skin='F9DEC0',size=.74),
 hamid=dict(top='5E8C61',cut='plain',hair='curly',haircol='2B1B1A',beard='2B1B1A',hat='none',shoe='6B4A33',skin='C98F62',size=1.03),
 salma=dict(top='7A5BA8',cut='dress',trim='F5C83A',hair='scarf',haircol='F0B27A',hat='none',shoe='7A3B5A',skin='D9A877'),
 zoe=dict(top='EF7F5A',cut='dress',hair='pigtails',haircol='2B1B1A',trim='F5C83A',hat='none',shoe='3FA0A8',skin='C98F62',size=.74))
def phone(c,on=1): on and glow(c,0,-14,150,'8FC4FF',.5); rr(c,-20,-50,40,72,8); out(c,'20243A',6); rr(c,-14,-43,28,57,4); fill(c,'BFE2FF' if on else '12141F')
def candle(c,x,y,t): glow(c,x,y-90,330,'FFCB6B',.55); rr(c,x-30,y-12,60,14,6); out(c,'C98A4E',5); rr(c,x-13,y-64,26,54,5); out(c,'FFF6E4',6); w=4*math.sin(t*9)+2*math.sin(t*23); c.move_to(x-11,y-72); c.curve_to(x-15,y-94,x-4+w,y-104,x+w,y-122); c.curve_to(x+8+w,y-104,x+15,y-92,x+11,y-72); c.close_path(); out(c,'FFB02E',4); ell(c,x,y-80,5,9); fill(c,'FFF3C4')
def homewall(c,t,wall='E9C9A8',floor='A8744A',night=1,pic='3F8FC9'):
    """dining room; people sit at GY, table with diningtable()"""
    c.rectangle(-400,-600,1900,2100); fill(c,wall); q=random.Random(1)
    for i in range(-3,12): c.rectangle(i*130,-600,44,2100); fill(c,'FFFFFF',.10)
    c.rectangle(-400,1440,1900,900); fill(c,floor); [(c.rectangle(-400,1440+i*84,1900,5),fill(c,'000000',.12)) for i in range(7)]; c.rectangle(-400,1412,1900,30); fill(c,'FFF6E4')
    c.rectangle(90,900,220,270); out(c,'1B2550' if night else '9AD3F0',14); [(ell(c,120+37*i%180,930+(i*71)%200,3,3),fill(c,'FFF6D8',.8)) for i in range(7)]; c.move_to(200,900); c.line_to(200,1170); c.move_to(90,1035); c.line_to(310,1035); stroke(c,INK,8)
    c.move_to(64,884); c.curve_to(80,1000,70,1100,50,1200); c.line_to(112,1200); c.curve_to(128,1080,130,980,136,884); c.close_path(); out(c,pic,6); c.move_to(336,884); c.curve_to(320,1000,330,1100,350,1200); c.line_to(288,1200); c.curve_to(272,1080,270,980,264,884); c.close_path(); out(c,pic,6); rr(c,46,872,308,18,8); out(c,'8A5230',5)
    c.rectangle(790,930,180,140); out(c,'FFF6E4',9); c.rectangle(806,946,148,108); fill(c,pic,.55); ell(c,850,1000,16,16); fill(c,'FFE27A'); c.move_to(806,1054); c.line_to(870,1000); c.line_to(954,1054); c.close_path(); fill(c,'5E8C61')
def ceillamp(c,x,y,on,t=0): c.move_to(x,-600); c.line_to(x,y-60); stroke(c,INK,8); on and glow(c,x,y+40,520,'FFDF9A',.55*on); c.move_to(x-34,y-62); c.line_to(x+34,y-62); c.line_to(x+96,y); c.line_to(x-96,y); c.close_path(); out(c,'E2574C',7); ell(c,x,y+6,26,20); out(c,'FFF3B8' if on else '8A8F9C',5)
def diningtable(c,x,y,w=440): [bar(c,x+q*w*.4,y,x+q*w*.4,y-130,16,'8A5230') for q in(-1,1)]; rr(c,x-w/2,y-156,w,30,10); out(c,'B5743F',7)
def plate(c,x,y,food='E2A55A'): ell(c,x,y-26,34,22); fill(c,food); ell(c,x,y-26,34,22); stroke(c,INK,5); ell(c,x,y-8,52,11); out(c,'FFFFFF',5)
def bunnyshadow(c,x,y,s,t):
    """light circle on the wall with a hand-shadow rabbit"""
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,230,210); fill(c,'FFE9AE',.8); ell(c,0,0,230,210); c.clip(); hop=14*abs(math.sin(t*6)); c.translate(0,-hop); k='4A3550'
    c.move_to(-120,260); c.curve_to(-120,90,-70,40,-20,40); c.line_to(70,60); c.curve_to(120,120,110,200,110,260); c.close_path(); fill(c,k); ell(c,40,20,78,58); fill(c,k)
    for a,q in((-.35,-6),(.12,26)): c.save(); c.translate(q,-20); c.rotate(a+.22*math.sin(t*5+q)); ell(c,0,-70,19,76); fill(c,k); c.restore()
    ell(c,62,6,9,9); fill(c,'FFE9AE'); c.restore()
# ---- added with video 13 (The lantern): mountain trail from day to night, cliff, rope bridge, lantern, darkness with a hole of light
def mix(a,b,k): return ''.join('%02X'%round(255*L(p,q,cl(k))) for p,q in zip(hx(a),hx(b)))
def pal(rows,k): i=min(len(rows)-2,int(max(0,k))); return [mix(a,b,k-i) for a,b in zip(rows[i],rows[i+1])]
def hand(x,y,s,face,rh,hip=205,lean=0): return x+face*s*(165*math.sin(lean)+rh[0]),y-s*(hip+165*math.cos(lean)-22-rh[1])
def gait(dist,s=.9,k=1): p=dist/(46*s); g=lambda q:(46*math.sin(q)*k,-max(0,30*math.cos(q))*k); return dict(lf=g(p),rf=g(p+math.pi))
TRAIL=[('5FB4E6','FFEFC9','9DB8D0','7FA58C','E2BC82','A97B4C','5E9A5A'),('E8743F','FFD98F','B5789A','85607C','CF9264','7E4E48','5C5A50'),('2E3A78','C77A8E','5A5590','44457A','74668E','3E3760','2F3560'),('0B1030','2C3768','232C5A','19204A','414A7A','1C2146','141A3C')]
def trail(c,t,k=0,sx=0,cliff=None,far=None,bridge=1):
    """mountain path, people at GY. k: 0 day, 1 sunset, 2 dusk, 3 night; sx = how far the walker has gone; cliff..far = x of the gap"""
    a,b,fr,md,g1,g2,pn=pal(TRAIL,k); a=mix('5FB4E6','E9A98C',k*2) if k<.5 else mix('E9A98C','E8743F',k*2-1) if k<1 else a; c.save(); vgrad(c,a,b,300,1400)
    if k>1.6: c.push_group(); stars(c,t,60); c.pop_group_to_source(); c.paint_with_alpha(cl((k-1.6)/1.2)); 
    if k>2.2: moon(c,230,L(700,430,cl(k-2.2)),52)
    if k<2.1: sun(c,800,L(470,1080,k) if k<1 else L(1080,1560,k-1),L(74,120,cl(k)),t,mix('FFD24A','FF8A3A',k))
    if k<1.5: cloud(c,(t*12+260)%1500-200,560,1,mix('FFFFFF','FFC9A0',k)); cloud(c,(t*8+980)%1500-200,760,.7,mix('FFFFFF','FFC9A0',k))
    def ridge(base,h,w,off,col,seed,cap=None):
        r=random.Random(seed); hs=[r.uniform(.55,1) for _ in range(60)]; i0=int(off//w); c.move_to(-500,1500)
        pts=[]
        for i in range(i0-3,i0+int(2000/w)+3): x=i*w-off; q=base-h*hs[i%60]; pts.append((x+w/2,q)); c.line_to(x,base-h*.25); c.line_to(x+w/2,q)
        c.line_to(1700,1500); c.close_path(); fill(c,col)
        for X,Y in pts if cap else (): c.move_to(X,Y); c.line_to(X+w*.14,Y+h*.17); c.line_to(X+w*.03,Y+h*.12); c.line_to(X-w*.05,Y+h*.19); c.line_to(X-w*.14,Y+h*.17); c.close_path(); fill(c,cap,.85)
    ridge(1400,560,420,sx*.06,fr,2,mix('FFFFFF',fr,.25+.15*k)); ridge(1450,300,300,sx*.18,md,5)
    if cliff is not None: p=C.LinearGradient(0,1350,0,2000); p.add_color_stop_rgb(0,*hx(md)); p.add_color_stop_rgb(1,*hx(mix(a,'05081C',.6 if k>2 else .1))); c.rectangle(-500,1440,2300,900); c.set_source(p); c.fill()
    def bank(x0,x1):
        c.move_to(x0,1436); n=int((x1-x0)/30); [c.line_to(x0+(x1-x0)*i/n,1436+8*math.sin((x0+(x1-x0)*i/n+sx)*.012)) for i in range(1,n+1)]
        if x1<1500: [c.line_to(x1-26*(j%2)-10*j,1436+j*60) for j in range(1,14)]
        else: c.line_to(x1,2300)
        if x0>-400: c.line_to(x0+90,2300); [c.line_to(x0+10*j+26*(j%2),1436+j*60) for j in range(13,0,-1)]
        else: c.line_to(x0,2300)
        c.close_path(); p=C.LinearGradient(0,1436,0,2000); p.add_color_stop_rgb(0,*hx(g1)); p.add_color_stop_rgb(1,*hx(g2)); c.set_source(p); c.fill_preserve(); stroke(c,mix(INK,g2,.3),6)
        c.save(); c.rectangle(x0,1400,x1-x0-40,1000); c.clip(); r=random.Random(7)
        for i in range(46):
            x=(r.uniform(0,2200)-sx)%2200-500; y=1460+r.random()**1.4*440; z=.5+(y-1440)/420; ell(c,x,y,15*z,7*z); fill(c,mix(g2,g1,.35),.8); ell(c,x-3*z,y-3*z,10*z,4*z); fill(c,mix(g1,'FFFFFF',.25),.6)
        c.restore()
    if cliff is None: bank(-500,1700)
    else: bank(-500,cliff); bank(far,1700)
    for i in range(7):
        x=(i*330+60-sx*1.0)%2310-420
        if cliff is None or x<cliff-120 or x>far+120: pine_(c,x,1450,.62+.3*((i*37)%5)/5,pn)
    if cliff is not None and bridge:
        c.push_group(); rp=mix('8A5A38','2A2140',(k-1)/2); pl=mix('C98A4E','5A4A6A',(k-1)/2); sag=lambda x:26*math.sin(math.pi*cl((x-cliff)/(far-cliff)))
        n=int((far-cliff+80)/46)
        for i in range(n+1): x=cliff-40+i*(far-cliff+80)/n; c.save(); c.translate(x,sag(x)); c.move_to(-17,GY-44); c.line_to(19,GY-44); c.line_to(13,GY+44); c.line_to(-23,GY+44); c.close_path(); out(c,pl,5); c.restore()
        c.pop_group_to_source(); c.paint_with_alpha(cl(bridge))
    c.restore()
def bridgerope(c,cliff,far,k=3,y=GY+44):
    """front rope: draw after the people"""
    rp=mix('A8703E','6A5670',(k-1)/2)
    for x in(cliff-40,far+40): bar(c,x,y+6,x,y-150,13,rp)
    for h in(-140,): c.move_to(cliff-40,y+h); c.curve_to(L(cliff,far,.3),y+h+62,L(cliff,far,.7),y+h+62,far+40,y+h); stroke(c,INK,13); c.move_to(cliff-40,y+h); c.curve_to(L(cliff,far,.3),y+h+62,L(cliff,far,.7),y+h+62,far+40,y+h); stroke(c,rp,6)
def pine_(c,x,y,s,col):
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-15,-60,30,60); out(c,mix(col,'5A3420',.5),7)
    for w,b,h in((130,-50,170),(104,-150,150),(74,-240,140)): c.move_to(-w,b); c.line_to(0,b-h); c.line_to(w,b); c.curve_to(w*.4,b+22,-w*.4,b+22,-w,b); out(c,col,7)
    c.restore()
def lantern(c,t=0,s=1,on=1):
    """hangs from the hand"""
    c.save(); c.scale(s,s); on and glow(c,0,62,190,'FFC766',.75); c.move_to(-24,26); c.curve_to(-26,-8,26,-8,24,26); stroke(c,INK,6); c.move_to(-30,30); c.line_to(0,8); c.line_to(30,30); c.close_path(); out(c,'C2452D',6); rr(c,-27,30,54,64,8); out(c,'FFF0B8' if on else 'C9D4DC',6)
    if on: w=3*math.sin(t*11); c.move_to(-10,84); c.curve_to(-14,64,-3+w,58,w,42); c.curve_to(6+w,58,14,66,10,84); c.close_path(); out(c,'FF9A2E',3)
    for q in(-13,13): c.move_to(q,32); c.line_to(q,92); c.set_source_rgba(.14,.1,.12,.55); c.set_line_width(4); c.stroke()
    rr(c,-33,92,66,14,5); out(c,'C2452D',6); c.restore()
def dark(c,x,y,r,a=.7,col='070A20'):
    """night over everything except a soft circle of light at x,y"""
    p=C.RadialGradient(x,y,0,x,y,max(1,r)); h=hx(col)
    for q,v in((0,0),(.45,.12),(.75,.6),(1,1)): p.add_color_stop_rgba(q,*h,a*v)
    c.set_source(p); c.paint()
def fog(c,t,a=.3,col='AEB9DC',n=9):
    for i in range(n): x=(i*317+t*(22+7*(i%3)))%1900-400; y=1180+(i*97)%560; c.save(); c.translate(x,y); c.scale(3.6,1); glow(c,0,0,120,col,a); c.restore()
def dust(c,x,y,u,face=1):
    for i in range(3): z=(u*2.6+i/3)%1; ell(c,x-face*(40+90*z),y-26*z,9+16*z,7+12*z); fill(c,'F0DDB8',.6*(1-z))
P.update(max=dict(top='E8803A',cut='hoodie',trim='FFF3D6',hat='beanie',hatcol='3F6FA8',shoe='3F6FA8',skin='F9DEC0'))
# ---- added with video 08 (The king's test): palace road, rock, hedge, gold pouch, nobles
def _feather(c,k,t): c.move_to(-96,-44); c.curve_to(-110,-120,60,-150,104,-60); c.curve_to(60,-36,-40,-34,-96,-44); out(c,k.get('hatcol','4A2E6A'),8); c.save(); c.translate(-50,-96); c.rotate(-.5+.08*math.sin(t*3)); c.move_to(0,0); c.curve_to(-60,-20,-90,-70,-70,-110); c.curve_to(-20,-90,10,-50,0,0); out(c,'F4F0E4',6); c.restore()
def _tiara(c,k,t): c.move_to(-50,-66); c.line_to(-40,-96); c.line_to(-20,-80); c.line_to(0,-112); c.line_to(20,-80); c.line_to(40,-96); c.line_to(50,-66); c.curve_to(20,-80,-20,-80,-50,-66); out(c,'BFE3F2',6); ell(c,0,-88,7,7); fill(c,'E2574C')
HAT.update(feather=_feather,tiara=_tiara)
P.update(
 lord=dict(top='6A3F8F',cut='suit',trim='F5C83A',hair='short',haircol='2B1B1A',hat='feather',hatcol='3F2A5E',shoe='2B1B1A',skin='F3CBA0'),
 lady=dict(top='D9568A',cut='dress',trim='FFF3D6',hair='bun',haircol='F0C04A',hat='tiara',shoe='F5C83A',skin='FBE3CC'),
 dara=dict(top='3F7FB5',cut='dress',trim='F5B82E',hair='pigtails',haircol='A5401F',hat='none',shoe='7A4A2A',skin='E9BD8E',size=.95))
def flag(c,x,y,t,col='E2574C',h=110): c.move_to(x,y); c.line_to(x,y-h); stroke(c,INK,8); w=lambda q:9*math.sin(t*5+q); c.move_to(x,y-h); c.curve_to(x+30,y-h-8+w(0),x+60,y-h+12+w(1),x+92,y-h+w(2)); c.line_to(x+92,y-h+46+w(2)); c.curve_to(x+60,y-h+58+w(1),x+30,y-h+38+w(0),x,y-h+48); c.close_path(); out(c,col,6)
def palace(c,t,k=0):
    """palace and a road in front of it (people at GY); k 0 morning, 1 afternoon"""
    c.save(); vgrad(c,mix('58B7EE','4FA0DE',k),mix('FFE9D2','FFF3C8',k),200,1400); sun(c,L(190,860,k),L(470,360,k),70,t); cloud(c,(t*10+700)%1500-200,300,.9); cloud(c,(t*7+200)%1500-200,620,.7)
    for x,r,h in((-60,420,190),(420,520,240),(1000,460,210)): ell(c,x,1420,r,h); fill(c,'8CC98A')
    W1,W2='F3E3C6','E3CDA8'
    def tower(x,w,y,rc,win=1):
        c.rectangle(x-w/2,y,w,1400-y); out(c,W1,8); c.move_to(x-w/2-20,y+6); c.line_to(x,y-w*1.25); c.line_to(x+w/2+20,y+6); c.close_path(); out(c,rc,8); flag(c,x,y-w*1.2,t+x,'F5C83A' if rc!='F5C83A' else 'E2574C',80)
        for q in range(win): rr(c,x-17,y+60+q*130,34,62,17); out(c,'4A5B86',6)
    tower(540,150,760,'C8453D',1); tower(300,120,900,'3F6FA8',2); tower(780,120,900,'3F6FA8',2)
    c.rectangle(240,1080,600,330); out(c,W2,8); [(c.rectangle(236+i*62,1046,40,40),out(c,W2,7)) for i in range(10)]
    r=random.Random(3); [(rr(c,r.randint(260,780),r.randint(1110,1370),44,20,6),c.set_source_rgba(.45,.3,.15,.25),c.fill()) for _ in range(20)]
    c.move_to(455,1410); c.line_to(455,1260); c.curve_to(455,1140,625,1140,625,1260); c.line_to(625,1410); c.close_path(); out(c,'7A4E30',9); [(c.move_to(x,1180),c.line_to(x,1408),stroke(c,'4A2E22',6)) for x in(498,540,582)]
    c.rectangle(-400,1400,1900,1000); p=C.LinearGradient(0,1400,0,1920); p.add_color_stop_rgb(0,*hx('8FD07A')); p.add_color_stop_rgb(1,*hx('4F9A4E')); c.set_source(p); c.fill()
    for x in(60,170,930,1040): ell(c,x,1392,66,52); out(c,'4FA05A',7); [(ell(c,x-30+20*i,1376+(i%2)*18,7,7),fill(c,('F7A8C0','FFFFFF','F5C83A')[i%3])) for i in range(4)]
    c.move_to(-400,1500); [c.line_to(x,1500+6*math.sin(x*.013)) for x in range(-400,1540,40)]; [c.line_to(x,1700+7*math.sin(x*.011+1)) for x in range(1500,-440,-40)]; c.close_path(); out(c,'E4C893',7); r=random.Random(12)
    for i in range(44): x=r.randint(-380,1460); y=r.randint(1525,1680); ell(c,x,y,r.randint(12,30),r.randint(5,9)); fill(c,('CDAF78','F0DCB0')[i%2],.8)
    q=random.Random(8)
    for i in range(46):
        x=q.randint(-380,1460); y=q.choice((q.randint(1425,1480),q.randint(1735,1910))); z=.5+(y-1420)/420; w=5*math.sin(t*1.8+x*.02)*z
        for a in(-9,0,9): c.move_to(x+a*.5*z,y); c.line_to(x+a*1.5*z+w,y-30*z)
        stroke(c,'3F8A45',2.5+2*z)
    c.restore()
def rock(c,x,y,s=1,rot=0):
    """x,y = ground point under the middle"""
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,8,4,140,18); fill(c,'1A1030',.22); c.translate(0,-104); c.rotate(rot); v=[(-122,30),(-104,-46),(-52,-98),(20,-106),(84,-74),(120,-10),(106,62),(50,102),(-40,104),(-98,82)]
    c.move_to(*v[0]); [c.line_to(*q) for q in v[1:]]; c.close_path(); out(c,'A39E9C',9)
    c.move_to(-52,-98); c.line_to(-20,-40); c.line_to(48,-30); c.line_to(120,-10); c.move_to(-20,-40); c.line_to(-60,30); c.line_to(-40,104); c.set_source_rgba(.14,.1,.12,.35); c.set_line_width(6); c.stroke(); [(ell(c,a,b,9,6),fill(c,'6DAA5E',.9)) for a,b in((-80,-40),(-66,-52),(60,40),(74,30),(66,52))]; c.restore()
def hedge(c,x,y,s,t=0,sh=0):
    c.save(); c.translate(x+sh*6*math.sin(t*40),y); c.scale(s,s)
    B=((-150,-60,80),(-70,-110,92),(40,-120,96),(140,-66,84),(0,-40,110),(-100,-20,80),(100,-20,80))
    for a,b,q in B: ell(c,a,b,q+8,q+8); fill(c,INK)
    for a,b,q in B: ell(c,a,b,q,q); fill(c,'3F8E45')
    for a,b,q in B: ell(c,a-q*.15,b-q*.2,q*.7,q*.62); fill(c,'5DB056')
    for i in range(10): ell(c,-170+i*37,-60-50*math.sin(i*1.9),9,9); fill(c,('F7A8C0','FFFFFF')[i%2])
    c.restore()
def pouch(c,x,y,s=1,gl=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); gl and glow(c,0,-40,230,'FFD94A',.75*gl)
    if gl:
        for i in range(8): c.save(); c.rotate(i*math.pi/4+t*.6); c.move_to(0,-120); c.line_to(0,-120-34*(1+.3*math.sin(t*5+i))); c.set_source_rgba(1,.87,.3,.9*gl); c.set_line_cap(1); c.set_line_width(9); c.stroke(); c.restore()
    c.move_to(-26,-84); c.curve_to(-90,-40,-84,8,-50,10); c.line_to(50,10); c.curve_to(84,8,90,-40,26,-84); c.close_path(); out(c,'A8683F',8); [(ell(c,q,-92-(q==0)*10,20,20),out(c,'FFD24A',5)) for q in(-22,22,0)]; bar(c,-30,-80,30,-80,8,'F5C83A'); ell(c,0,-36,20,20); out(c,'FFD24A',5); c.restore()
def basket(c,x=0,y=0,s=1,f=('E2574C','F5B82E','E2574C','6CC25F')):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-52,0); c.curve_to(-50,-84,50,-84,52,0); stroke(c,INK,15); c.move_to(-52,0); c.curve_to(-50,-84,50,-84,52,0); stroke(c,'C98A4E',7); [(ell(c,-33+22*i,-4-6*(i%2),18,18),out(c,q,5)) for i,q in enumerate(f)]; c.move_to(-60,0); c.line_to(60,0); c.line_to(46,58); c.line_to(-46,58); c.close_path(); out(c,'D9A05A',7); [(c.move_to(-52+3*i,16*i+4),c.line_to(52-3*i,16*i+4),c.set_source_rgba(.3,.15,.05,.35),c.set_line_width(5),c.stroke()) for i in(1,2)]; c.restore()
# ---- added with video 09 (The burnt cake): bakery kitchen, oven, cakes, smoke, soot
P.update(
 bruno=dict(top='FFFFFF',cut='apron',trim='3F8FA8',hat='chef',beard='2B1B1A',shoe='2B2F4A',skin='E9BD8E',size=1.05),
 pip=dict(top='F2A541',cut='apron',trim='FFFFFF',hat='beret',hatcol='E2574C',hair='curly',haircol='C0622B',shoe='3FA0A8',skin='F9DEC0',size=.8),
 brunokid=dict(top='FFFFFF',cut='apron',trim='3F8FA8',hat='chef',shoe='2B2F4A',skin='E9BD8E',size=.8))
def _beret(c,k,t): c.move_to(-92,-40); c.curve_to(-110,-120,70,-150,100,-50); c.curve_to(50,-66,-40,-66,-92,-40); out(c,k.get('hatcol','E2574C'),8); c.move_to(0,-112); c.line_to(6,-132); stroke(c,INK,9)
HAT['beret']=_beret
def kitchen(c,t,tone=0,clock=None):
    """bakery: tiled wall, window, shelf, floor. tone 1 = sepia memory"""
    c.save(); c.rectangle(-400,-600,1900,2100); fill(c,'BFE3DC'); c.set_line_width(5)
    for y in range(-600,1420,90): c.move_to(-400,y); c.line_to(1500,y)
    for j,y in enumerate(range(-600,1420,90)):
        for x in range(-400+45*(j%2)*1,1500,130): c.move_to(x+(65 if j%2 else 0),y); c.line_to(x+(65 if j%2 else 0),y+90)
    c.set_source_rgba(1,1,1,.55); c.stroke()
    c.rectangle(-400,1410,1900,1000); fill(c,'E8D3B0')
    for j in range(8):
        for i in range(-3,12):
            if (i+j)%2: h=30+j*9; y=1410+sum(30+q*9 for q in range(j)); w=130+j*16; x=540+(i-4)*w; c.move_to(x,y); c.line_to(x+w,y); c.line_to(x+w+(i-3)*16,y+h); c.line_to(x+(i-4)*16,y+h); c.close_path(); fill(c,'C98463')
    c.rectangle(-400,1384,1900,30); out(c,'FFF6E4',6)
    c.rectangle(70,520,270,300); out(c,'8FD3F4',16); c.save(); c.rectangle(78,528,254,284); c.clip(); ell(c,130,800,90,60); fill(c,'8CC98A'); ell(c,290,810,90,70); fill(c,'6DB56E'); c.restore(); c.move_to(205,520); c.line_to(205,820); c.move_to(70,670); c.line_to(340,670); stroke(c,INK,9); c.move_to(50,500); [c.curve_to(60+52*i,590,90+52*i,590,102+52*i,560) for i in range(5)]; c.line_to(362,500); c.close_path(); out(c,'E2574C',7)
    rr(c,430,900,360,24,8); out(c,'A8683F',7)
    for i,col in enumerate(('F5C83A','F7A8C0','FFFFFF','8A5230')): x=478+i*86; rr(c,x-28,822,56,78,10); out(c,col,6); rr(c,x-32,806,64,20,8); out(c,'B5743F',5)
    for i in range(3): x=900+i*66; c.move_to(x,560); c.line_to(x,640+20*i); stroke(c,INK,7); ell(c,x,680+20*i,40-4*i,40-4*i); out(c,('C98A4E','8A929C','C2703A')[i],7)
    bar(c,850,556,1500,556,12,'8A929C')
    if clock is not None: ell(c,600,640,84,84); out(c,'FFFFFF',10); [(c.save(),c.translate(600,640),c.rotate(i*math.pi/6),c.move_to(0,-68),c.line_to(0,-58),stroke(c,INK,5),c.restore()) for i in range(12)]; [(c.save(),c.translate(600,640),c.rotate(a),c.move_to(0,8),c.line_to(0,-l),stroke(c,col,w),c.restore()) for a,l,w,col in((clock/12,34,10,INK),(clock,54,7,'C2452D'))]
    c.restore()
def oven(c,x,y,t,heat=1,op=0,inside=None):
    """x centre, y ground; op 0..1 door folds down"""
    c.save(); c.translate(x,y); rr(c,-160,-400,320,400,18); out(c,'E9ECEF',9); rr(c,-160,-400,320,74,18); out(c,'5B6B7E',8); [(ell(c,q,-363,17,17),out(c,'F4F0E4',5),c.move_to(q,-363),c.line_to(q+9,-375),stroke(c,INK,5)) for q in(-100,-50,50,100)]; ell(c,0,-363,9,9); fill(c,'FF5A3A' if heat else '444444')
    rr(c,-128,-300,256,226,14); out(c,mix('3A2A30','F2803A',.75*heat),8); heat and glow(c,0,-190,150,'FFC24A',.55+.1*math.sin(t*8)); [(c.move_to(-120,q),c.line_to(120,q),stroke(c,'2A2026',5)) for q in(-120,)]
    if inside: c.save(); c.translate(0,-122); inside(c); c.restore()
    if op<.05: rr(c,-128,-300,256,226,14); c.set_source_rgba(.75,.9,1,.18); c.fill_preserve(); c.set_line_width(20); c.set_source_rgb(*hx(INK)); c.stroke_preserve(); c.set_source_rgb(*hx('CDD3DA')); c.set_line_width(10); c.stroke(); bar(c,-90,-324+8,90,-324+8,9,'8A929C')
    else: h=226*(1-op)+40*op; rr(c,-140,-74-h*(1-op)+0,280,h*(1-op)+40*op+6,10); out(c,'CDD3DA',8)
    c.restore()
def cake(c,x=0,y=0,s=1,k='gold',cut=0,cn=0,t=0):
    """k: raw, gold, burnt, party; cut = a slice is missing and the inside shows; x,y bottom centre"""
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,2,130,16); out(c,'F4F6F8',6); A,B={'raw':('F6E3B0','FFF1CC'),'gold':('E2A04E','F2C070'),'burnt':('2F2627','463A3A'),'party':('F7A8C0','FFD3E2')}[k]
    c.move_to(-100,-8); c.line_to(-100,-96); c.line_to(100,-96); c.line_to(100,-8); c.curve_to(60,8,-60,8,-100,-8); c.close_path(); out(c,A,8); ell(c,0,-96,100,24); out(c,B,8)
    if k=='party': c.move_to(-100,-92); [c.curve_to(-100+i*40+4,-46-14*(i%2),-100+i*40+34,-46-14*(i%2),-60+i*40,-90) for i in range(5)]; out(c,'FFFFFF',6); [(ell(c,-66+33*i,-104,12,12),out(c,'E2574C',5)) for i in range(5)]
    if k=='burnt': r=random.Random(2); [(ell(c,r.uniform(-85,85),r.uniform(-80,-10),r.uniform(6,14),r.uniform(4,9)),fill(c,'171112',.8)) for _ in range(12)]; c.move_to(-30,-70); c.line_to(-10,-50); c.line_to(-24,-30); c.move_to(50,-80); c.line_to(40,-56); c.line_to(58,-40); stroke(c,'0F0B0C',5)
    if cut: c.move_to(4,-84); c.line_to(74,-92); c.line_to(74,-10); c.line_to(4,-2); c.close_path(); out(c,'F7CF7A',6); c.move_to(6,-44); c.line_to(72,-50); stroke(c,'E2574C',8); [(ell(c,18+i*17,-66+(i%2)*42,4,3),fill(c,'D9A04A')) for i in range(4)]
    for i in range(cn): X=-44+44*i; c.rectangle(X-6,-158,12,50); out(c,('3F8FC9','F5C83A','6CC25F')[i],5); w=3*math.sin(t*10+i); glow(c,X,-176,50,'FFD27A',.6); c.move_to(X-8,-162); c.curve_to(X-12,-180,X+w,-186,X+w,-196); c.curve_to(X+6+w,-184,X+12,-176,X+8,-162); c.close_path(); out(c,'FFB02E',4)
    c.restore()
def slice_(c,x=0,y=0,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,2,64,11); out(c,'FFFFFF',6); c.move_to(-44,-4); c.line_to(44,-4); c.line_to(44,-70); c.line_to(-44,-60); c.close_path(); out(c,'F7CF7A',7); c.move_to(-42,-32); c.line_to(42,-37); stroke(c,'E2574C',8); c.restore()
def smoke(c,x,y,t,a=1,n=12,col='4A4448',h=520,w=150,s=1):
    for i in range(n): z=(t*.38+i/n)%1; q=min(1,z*4)*(1-z)**.8*a; ell(c,x+w*(z+.2)*math.sin(i*2.4+t*.9),y-h*z,(34+90*z)*s,(30+76*z)*s); fill(c,mix(col,'8A8286',z),.62*q)
def soot(c,x,y,r=80):
    """black smudges over a head at x,y"""
    for a,b,q in((-.5,.3,.42),(.55,.1,.36),(.05,-.62,.3),(.3,.62,.26),(-.25,-.3,.2)): ell(c,x+a*r,y+b*r,q*r,q*r*.7); fill(c,'1E1719',.68)
# ---- added with video 12 (The old photo): grandmother's room in autumn, student room, park path, photo, kite
P.update(
 nana=dict(top='3F8F8A',cut='dress',trim='F2D7A0',hair='bun',haircol='C9CCD6',hat='none',glasses=1,shoe='7A4A3A',skin='F0C9A2',size=.93),
 omar=dict(top='4A5FA8',cut='hoodie',trim='F2A541',hair='short',haircol='1E1614',hat='none',shoe='E9E4DA',skin='D9A877'),
 omarkid=dict(top='F2A541',cut='plain',hair='short',haircol='1E1614',hat='none',shoe='E2574C',skin='D9A877',size=.62))
def leaftree(c,x,y,s,k=1,t=0):
    """small tree that loses its leaves: k 1 full, 0 bare"""
    c.save(); c.translate(x,y); c.scale(s,s); B=[(0,0,0,-170),(0,-90,-90,-210),(0,-110,90,-240),(0,-170,-50,-300),(0,-170,60,-320),(-60,-170,-130,-190),(60,-190,130,-210)]
    for w,col in((30,INK),(18,'7A4E38')):
        for i,(a,b,d,e) in enumerate(B): c.move_to(a,b); c.line_to(d,e); stroke(c,col,w if i==0 else w*.6)
    r=random.Random(5); n=60
    for i in range(int(n*k)): a=r.uniform(0,6.28); q=r.random()**.5; ell(c,170*q*math.cos(a)+4*math.sin(t*2+i),-250+130*q*math.sin(a),30,24); fill(c,('D9772E','EDA03C','C8502E','F3BE55')[i%4])
    c.restore()
def armchair(c,x,y,f=1,front=0):
    c.save(); c.translate(x,y); c.scale(f,1)
    if not front: rr(c,-130,-300,70,290,34); out(c,'B5563F',8); rr(c,-120,-110,210,70,22); out(c,'C96A4E',8); [bar(c,q,-10,q,0,14,'6B4530') for q in(-100,70)]
    else: rr(c,-104,-150,190,34,17); out(c,'B5563F',7); rr(c,-104,-130,190,118,18); out(c,'C96A4E',8)
    c.restore()
def oldphone(c,x,y,ring=0,t=0,s=1):
    c.save(); c.translate(x,y); c.scale(s,s); ring and c.rotate(.06*math.sin(t*50)*ring); c.move_to(-52,0); c.line_to(52,0); c.curve_to(46,-40,34,-52,26,-56); c.line_to(-26,-56); c.curve_to(-34,-52,-46,-40,-52,0); c.close_path(); out(c,'2F3B57',7); ell(c,0,-24,19,19); out(c,'FFF3D6',5); [(ell(c,12*math.cos(i*1.05),-24+12*math.sin(i*1.05),2.6,2.6),fill(c,INK)) for i in range(6)]
    c.move_to(-58,-58); c.curve_to(-60,-88,60,-88,58,-58); c.line_to(32,-58); c.curve_to(26,-72,-26,-72,-32,-58); c.close_path(); out(c,'2F3B57',7); c.restore()
def tea(c,x,y,hot=1,t=0,col='F2D7A0'):
    if hot: [(c.move_to(x-9+18*i,y-52),c.curve_to(x-22+18*i+5*math.sin(t*3+i),y-74,x+4+18*i,y-92,x-9+18*i+6*math.sin(t*2+i),y-118),c.set_source_rgba(1,1,1,.6*hot),c.set_line_width(7),c.set_line_cap(1),c.stroke()) for i in range(2)]
    ell(c,x+30,y-22,13,13); stroke(c,INK,6); c.move_to(x-28,y-42); c.line_to(x+28,y-42); c.curve_to(x+28,y,x-28,y,x-28,y-42); c.close_path(); out(c,col,6); ell(c,x,y-42,28,7); out(c,'A8642E',5); ell(c,x,y-2,40,7); out(c,col,5)
def smalltable(c,x,y,w=230): bar(c,x,y,x,y-130,16,'8A5230'); bar(c,x-50,y,x+50,y,12,'8A5230'); ell(c,x,y-138,w/2,20); out(c,'B5743F',7)
def oldphoto(c,s=1,bend=0):
    """origin in the middle: grandmother and a small boy with a kite"""
    c.save(); c.scale(s,s); c.rectangle(-130,-110,260,220); out(c,'FFFAEC',7/s**.5); c.rectangle(-112,-92,224,160); c.save(); c.clip(); c.rectangle(-112,-92,224,160); fill(c,'F2D9A0'); ell(c,60,-50,24,24); fill(c,'FFF0C0'); ell(c,0,110,200,80); fill(c,'C9B070'); c.translate(0,66); c.save(); c.scale(.29,.29); fig(c,'nana',-90,0,1,1,rh=(104,60),mood='laugh',t=.05); fig(c,'omarkid',150,0,1.15,-1,lh=(-70,-100),rh=(104,-30),mood='laugh',t=.05); c.restore(); c.restore(); text(c,'Nana & me',32,0,54,'8A5230',1,800,ltr=True); c.restore()
def nanaroom(c,t,leaf=1,k=0,lamp=1,op=0):
    """x -400..1700. window at 560-900, door at 1290. k 0 golden evening, 1 night"""
    c.save(); c.rectangle(-600,-600,2600,2100); fill(c,'7E9C8E'); r=random.Random(2)
    for j,y in enumerate(range(-560,1420,120)):
        for x in range(-560+60*(j%2),1960,120): ell(c,x,y,9,14); fill(c,'94B0A0',.8)
    c.rectangle(-600,1180,2600,240); out(c,'E9DCC0',7); [(c.move_to(x,1184),c.line_to(x,1416),c.set_source_rgba(.4,.3,.2,.3),c.set_line_width(5),c.stroke()) for x in range(-600,2000,90)]; c.rectangle(-600,1420,2600,1000); fill(c,'8E5E42'); [(c.rectangle(-600,1420+i*80,2600,5),fill(c,'000000',.14)) for i in range(8)]
    ell(c,520,GY+60,470,64); out(c,'B5563F',7); ell(c,520,GY+60,410,50); c.set_source_rgb(*hx('F2D7A0')); c.set_line_width(7); c.stroke()
    a,b=mix('F2A06A','1C2450',k),mix('FFE2A6','4A4A80',k); c.save(); c.rectangle(560,700,340,420); c.clip(); vgrad(c,a,b,700,1120); ell(c,640,1130,220,60); fill(c,mix('C98A4E','2E3358',k)); leaftree(c,740,1110,.98,leaf,t); fall(c,t,('D9772E','EDA03C','C8502E'),int(26*leaf)+3,130,11); tint(c,'141A40',.45*k); c.restore()
    c.rectangle(560,700,340,420); stroke(c,INK,26); c.rectangle(560,700,340,420); stroke(c,'FFF6E4',14); c.move_to(730,700); c.line_to(730,1120); c.move_to(560,900); c.line_to(900,900); stroke(c,INK,14); c.move_to(730,700); c.line_to(730,1120); c.move_to(560,900); c.line_to(900,900); stroke(c,'FFF6E4',6)
    for q in(0,1): c.save(); c.translate(730,0); c.scale(-1 if q else 1,1); c.move_to(-206,676); c.curve_to(-160,800,-190,980,-214,1150); c.line_to(-120,1150); c.curve_to(-130,960,-96,800,-90,676); c.close_path(); out(c,'D98A6A',7); c.restore()
    rr(c,500,664,460,20,10); out(c,'8A5230',6)
    for x,y,w,h in((90,820,150,120),(270,760,120,150),(1010,840,120,150)): c.rectangle(x,y,w,h); out(c,'A8743F',8); c.rectangle(x+14,y+14,w-28,h-28); fill(c,'F2E3BE'); ell(c,x+w/2,y+h/2-6,20,20); fill(c,'C98F62'); c.rectangle(x+w/2-24,y+h-46,48,32); fill(c,('C2574C','4A5FA8','3F8F8A')[int(x)%3])
    door(c,1290,1420,op,230,500,'8A5A78')
    bar(c,60,GY-90,60,GY-520,10,'8A5230'); lamp and glow(c,60,GY-540,520,'FFD98A',.75); c.move_to(10,GY-600); c.line_to(110,GY-600); c.line_to(150,GY-500); c.line_to(-30,GY-500); c.close_path(); out(c,'FFE3A0' if lamp else 'B8A888',7); c.restore()
def flat(c,t):
    """student room at night, desk goes in front"""
    c.save(); c.rectangle(-600,-600,2600,2100); fill(c,'3D4A78'); c.rectangle(-600,1420,2600,1000); fill(c,'2A3154'); [(c.rectangle(-600,1420+i*84,2600,5),fill(c,'000000',.16)) for i in range(7)]; c.rectangle(-600,1396,2600,26); fill(c,'5A6898')
    c.save(); c.rectangle(90,600,400,460); c.clip(); vgrad(c,'121838','3A3F78',600,1060); r=random.Random(4)
    for i in range(7): h=r.randint(140,340); x=80+i*62; c.rectangle(x,1060-h,56,h); fill(c,'1E2650'); [(c.rectangle(x+9+a*22,1076-h+b*40,12,18),fill(c,'FFD777' if r.random()<.5 else '2C3566')) for a in range(2) for b in range(h//40-1)]
    c.restore(); c.rectangle(90,600,400,460); stroke(c,INK,24); c.rectangle(90,600,400,460); stroke(c,'8A96C4',12); c.move_to(290,600); c.line_to(290,1060); stroke(c,'8A96C4',10)
    for y in(720,930):
        c.rectangle(640,y,360,22); out(c,'B5743F',7); r=random.Random(y); x=656
        while x<960: w=r.randint(24,40); h=r.randint(100,150); c.rectangle(x,y-h,w,h); out(c,r.choice(('E2574C','F5B82E','3FA07A','8A5BB5','4C9ED0','F2F2E8')),5); x+=w+3
    c.restore()
PARK=('F08A5A','FFD9A0')
def park(c,t,sx=0,k=0):
    """autumn park path at dusk; sx = distance walked"""
    c.save(); sky(c,mix('E8825A','3A3F78',k),mix('FFDDA6','E79A7A',k)); sun(c,300,L(900,1120,k),96,t,'FFB04A'); cloud(c,(t*14+700)%1500-200,480,.9,'FFC9A8'); cloud(c,(t*9+100)%1500-200,700,.6,'FFC9A8')
    c.move_to(-300,1500); [c.line_to(x,1330-60*math.sin((x+sx*.1)*.006)) for x in range(-300,1400,30)]; c.line_to(1400,1500); c.close_path(); fill(c,'C98A6A')
    for i in range(6): x=(i*330-sx*.35)%1980-420; leaftree(c,x,1410,.95+.1*(i%2),1,t+i)
    c.rectangle(-400,1400,1900,1000); p=C.LinearGradient(0,1400,0,1920); p.add_color_stop_rgb(0,*hx('D9A25A')); p.add_color_stop_rgb(1,*hx('9A5A3A')); c.set_source(p); c.fill(); c.rectangle(-400,1500,1900,190); out(c,'E9CDA0',7)
    for i in range(4): x=(i*560+200-sx*.8)%2240-500; lamp(c,x,1490)
    r=random.Random(6)
    for i in range(90): x=(r.uniform(0,2100)-sx)%2100-500; y=r.uniform(1425,1900); ell(c,x,y,13,7); fill(c,('C8502E','EDA03C','D9772E','F3BE55')[i%4],.9)
    c.restore()
def kite(c,x,y,t,s=1):
    c.save(); c.translate(x,y); c.rotate(.3+.15*math.sin(t*2.4)); c.scale(s,s); c.move_to(0,80); [c.curve_to(26*(-1)**i,100+44*i,-26*(-1)**i,110+44*i,8*math.sin(t*4+i),124+44*i) for i in range(4)]; stroke(c,INK,5); c.move_to(0,-90); c.line_to(62,-10); c.line_to(0,84); c.line_to(-62,-10); c.close_path(); out(c,'E2574C',8); c.move_to(0,-90); c.line_to(62,-10); c.line_to(0,-10); c.close_path(); fill(c,'F5C83A'); c.move_to(0,84); c.line_to(-62,-10); c.line_to(0,-10); c.close_path(); fill(c,'4C9ED0'); c.move_to(0,-90); c.line_to(0,84); c.move_to(-62,-10); c.line_to(62,-10); stroke(c,INK,5); c.restore()
# ---- added with video 19 (The lighthouse): stormy sea, small boat, lighthouse, lamp room, pier
P.update(
 marla=dict(top='F2B632',cut='hoodie',trim='2F5D8A',hair='bun',haircol='B9BECB',hat='none',shoe='2F5D8A',skin='F0C9A2'),
 finn=dict(top='E9E2D0',cut='overall',trim='2F7F8F',beard='B5622B',hat='beanie',hatcol='2F5D8A',shoe='5A3A28',skin='F3CBA0'),
 wren=dict(top='E2574C',cut='hoodie',trim='FFF3D6',hair='pigtails',haircol='B5622B',hat='none',shoe='F5C83A',skin='F9DEC0',size=.7))
def wv(x,t,a,l,s,o=0): return a*math.sin(x/l+t*s+o)+.4*a*math.sin(x/l*2.3-t*s*1.3+o)
def swell(c,y,t,a,l,s,o,c1,c2,foam=.7,x0=-500,x1=1600,depth=700):
    """one band of waves; a height, l length, s speed, o phase. A boat rides it at y+wv(x,t,a,l,s,o)"""
    c.move_to(x0,y+2600); [c.line_to(x,y+wv(x,t,a,l,s,o)) for x in range(x0,x1+20,20)]; c.line_to(x1,y+2600); c.close_path(); p=C.LinearGradient(0,y-a,0,y+depth); p.add_color_stop_rgb(0,*hx(c1)); p.add_color_stop_rgb(1,*hx(c2)); c.set_source(p); c.fill()
    if foam:
        c.move_to(x0,y+wv(x0,t,a,l,s,o)); [c.line_to(x,y+wv(x,t,a,l,s,o)) for x in range(x0,x1+20,20)]; c.set_source_rgba(.93,.97,1,foam); c.set_line_width(5+a*.09); c.set_line_cap(1); c.stroke()
        for i in range(12): x=(i*181+t*30*s)%(x1-x0)+x0; q=y+60+(i*53)%190; q+=wv(x,t,a*.6,l,s,o); c.move_to(x,q); c.curve_to(x+26,q-11,x+62,q-11,x+90,q); c.set_source_rgba(1,1,1,.22*foam+.05); c.set_line_width(6); c.stroke()
def nightsky(c,t,storm=1,fl=0):
    vgrad(c,mix('0A1130','1A2036',storm),mix('38508C','4A5878',storm),0,1300)
    if storm<.5: stars(c,t,70); moon(c,250,420,66)
    else:
        for i in range(9): x=(i*230+t*(34+8*(i%3)))%1900-400; y=140+(i*97)%420; cloud(c,x,y,2.1,mix('2E3654','C9D3F2',fl*.8))
    if fl>.01: tint(c,'DCE6FF',.5*fl)
def bolt(c,x,y,a,s=1):
    if a<.05: return
    c.save(); c.translate(x,y); c.scale(s,s); glow(c,20,240,420,'DCE6FF',.5*a); c.move_to(0,0); [c.line_to(*q) for q in((-46,150),(6,146),(-60,330),(14,318),(-30,520),(70,270),(6,276),(66,110),(22,112),(50,0))]; c.close_path(); fill(c,'FFF9D8',a); c.restore()
def beam(c,x,y,an,ln=1900,sp=.12,a=.5,col='FFEFA8'):
    """cone of light from x,y in direction an (radians, 0 right)"""
    p=C.RadialGradient(x,y,0,x,y,ln); h=hx(col); p.add_color_stop_rgba(0,*h,a); p.add_color_stop_rgba(.6,*h,a*.45); p.add_color_stop_rgba(1,*h,0); c.move_to(x,y); c.line_to(x+ln*math.cos(an-sp),y+ln*math.sin(an-sp)); c.line_to(x+ln*math.cos(an+sp),y+ln*math.sin(an+sp)); c.close_path(); c.set_source(p); c.fill()
def searock(c,x,y,s,seed=1,col='4A5068'):
    c.save(); c.translate(x,y); c.scale(s,s); r=random.Random(seed); c.move_to(-190,120); [c.line_to(-170+68*i,-(40+150*math.sin(math.pi*(i+.4)/5.6))*r.uniform(.8,1.2)) for i in range(6)]; c.line_to(200,120); c.close_path(); out(c,col,9); c.move_to(-60,-120); c.line_to(-30,-40); c.line_to(-60,40); c.move_to(50,-150); c.line_to(70,-50); c.set_source_rgba(.05,.05,.1,.4); c.set_line_width(7); c.stroke(); c.restore()
def lighthouse(c,x,y,s,t,on=1,fig_=None):
    """x,y = foot of the tower; lamp is at y-700*s"""
    c.save(); c.translate(x,y); c.scale(s,s); T=lambda q:L(118,74,q/600); on and glow(c,0,-700,360,'FFE59A',.8)
    c.move_to(-118,0); c.line_to(-74,-600); c.line_to(74,-600); c.line_to(118,0); c.close_path(); out(c,'F6F1E6',9)
    for a,b in((90,210),(330,450)): c.move_to(-T(a),-a); c.line_to(-T(b),-b); c.line_to(T(b),-b); c.line_to(T(a),-a); c.close_path(); out(c,'D2453F',7)
    for q in(270,520): rr(c,-18,-q-30,36,56,18); out(c,'FFE08A' if on else '3A4668',6)
    rr(c,-36,-96,72,100,30); out(c,'6B4530',7)
    c.rectangle(-58,-770,116,150); out(c,'FFF2B8' if on else '3C4A6C',8); [(c.move_to(q,-770),c.line_to(q,-620),stroke(c,INK,6)) for q in(-22,22)]
    if on: ell(c,0,-700,30,36); fill(c,'FFFFFF')
    c.move_to(-76,-766); c.curve_to(-60,-860,60,-860,76,-766); c.close_path(); out(c,'D2453F',8); c.move_to(0,-838); c.line_to(0,-884); stroke(c,INK,9)
    fig_ and fig_(c)
    rr(c,-104,-626,208,28,8); out(c,'46506A',7); [(c.move_to(q,-622),c.line_to(q,-676),stroke(c,INK,6)) for q in range(-98,100,28)]; c.move_to(-102,-676); c.line_to(102,-676); stroke(c,INK,8); c.restore()
def boat(c,x,y,s,rot,ppl=None,t=0,lamp_=1,col='D9763A'):
    """small open boat, x,y = water line in the middle; ppl(c) draws the people, feet hidden in the hull"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); lamp_ and glow(c,-196,-172,170,'FFC766',.6); bar(c,-196,-20,-196,-190,9,'8A5A38'); rr(c,-214,-212,36,46,10); out(c,'FFE39A' if lamp_ else 'B9C4CC',6)
    ppl and ppl(c); c.move_to(-240,-66); c.curve_to(-120,-34,120,-34,262,-92); c.curve_to(236,20,180,74,130,78); c.line_to(-150,78); c.curve_to(-206,60,-236,0,-240,-66); c.close_path(); out(c,col,9); c.move_to(-234,-34); c.curve_to(-120,0,120,0,248,-54); stroke(c,'FFF3D6',11); c.restore()
def lamproom(c,t,on=1,fl=0,boats=0,seen='0',lev=0,storm=1):
    """top of the lighthouse: windows with the sea, lamp at 800, lever at 560, board at 250. lev 0 up .. 1 down"""
    c.save(); c.rectangle(-400,-600,1900,2100); fill(c,'35566B'); [(c.move_to(-400,q),c.line_to(1500,q),c.set_source_rgba(0,0,0,.13),c.set_line_width(6),c.stroke()) for q in range(-560,1420,70)]
    c.save(); c.rectangle(-60,600,1200,420); c.clip(); c.save(); c.translate(0,220); nightsky(c,t,storm,fl); c.restore()
    for i in range(3): swell(c,850+i*52,t,(16 if storm>.5 else 6)-2*i,90,1.8 if storm>.5 else .8,i*2,mix('2F4A78','24508A',1-storm),'14223F',.5)
    for i in range(boats): x=70+i*150+20*math.sin(t*.7+i); y=880+(i*67)%110+4*math.sin(t*2+i); boat(c,x,y,.16,.04*math.sin(t*1.7+i),None,t,1,('D9763A','3FA0A8','E2574C','F5C83A')[i%4]); glow(c,x-30,y-28,46,'FFD27A',.9)
    storm>.5 and rain(c,t,60); c.restore()
    c.rectangle(-60,600,1200,420); stroke(c,INK,26); c.rectangle(-60,600,1200,420); stroke(c,'E9DCC0',14)
    for x in(300,660,1010): c.move_to(x,600); c.line_to(x,1020); stroke(c,INK,20); c.move_to(x,600); c.line_to(x,1020); stroke(c,'E9DCC0',10)
    c.rectangle(-400,1424,1900,1000); fill(c,'7A4E38'); [(c.rectangle(-400,1424+i*82,1900,5),fill(c,'000000',.15)) for i in range(8)]; c.rectangle(-400,1398,1900,28); out(c,'E9DCC0',5)
    # board
    rr(c,90,1080,310,210,14); out(c,'22363A',12); text(c,'BOATS HELPED',36,245,1086,'E9F2E4',1,800,ltr=True); text(c,seen,104,245,1112,'FFD98A',1,900,ltr=True)
    # lamp
    if on: glow(c,850,1130,760,'FFE59A',.75*on)
    c.move_to(760,GY-10); c.line_to(790,1330); c.line_to(910,1330); c.line_to(940,GY-10); c.close_path(); out(c,'46506A',9); rr(c,744,1300,212,40,12); out(c,'C98A3A',8)
    ell(c,850,1140,118,170); out(c,mix('6F8C9C','FFF0A8',on),10)
    for q in(-110,-60,-10,40,90): w=118*math.sqrt(max(0,1-(q/170)**2)); c.move_to(850-w,1140+q); c.curve_to(850-w*.5,1140+q+18,850+w*.5,1140+q+18,850+w,1140+q); c.set_source_rgba(.14,.1,.12,.35); c.set_line_width(6); c.stroke()
    if on: ell(c,850,1140,44+4*math.sin(t*9),64); fill(c,'FFFFFF',on)
    rr(c,770,956,160,30,12); out(c,'C98A3A',7)
    # lever
    rr(c,566,1424,88,GY-1424,12); out(c,'8A929C',8); a=L(-.75,.75,lev); bar(c,610,1440,610+150*math.sin(a),1440-150*math.cos(a),12,'CDD3DA'); ell(c,610+150*math.sin(a),1440-150*math.cos(a),22,22); out(c,'E2574C',7)
    if on<1: tint(c,'070A20',.52*(1-on)*(1-.6*fl))
    c.restore()
def pier(c,t):
    """calm dawn sea on the left, wooden pier (people at GY), foot of the lighthouse on the right"""
    c.save(); sky(c,'6E8AD0','FFD9A8'); sun(c,250,1060,96,t,'FFB95A'); cloud(c,(t*12+560)%1500-200,380,1.1,'FFE3D0'); cloud(c,(t*8+60)%1500-200,640,.7,'FFE3D0')
    for i in range(4): swell(c,1130+i*70,t,7,110,.9,i*2,mix('F2B08A','5E9CC4',i/3),'2F6F9A',.45)
    c.restore()
def pier2(c,t,op=0):
    c.rectangle(230,1500,1400,140); out(c,'B57E4E',8); [(c.move_to(x,1500),c.line_to(x-24,1640),c.set_source_rgba(.2,.1,.05,.4),c.set_line_width(6),c.stroke()) for x in range(300,1500,78)]; [bar(c,x,1650,x,2000,26,'7A4E30') for x in(290,640,990)]
    c.move_to(700,1500); c.line_to(760,300); c.line_to(1500,300); c.line_to(1500,1500); c.close_path(); out(c,'F6F1E6',10); c.move_to(724,1060); c.line_to(740,700); c.line_to(1500,700); c.line_to(1500,1060); c.close_path(); out(c,'D2453F',8); door(c,905,1500,op,190,400,'6B4530')
# ---- added with video 22 (The wrong turn): country road, open car, cow, farmer, road sign, map
P.update(
 dan=dict(top='E8F0F2',cut='plain',hair='short',haircol='2B1B1A',beard='2B1B1A',hat='none',shoe='C2703A',skin='E9BD8E'),
 dot=dict(top='F5C83A',cut='dress',trim='E2574C',hair='curly',haircol='7A3B22',hat='none',shoe='3FA0A8',skin='E9BD8E',size=.72),
 gus=dict(top='C2453D',cut='overall',trim='4C7A9E',beard='E4E4E4',hat='straw',shoe='5A3A28',skin='F3CBA0',size=1.02))
def country(c,t,sx=0,sn=1):
    """fields at midday; people on the verge at GY, road in front of them (y 1640-1860). sx = distance driven"""
    c.save(); sky(c,'58B8F0','F3F7D8'); sn and sun(c,860,360,78,t); cloud(c,(t*12+200-sx*.05)%1500-200,430,1.1); cloud(c,(t*8+900-sx*.03)%1500-200,640,.8)
    for yy,am,k,col in((1180,80,.08,'A9CF9A'),(1270,60,.18,'8CC06A')): c.move_to(-500,1600); [c.line_to(x,yy-am*math.sin((x+sx*k)*.005+yy)) for x in range(-500,1620,30)]; c.line_to(1600,1600); c.close_path(); fill(c,col)
    for i in range(3): x=(i*700+300-sx*.18)%2100-500; c.rectangle(x,1190,120,90); out(c,'C2453D',6); c.move_to(x-14,1196); c.line_to(x+60,1130); c.line_to(x+134,1196); c.close_path(); out(c,'F3E7D0',6); c.rectangle(x+42,1226,36,54); out(c,'F3E7D0',5)
    c.rectangle(-500,1340,2200,1000); fill(c,'F0C94E')
    for j in range(5):
        y=1350+j*22; z=.5+j*.13
        for i in range(30): x=(i*78+j*31-sx*(.3+.08*j))%2340-600; c.move_to(x,y+20); c.curve_to(x+4*math.sin(t*2+i),y,x+8*math.sin(t*2+i),y-14,x+10*math.sin(t*2+i),y-26*z); stroke(c,('D9A832','E8BC40')[j%2],7*z)
    c.rectangle(-500,1470,2200,1000); p=C.LinearGradient(0,1470,0,1920); p.add_color_stop_rgb(0,*hx('86C75F')); p.add_color_stop_rgb(1,*hx('4E9447')); c.set_source(p); c.fill()
    for i in range(11): x=(i*210-sx)%2310-600; bar(c,x,1500,x,1408,13,'E9DCC0')
    [bar(c,-500,q,1700,q,9,'E9DCC0') for q in(1430,1466)]
    r=random.Random(5)
    for i in range(40): x=(r.uniform(0,2200)-sx)%2200-560; y=r.uniform(1510,1625); [ (c.move_to(x+a*.5,y),c.line_to(x+a,y-22)) for a in(-8,0,8)]; stroke(c,'3F8A45',4); i%4==0 and (ell(c,x,y-26,8,8),fill(c,('FFFFFF','F7A8C0','E2574C')[i%3]))
    c.rectangle(-500,1640,2200,230); fill(c,'6C7078'); c.rectangle(-500,1640,2200,9); fill(c,'F3EDE0',.8); c.rectangle(-500,1861,2200,9); fill(c,'F3EDE0',.8); [(c.rectangle((i*240-sx)%2400-600,1748,130,14),fill(c,'F5E9C8')) for i in range(10)]
    c.restore()
def _cowbody(c,t):
    [(ell(c,0,4,190-14*i,18-3*i),fill(c,'1A1030',.075)) for i in range(4)]
    for q in(-120,92): bar(c,q+22,-90,q+22,-6,26,'DAD3CC'); 
    w=12*math.sin(t*2.6); c.move_to(-160,-210); c.curve_to(-206,-190,-196+w,-110,-190+w,-80); stroke(c,INK,12); ell(c,-190+w,-72,13,20); out(c,'4A3A3A',5)
    ell(c,-40,-92,34,24); out(c,'F7B7B7',6); rr(c,-168,-250,320,160,70); out(c,'FBF8F2',9); c.save(); rr(c,-164,-246,312,152,66); c.clip(); [(ell(c,a,b,p,q),fill(c,'3A2F33')) for a,b,p,q in((-110,-220,62,44),(20,-130,58,40),(70,-240,40,30))]; c.restore()
    for q in(-128,100): bar(c,q,-100,q,-4,28,'FBF8F2'); rr(c,q-19,-20,38,24,7); out(c,'4A3A3A',5)
def cow(c,x,y,s=1,face=1,t=0,mood='chew',hold=None,shades=0,eat=0,head=0):
    """x,y ground point; mood chew | shock | laugh; hold(c) at the mouth"""
    c.save(); c.translate(x,y); c.scale(s*face,s); head or _cowbody(c,t)
    ch=7*math.sin(t*9) if mood=='chew' else 0; c.translate(178,-262+4*math.sin(t*2)); mood=='laugh' and c.rotate(.12*math.sin(t*18)); c.rotate(.35*eat)
    for q in(-1,1): c.save(); c.translate(q*52,-34); c.rotate(q*(.35+.1*math.sin(t*4))); ell(c,q*24,0,34,17); out(c,'E9B8A8' if q>0 else '3A2F33',6); c.restore(); c.move_to(q*26,-56); c.curve_to(q*34,-84,q*20,-96,q*12,-100); stroke(c,INK,18); c.move_to(q*26,-56); c.curve_to(q*34,-84,q*20,-96,q*12,-100); stroke(c,'EBDDB8',9)
    rr(c,-56,-66,112,140,50); out(c,'FBF8F2',8); ell(c,-26,-24,26,34); fill(c,'3A2F33')
    for q in(-1,1):
        if mood=='shock': ell(c,q*25,-16,19,22); out(c,'FFFFFF',5); ell(c,q*25+2,-14,6,7); fill(c,INK)
        elif mood=='laugh': c.move_to(q*25-13,-10); c.curve_to(q*25-5,-24,q*25+5,-24,q*25+13,-10); stroke(c,'FFFFFF' if q<0 else INK,6)
        else: ell(c,q*25,-14,10,13); out(c,'FFFFFF',3); ell(c,q*25+2,-12,6,8); fill(c,INK)
    if shades: [(rr(c,q*27-23,-32,46,32,10),out(c,'20243A',5)) for q in(-1,1)]; bar(c,-6,-22,6,-22,3,'20243A')
    if mood in('shock','laugh'): ell(c,0,84,20,18); out(c,'8E2430',6)
    ell(c,ch*.7,50+abs(ch)*.4,60,36); out(c,'F7B7B7',7); [(ell(c,q*22+ch*.7,44,7,9),fill(c,'A8605E')) for q in(-1,1)]
    if mood=='chew': c.move_to(-16+ch,66); c.curve_to(-6+ch,74,8+ch,74,20+ch,64); stroke(c,'A8605E',5)
    if hold: c.save(); c.translate(ch,78); hold(c); c.restore()
    bar(c,-26,92,26,92,8,'C2453D') if mood=='chew' else None; ell(c,0,108,16,17); out(c,'F5C83A',6); c.restore()
def cabrio(c,x,y,s=1,t=0,run=1,ppl=None,col='3FA0A8',bags=1):
    """open car driving right; x centre, y = under the wheels. ppl(c) draws people behind the door (their GY about 40)"""
    c.save(); c.translate(x,y); c.scale(s,s); b=run*3*math.sin(t*23); [(ell(c,0,4,330-20*i,22-3*i),fill(c,'1A1030',.09)) for i in range(4)]; c.save(); c.translate(0,b)
    if bags: rr(c,-300,-250,130,90,14); out(c,'C98A4E',7); bar(c,-250,-254,-220,-254,8,'8A5230'); c.save(); c.translate(-215,-268); ell(c,0,0,50,30); out(c,'F7A8C0',7); ell(c,0,0,20,10); out(c,'6FAFD0',5); c.restore()
    c.move_to(150,-186); c.line_to(112,-300); stroke(c,INK,15); c.move_to(150,-186); c.line_to(112,-300); stroke(c,'BFE3F2',6)
    if ppl: c.save(); c.rectangle(-600,-1200,1200,1130); c.clip(); ppl(c); c.restore()
    c.move_to(-320,-60); c.curve_to(-340,-170,-300,-186,-250,-186); c.line_to(160,-186); c.curve_to(270,-178,330,-160,330,-60); c.line_to(300,-40); c.line_to(-300,-40); c.close_path(); out(c,col,10); c.move_to(-318,-104); c.line_to(326,-104); stroke(c,'FFF3D6',10); rr(c,-70,-176,170,120,16); c.set_source_rgba(.05,.1,.12,.35); c.set_line_width(6); c.stroke(); rr(c,44,-156,40,14,6); out(c,'CDD3DA',4); ell(c,316,-128,18,24); out(c,'FFF3B8',6); rr(c,280,-62,66,24,10); out(c,'CDD3DA',6); rr(c,-346,-62,66,24,10); out(c,'CDD3DA',6); c.restore()
    for q in(-190,200):
        ell(c,q,-48,58,58); out(c,'2B2B33',9); c.save(); c.translate(q,-48); c.rotate(t*13*run); ell(c,0,0,30,30); out(c,'E9ECEF',6); [bar(c,-20*math.cos(a),-20*math.sin(a),20*math.cos(a),20*math.sin(a),3,'8A929C') for a in(0,1.57)]; c.restore()
    c.restore()
def roadsign(c,x,y,s1,s2=None,q=1,wob=0):
    bar(c,x,y,x,y-330,15,'8A5230')
    for i,(w,d) in enumerate(((s1,q),(s2,-q))):
        if not w: continue
        c.save(); c.translate(x,y-300+92*i); c.rotate(wob*math.sin(i+1)); c.move_to(-120*d,-36); c.line_to(96*d,-36); c.line_to(146*d,0); c.line_to(96*d,36); c.line_to(-120*d,36); c.close_path(); out(c,('F5F0DC','F5C83A')[i],7); text(c,w,46,-8*d,-46,INK,1,900,ltr=True); c.restore()
def roadmap(c,up=0,s=1,bite=0):
    """unfolded map in the hands, up = drawn upside down"""
    c.save(); c.scale(s,s); up and c.rotate(math.pi); w=[-120,-60,0,60,120]; k=lambda i:8*(i%2)
    c.move_to(w[0],-80); [c.line_to(q,-80+k(i)) for i,q in enumerate(w)]; 
    if bite: c.line_to(120,-20); c.curve_to(70,-30,80,10,50,16); c.curve_to(60,40,40,60,60,80)
    else: c.line_to(120,80)
    [c.line_to(q,80+k(i)) for i,q in list(enumerate(w))[(2 if bite else 3)::-1]]; c.close_path(); out(c,'F7EFD2',7); c.move_to(-110,40); c.curve_to(-60,-40,-20,60,30,-10); stroke(c,'E2574C',7); ell(c,-70,-36,26,16); fill(c,'8CC06A'); ell(c,-20,52,30,14); fill(c,'6FAFD0'); text(c,'MAP',40,-30,-86,'5A3A28',1,900,ltr=True); c.restore()
def swimring(c,x=0,y=0,s=1): c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,86,30); c.set_source_rgb(*hx(INK)); c.set_line_width(44); c.stroke(); ell(c,0,0,86,30); c.set_source_rgb(*hx('F7A8C0')); c.set_line_width(28); c.stroke(); c.restore()
# ---- added with video 20 (The heavy backpack): dunes from dawn to morning, backpack, word stones, camel, palms
def _turban(c,k,t): c.move_to(-92,-34); c.curve_to(-120,-120,-40,-156,10,-140); c.curve_to(80,-150,120,-90,92,-32); c.curve_to(40,-62,-40,-62,-92,-34); out(c,k.get('hatcol','F4EFE2'),8); [(c.move_to(-90+26*i,-50-14*i),c.curve_to(-30+20*i,-100-8*i,30+14*i,-90-10*i,88-4*i,-50-16*i),c.set_source_rgba(.2,.1,.05,.3),c.set_line_width(5),c.stroke()) for i in range(3)]; c.move_to(-88,-36); c.curve_to(-128,10,-116,60,-126,110+6*math.sin(t*3)); c.line_to(-92,104); c.curve_to(-88,50,-94,10,-70,-40); c.close_path(); out(c,k.get('hatcol','F4EFE2'),6)
HAT['turban']=_turban
P.update(
 kai=dict(top='3F8FC9',cut='plain',hair='curly',haircol='1E1614',hat='none',shoe='E2574C',skin='C98F62'),
 yusuf=dict(top='2F7F78',cut='dress',trim='F5C83A',beard='EDEDED',hat='turban',shoe='8A5A38',skin='B87A4E',size=1.02),
 rik=dict(top='8A5BB5',cut='hoodie',trim='F5C83A',hair='spiky',haircol='D9A441',hat='none',shoe='2B2F4A',skin='F9DEC0'),
 tess=dict(top='D9568A',cut='dress',hair='long',haircol='7A3B22',hat='none',shoe='2B2F4A',skin='F3CBA0'),
 bob=dict(top='5E9A5A',cut='overall',trim='4A3A6A',hair='short',haircol='1E1614',hat='none',shoe='C2703A',skin='E9BD8E',size=1.05))
def dunes(c,t,k=0,sx=0,front=1):
    """desert, people at GY. k 0 dawn, 1 morning, 2 hot noon; sx = distance walked"""
    R=[('3C3F86','FFB08A','C98AA0','B5677A','E8A07A','A85A5A'),('5FA8DC','FFE3B8','E9BE93','D99A6A','F2C487','C07F4E'),('4FB0EA','FFF2CC','F0D09A','E3AE6C','FAD893','D9984F')]; a,b,f,m,g1,g2=pal(R,k); c.save(); vgrad(c,a,b,200,1350)
    if k<.6: c.push_group(); stars(c,t,34); c.pop_group_to_source(); c.paint_with_alpha(cl(1-k/.6)*.8)
    sun(c,L(820,760,k/2),L(1120,360,cl(k/1.6)),L(100,80,cl(k)),t,mix('FF9A5A','FFD24A',k))
    def ridge(base,am,l,o,q,col,sh):
        F=lambda x:base-am*(.5+.5*math.sin((x+sx*q)/l+o))**1.6-am*.25*math.sin((x+sx*q)/l*.43+o*2); c.move_to(-500,2400); [c.line_to(x,F(x)) for x in range(-500,1620,16)]; c.line_to(1610,2400); c.close_path(); fill(c,col)
        n0=int(((-500+sx*q)/l+o-1.57)/6.283)
        for n in range(n0,n0+7):
            x=((n*6.283+1.57)-o)*l-sx*q
            if -700<x<1700: c.move_to(x,F(x)); [c.line_to(x+j*l*.1,F(x+j*l*.1)) for j in range(1,28)]; c.line_to(x+l*1.2,F(x)+am*1.7+90); c.curve_to(x+l*.5,F(x)+am*1.0,x-l*.25,F(x)+am*.5,x,F(x)); c.close_path(); fill(c,sh,.55)
    ridge(1330,210,170,1,.06,f,mix(f,m,.8)); ridge(1420,150,120,3,.16,m,mix(m,g2,.6))
    if front:
        c.move_to(-500,1450); [c.line_to(x,1452+14*math.sin((x+sx)*.006)) for x in range(-500,1620,30)]; c.line_to(1610,2400); c.line_to(-500,2400); c.close_path(); p=C.LinearGradient(0,1440,0,1950); p.add_color_stop_rgb(0,*hx(g1)); p.add_color_stop_rgb(1,*hx(g2)); c.set_source(p); c.fill(); sandlines(c,sx,mix(g2,g1,.35))
    c.restore()
def sandlines(c,sx,col,y0=1500):
    r=random.Random(3)
    for i in range(26): x=(r.uniform(0,2200)-sx)%2200-560; y=y0+i*16; w=r.uniform(50,130); c.move_to(x,y); c.curve_to(x+w*.3,y-9,x+w*.7,y-9,x+w,y); c.set_source_rgba(*hx(col),.6); c.set_line_width(5); c.set_line_cap(1); c.stroke()
def wstone(c,x,y,s=1,w='',rot=0,col='8E8A92'):
    """stone with a word, centre at x,y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); v=[(-92,10),(-74,-40),(-20,-58),(46,-52),(88,-14),(84,32),(30,54),(-52,50)]; c.move_to(*v[0]); [c.line_to(*q) for q in v[1:]]; c.close_path(); out(c,col,8/s**.4)
    if w: c.get_matrix().as_tuple()[0]*c.get_matrix().as_tuple()[3]-c.get_matrix().as_tuple()[1]*c.get_matrix().as_tuple()[2]<0 and c.scale(-1,1); text(c,w,48,0,-54,'FFFFFF',1,900,ltr=True)
    c.restore()
def pack(c,x,y,s,size=0,face=1,hip=205,lean=0,t=0,flat_=0):
    """backpack: draw BEFORE the person with the same x,y,s,face,hip,lean. size 0 small .. 1 huge"""
    c.save(); c.translate(x,y); c.scale(s*face,s); c.translate(0,-hip); c.rotate(lean); w=L(70,235,size); h=L(140,310,size); b=3*math.sin(t*9)*size; c.translate(-30,-172)
    if size>.25:
        for i,(a,q) in enumerate(((.75,-6),(.4,-22),(.12,-4))[:1+int(size*2.9)]): wstone(c,-w*a,q-10*size+b,.62*(.6+.5*size),'',i,('8E8A92','A39E9C','7C7884')[i])
    rr(c,-w,b*.4,w,h*(1-.35*flat_),L(26,54,size)); out(c,'C2703A',9); rr(c,-w*.92,h*.48,w*.7,h*.34,16); out(c,'A85A30',7); rr(c,-w-4,b*.4-4,w+4,h*.3,L(22,40,size)); out(c,'D98A4E',8); ell(c,-w*.5,h*.3,9,9); out(c,'F5C83A',4); c.restore()
def straps(c,x,y,s,face=1,hip=205,lean=0): c.save(); c.translate(x,y); c.scale(s*face,s); c.translate(0,-hip); c.rotate(lean); c.move_to(-26,-166); c.curve_to(26,-160,30,-90,-36,-60); stroke(c,INK,17); c.move_to(-26,-166); c.curve_to(26,-160,30,-90,-36,-60); stroke(c,'A85A30',9); c.restore()
def camel(c,x,y,s=1,face=1,t=0,run=0,mood='calm'):
    """x,y ground point; run = distance walked"""
    F_,D='D9A566','BE8848'; c.save(); c.translate(x,y); c.scale(s*face,s); [(ell(c,0,4,220-16*i,20-3*i),fill(c,'1A1030',.075)) for i in range(4)]; p=run/52
    def leg(a,o,col):
        f=(a+44*math.sin(p+o),-max(0,26*math.cos(p+o))) if run else (a,0); e,f=ik((a,-215),f,118,118,1 if a<0 else -1)
        for w,h in((38,INK),(24,col)): c.move_to(a,-215); c.line_to(*e); c.line_to(*f); stroke(c,h,w)
        ell(c,f[0]+6,f[1]-6,26,13); out(c,'8A5A38',5)
    leg(-120,2.6,D); leg(120,.9,D); w=10*math.sin(t*2.4); c.move_to(-176,-300); c.curve_to(-216,-280,-206+w,-220,-206+w,-190); stroke(c,INK,12); ell(c,-206+w,-180,12,20); out(c,'6B4530',5)
    c.move_to(-180,-270); c.curve_to(-190,-350,-110,-370,-80,-372); c.curve_to(-50,-480,50,-480,76,-372); c.curve_to(120,-364,150,-350,178,-330); c.curve_to(214,-300,236,-330,236,-400); c.line_to(236,-470); c.line_to(306,-470); c.curve_to(316,-330,290,-220,176,-206); c.curve_to(90,-180,-90,-180,-150,-206); c.curve_to(-176,-216,-182,-240,-180,-270); c.close_path(); out(c,F_,9)
    leg(-92,0,F_); leg(148,3.3,F_)
    c.move_to(-96,-376); c.curve_to(-50,-470,50,-470,92,-376); c.line_to(104,-250); c.line_to(-108,-250); c.close_path(); out(c,'C2453D',8); [(c.move_to(-104+4*i,-280-34*i),c.line_to(100-3*i,-280-34*i),stroke(c,q,8)) for i,q in enumerate(('F5C83A','2F7F78','F5C83A'))]; [(c.move_to(q,-250),c.line_to(q,-228),stroke(c,'F5C83A',7)) for q in range(-98,104,28)]
    c.translate(270,-486+3*math.sin(t*2)); ell(c,-20,-40,13,24); out(c,D,6); c.move_to(-46,-6); c.curve_to(-50,-66,40,-66,64,-34); c.curve_to(120,-30,130,30,84,36); c.curve_to(40,44,-40,40,-46,-6); c.close_path(); out(c,F_,8); m=6*math.sin(t*7); c.move_to(62,16); c.curve_to(80,24+m*.5,100,20+m*.5,112,8); stroke(c,INK,6); ell(c,106,-8,5,4); fill(c,INK)
    if mood=='calm': c.move_to(4,-22); c.curve_to(12,-12,28,-12,36,-22); stroke(c,INK,7)
    else: ell(c,20,-24,9,12); fill(c,INK); ell(c,23,-28,3,4); fill(c,'FFFFFF')
    c.move_to(50,-44); c.line_to(48,34); stroke(c,'C2453D',9); c.restore()
def palm(c,x,y,s,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-16,0); c.curve_to(-6,-120,10,-220,40,-320); c.line_to(62,-316); c.curve_to(36,-210,20,-110,22,0); c.close_path(); out(c,'9A6A42',7)
    for i,a in enumerate((-2.9,-2.4,-1.8,-1.2,-.6,-.1)): w=.06*math.sin(t*1.8+i); c.save(); c.translate(50,-318); c.rotate(a+w); c.move_to(0,0); c.curve_to(50,-50,130,-46,176,16); c.curve_to(120,-6,60,-4,0,0); c.close_path(); out(c,('4FA05A','3F8A45')[i%2],6); c.restore()
    [(ell(c,40+20*i,-306,12,12),out(c,'A8642E',4)) for i in range(2)]; c.restore()
# ---- added with video 21 (The broken violin): metro platform in winter, train, violin player, broom, notes
P.update(
 jun=dict(top='7A2E3A',cut='hoodie',trim='F2D7A0',hair='short',haircol='1B1718',hat='none',shoe='2B2F4A',skin='F6D3A8'),
 rosa=dict(top='F2A541',cut='overall',trim='2F8F9A',hair='bun',haircol='2B1B1A',hat='none',shoe='F2F2E8',skin='B87A4E',size=.98),
 vic=dict(top='6A7284',cut='suit',trim='C2453D',hair='short',haircol='8A8E98',beard='8A8E98',hat='none',shoe='1E1A1C',skin='F3CBA0',size=1.05),
 lena=dict(top='C2453D',cut='dress',trim='FFF3D6',hair='long',haircol='E0B050',hat='none',shoe='3A2E3A',skin='F9DEC0'),
 momo=dict(top='6CC25F',cut='hoodie',trim='FFF3D6',hat='beanie',hatcol='F2A541',shoe='E2574C',skin='F9DEC0',size=.68),
 theo=dict(top='3E5C8A',cut='hoodie',trim='F5C83A',hat='beanie',hatcol='8A5BB5',shoe='F2F2E8',skin='8A5A3A'),
 iris=dict(top='8A5BB5',cut='dress',trim='F5C83A',hair='curly',haircol='8A3A22',hat='none',glasses=1,shoe='2B2F4A',skin='E9BD8E'))
def train(c,x,t,ppl=(),col='3FA0A8'):
    """long metro train behind the platform; x = left end; ppl = [(x in train, name, mood)] at the windows"""
    n=1500; c.save(); c.translate(x,0); rr(c,0,880,n,520,46); out(c,'E9ECEF',10); c.rectangle(5,1236,n-10,60); fill(c,col); c.rectangle(5,1312,n-10,14); fill(c,'F5B82E')
    for i in range(5):
        a=60+i*290; rr(c,a,960,190,210,22); out(c,'FFF0C4',8); c.save(); rr(c,a+4,964,182,202,20); c.clip()
        for px,w,m in ppl:
            if a-40<px<a+230: fig(c,w,px,1330,.62,1 if i%2 else -1,lh=(-90,-80+20*math.sin(t*6+px)),rh=(90,-80-20*math.sin(t*6+px)),mood=m,t=t+px)
        c.restore(); rr(c,a,960,190,210,22); stroke(c,INK,8)
        if i<4: rr(c,a+206,944,68,440,10); out(c,'D5DBE2',7); c.move_to(a+240,948); c.line_to(a+240,1380); stroke(c,INK,5)
    c.restore()
def metro(c,t,warm=0,tr=None,ppl=(),clock='18:45',temp='-6 C',sg=1):
    """underground platform, people at GY; warm 0 cold blue, 1 golden; tr = x of the train's left end"""
    c.save(); W1,W2=mix('7E93AE','E8B98A',warm),mix('93A8C2','F4CFA2',warm); c.rectangle(-400,-600,1900,2100); fill(c,W1)
    for j,y in enumerate(range(-600,880,74)):
        for x in range(-400+(60 if j%2 else 0),1500,120): rr(c,x+3,y+3,114,68,6); fill(c,W2,.75)
    c.rectangle(-400,560,1900,60); fill(c,mix('2F5D8A','C2453D',warm)); 
    if sg>0: c.push_group(); rr(c,330,528,420,124,16); out(c,'22304E',10); text(c,'CENTRAL',74,540,524,'FFFFFF',1,900,ltr=True); c.pop_group_to_source(); c.paint_with_alpha(sg)
    rr(c,20,694,230,136,14); out(c,'141A28',9); text(c,clock,56,135,684,'FFC24A',1,900,ltr=True); text(c,temp,38,135,756,'8FC4FF',1,800,ltr=True)
    for x,q in((960,'6CC25F'),): c.rectangle(x-90,680,180,170); out(c,'F4F0E4',8); ell(c,x,750,46,40); fill(c,q); c.rectangle(x-60,806,120,12); fill(c,'8A92A0'); c.rectangle(x-40,826,80,10); fill(c,'B4BAC6')
    c.rectangle(-400,870,1900,560); p=C.LinearGradient(0,870,0,1420); p.add_color_stop_rgb(0,*hx('1A2032')); p.add_color_stop_rgb(1,*hx('2E3448')); c.set_source(p); c.fill(); [bar(c,x,872,x,1400,20,'39415A') for x in range(-300,1500,300)]; bar(c,-400,1372,1500,1372,8,'8A92A0')
    if tr is not None: train(c,tr,t,ppl)
    c.rectangle(-400,1400,1900,1000); p=C.LinearGradient(0,1400,0,1920); p.add_color_stop_rgb(0,*hx(mix('AEB6C6','E6C49C',warm))); p.add_color_stop_rgb(1,*hx(mix('6E7890','A8764E',warm))); c.set_source(p); c.fill(); c.rectangle(-400,1400,1900,26); fill(c,'F5C83A'); c.rectangle(-400,1426,1900,5); fill(c,INK)
    for i in range(6): c.rectangle(-400,1500+i*76+i*i*4,1900,5); fill(c,'000000',.12)
    for i in range(-4,12): c.move_to(540+(i-3.5)*170,1430); c.line_to(540+(i-3.5)*250,1960); c.set_source_rgba(0,0,0,.12); c.set_line_width(5); c.stroke()
    for x in(200,880): c.move_to(x,-600); c.line_to(x,96); stroke(c,INK,7); rr(c,x-150,92,300,34,14); out(c,'FFF6D8',7); c.move_to(x-140,130); c.line_to(x+140,130); c.line_to(x+420,1900); c.line_to(x-420,1900); c.close_path(); c.set_source_rgba(1,.95,L(.95,.7,warm),.07+.05*warm); c.fill()
    c.restore()
def fiddler(c,who,x,y,s,t,pl=1,mood='calm',strings=4,snap=None,lean=0,hipd=0,face=1,low=0):
    """violin player. pl 0..1 bow speed; snap = seconds since a string broke; low 1 = violin lowered at the side"""
    b=math.sin(t*5.2)*pl; hip=205-hipd; rh=(L(74+34*b,60,low),L(26-22*b,120,low)); lh=(L(140,96,low),L(-26,84,low)); s0=s*P[who].get('size',1)
    fig(c,who,x,y,s,face,hip,lh=lh,rh=rh,lean=lean,tilt=L(.16+.03*b,.12,low),mood=mood,t=t,look=.35)
    c.save(); c.translate(x,y); c.scale(s0*face,s0); hx1,hy1=165*math.sin(lean),-hip-165*math.cos(lean); a0=L(math.atan2(-22,130),math.atan2(110,10),low); ox,oy=L(16,96,low),L(4,96-60,low); c.save(); c.translate(hx1+ox,hy1+oy); c.rotate(a0)
    bar(c,96,0,176,0,9,'5A3320'); ell(c,184,-2,11,9); out(c,'5A3320',5); c.move_to(0,0); c.curve_to(0,-40,40,-44,52,-22); c.curve_to(64,-34,104,-34,106,0); c.curve_to(104,34,64,34,52,22); c.curve_to(40,44,0,40,0,0); c.close_path(); out(c,'C8692E',7); [(c.move_to(18,q),c.line_to(172,q*.6),c.set_source_rgba(1,1,.9,.9),c.set_line_width(2.5),c.stroke()) for q in(-6,-2,2,6)[:strings]]; rr(c,66,-14,8,28,3); fill(c,'3A2018')
    if snap is not None: w=math.exp(-1.2*snap)*18*math.sin(snap*30); c.move_to(172,-6); c.curve_to(150,-60-w,110,-50+w,96,-84-w); c.set_source_rgb(1,1,.9); c.set_line_width(4); c.stroke()
    c.restore()
    hxx,hyy=hx1+6+rh[0],hy1+22+rh[1]
    if low<.5: tx,ty=hx1+ox+78,hy1+oy-14; an=math.atan2(ty-hyy,tx-hxx); ln=210; c.move_to(hxx,hyy); c.line_to(hxx+ln*math.cos(an),hyy+ln*math.sin(an)); stroke(c,INK,12); c.move_to(hxx,hyy); c.line_to(hxx+ln*math.cos(an),hyy+ln*math.sin(an)); stroke(c,'C98A4E',5)
    else: c.move_to(hxx,hyy); c.line_to(hxx+60,hyy+150); stroke(c,INK,12); c.move_to(hxx,hyy); c.line_to(hxx+60,hyy+150); stroke(c,'C98A4E',5)
    ell(c,hxx,hyy,16,16); fill(c,INK); c.restore()
def violincase(c,x,y,s=1,coins=0,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-150,-20); c.curve_to(-160,-110,-60,-120,-30,-86); c.curve_to(20,-100,130,-90,150,-20); c.close_path(); out(c,'2B2F4A',8); c.move_to(-134,-24); c.curve_to(-140,-94,-60,-104,-32,-70); c.curve_to(20,-84,116,-76,134,-24); c.close_path(); fill(c,'B5303A'); rr(c,-158,-26,316,44,20); out(c,'2B2F4A',8); rr(c,-140,-24,280,16,8); fill(c,'8E2430')
    r=random.Random(4); [(ell(c,r.uniform(-116,116),-22-r.uniform(0,min(34,coins*1.2)),13,10),out(c,('FFD24A','F2E3C0')[i%4==0],4)) for i in range(coins)]; c.restore()
def broom(c): bar(c,0,-170,0,150,9,'C98A4E'); c.move_to(-26,150); c.line_to(26,150); c.line_to(44,230); c.line_to(-44,230); c.close_path(); out(c,'F5C83A',6)
def note(c,x,y,s=1,col='F5C83A',a=1,k=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.push_group(); ell(c,0,0,17,13); out(c,col,5); c.move_to(15,-2); c.line_to(15,-64); stroke(c,INK,8)
    if k: ell(c,50,-8,17,13); out(c,col,5); c.move_to(65,-10); c.line_to(65,-72); stroke(c,INK,8); c.move_to(15,-62); c.line_to(65,-70); stroke(c,INK,13)
    else: c.move_to(15,-62); c.curve_to(22,-44,44,-44,40,-20); stroke(c,INK,8)
    c.pop_group_to_source(); c.paint_with_alpha(cl(a)); c.restore()
def notes(c,x,y,t,n=6,sp=520,cols=('F5C83A','F7A8C0','8FD07A','8FC4FF')):
    for i in range(n): z=(t*.32+i/n)%1; note(c,x+sp*z*(.5+.5*((i*.618)%1))*(1 if i%3 else -.6)+26*math.sin(t*3+i),y-430*z,.8+.3*(i%2),cols[i%len(cols)],math.sin(math.pi*z)*1.5,i%2)
# ---- added 1 January 2027 (The two gardens): two gardens with a fence, seeds with faces, sunflowers
P.update(ida=dict(top='F4EBD2',cut='overall',trim='5E9A5A',hair='bun',haircol='B5482B',hat='none',shoe='F5C83A',skin='F9DEC0'),
 bo=dict(top='F0883A',cut='overall',trim='3F5FA8',hair='spiky',haircol='2B1B1A',hat='none',shoe='7A3B2A',skin='D9A273',size=1.05))
GSKY=dict(morning=('6CC4EE','F4F6D8'),rain=('6E86A0','C4D2D8'),night=('131C46','43588E'),dawn=('7C8FD0','FFD0B0'),gold=('F29A4E','FFE9B8'),day=('4FB4E8','EAF7E4'))
def bed(c,x,y,w=150,hole=0):
    ell(c,x,y,w,34); out(c,'8A5A38',7); [(ell(c,x-w*.6+i*w*.24,y-6+8*(i%2),9,5),fill(c,'6A4026')) for i in range(6)]
    if hole: ell(c,x,y-2,w*.42*hole,17*hole); fill(c,'3A2216'); [(ell(c,x+q*w*.62,y-20*hole,44*hole,28*hole),out(c,'A06A42',6)) for q in(-1,1)]
def dirt(c,x,y,u,dx=-160,d=.8):
    if 0<u<d:
        r=random.Random(4)
        for i in range(16): v,w,q=r.uniform(.3,1.5),r.uniform(.6,1.2),r.uniform(.5,1.2); ell(c,x+dx*v*u*2,y-(760*w*u-1300*u*u),15*q,12*q); out(c,'8A5A38',3)
def gardens(c,t,m='morning'):
    c.save(); sky(c,*GSKY[m])
    if m=='night': stars(c,t); moon(c,850,470,66)
    elif m=='rain': [cloud(c,x+(t*14)%60,y,s,'AEBAC8') for x,y,s in((150,330,1.7),(520,260,2),(900,360,1.8))]
    elif m=='dawn': sun(c,540,1180,120,t,'FFC27A')
    elif m=='gold': sun(c,210,640,96,t,'FFC04A')
    else: sun(c,860,380,84,t); cloud(c,(t*14+150)%1300-100,480,1); cloud(c,(t*9+700)%1300-100,620,.7)
    houses(c); dim={'night':('1B2A4E',.62),'rain':('5A6E80',.35),'dawn':('E89A80',.16),'gold':('F0A050',.2)}.get(m)
    land(c,'7CC25A','A9D27E','5E9A4A'); grass(c,'4E9A45',t)
    if dim: p=C.LinearGradient(0,1020,0,1300); p.add_color_stop_rgba(0,*hx(dim[0]),0); p.add_color_stop_rgba(1,*hx(dim[0]),dim[1]); c.rectangle(-900,1020,3000,2000); c.set_source(p); c.fill()
    w_='FFFDF4' if m!='night' else '8E9AC4'
    for y in(1372,1424): bar(c,-300,y,1400,y,12,w_)
    for i in range(24): x=-290+i*72; c.move_to(x-17,1462); c.line_to(x-17,1345); c.line_to(x,1318); c.line_to(x+17,1345); c.line_to(x+17,1462); c.close_path(); out(c,w_,6)
    c.move_to(505,1466); c.line_to(575,1466); c.curve_to(580,1600,640,1800,690,2100); c.line_to(390,2100); c.curve_to(440,1800,500,1600,505,1466); c.close_path(); fill(c,'E8D6AC' if m!='night' else '56649A')
    for i in range(8): z=.5+i*.17; ell(c,540+(-1)**i*16*z,1490+i*i*7+i*24,34*z,13*z); out(c,'C9BFB0' if m!='night' else '7A86B4',5)
    c.restore()
def sunflower(c,x,y,g,t,mood=1,s=1):
    """g 0..1 height; opens above .55"""
    if g<=0: return
    c.save(); c.translate(x,y); c.scale(s,s); h=620*g; w=12*math.sin(t*1.4)*g; tx=w*1.6
    c.move_to(0,0); c.curve_to(-14*g,-h*.4,14*g+w,-h*.7,tx,-h); stroke(c,INK,30*max(.5,g)+4); c.move_to(0,0); c.curve_to(-14*g,-h*.4,14*g+w,-h*.7,tx,-h); stroke(c,'5FA846',20*max(.5,g))
    for q,k in((-1,.28),(1,.45),(-1,.62)):
        z=min(1,max(0,g*1.7-k)*2.2)
        if z>0: c.save(); c.translate(tx*k*.5,-h*k); c.rotate(q*(-.35+.06*math.sin(t*2+k))); c.move_to(0,0); c.curve_to(q*40*z,-62*z,q*120*z,-50*z,q*150*z,0); c.curve_to(q*100*z,34*z,q*40*z,24*z,0,0); c.close_path(); out(c,'6DBE4F',7); c.restore()
    o=ez((g-.45)/.4); c.translate(tx,-h); r=24+76*o
    if o>0:
        for a0,col,l in((.13,'F0A02A',1.0),(0,'FFD23F',.92)):
            for i in range(16): c.save(); c.rotate(i*math.pi/8+a0*1.5+.03*math.sin(t*2)); c.move_to(-17*o,-r*.8); c.curve_to(-34*o,-r*1.3,-10*o,-r*(1+.75*l*o),0,-r*(1+.85*l*o)); c.curve_to(10*o,-r*(1+.75*l*o),34*o,-r*1.3,17*o,-r*.8); c.close_path(); out(c,col,5); c.restore()
    ell(c,0,0,r,r); out(c,'8A5230' if o>.2 else '7CC25A',8)
    if o>.6: [ell(c,q*32,-10,10,14 if mood else 3) or fill(c,INK) for q in(-1,1)]; c.move_to(-26,22); c.curve_to(-12,46,12,46,26,22); stroke(c,INK,7); [(ell(c,q*54,16,13,9),fill(c,'E8806A',.6)) for q in(-1,1)]
    c.restore()
def seed(c,x,y,s,mood='sleep',t=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.move_to(0,-62); c.curve_to(48,-20,50,44,0,58); c.curve_to(-50,44,-48,-20,0,-62); c.close_path(); out(c,'E9D3A0',7); [(c.move_to(a,-34),c.curve_to(a*1.7,0,a*1.7,20,a,44),c.set_source_rgba(.35,.2,.1,.5),c.set_line_width(5),c.stroke()) for a in(-14,14)]
    if mood=='sleep': [(c.move_to(q*16-9,2),c.curve_to(q*16-4,9,q*16+4,9,q*16+9,2),stroke(c,INK,5)) for q in(-1,1)]; c.move_to(-7,24); c.curve_to(-3,30,3,30,7,24); stroke(c,INK,4)
    elif mood=='dizzy': [(c.move_to(q*16-8,-6),c.line_to(q*16+8,8),c.move_to(q*16+8,-6),c.line_to(q*16-8,8),stroke(c,INK,5)) for q in(-1,1)]; ell(c,0,30,9,8+2*math.sin(t*12)); out(c,'8E2430',4)
    else: [(ell(c,q*16,2,6,8),fill(c,INK)) for q in(-1,1)]; c.move_to(-12,20); c.curve_to(-5,32,5,32,12,20); stroke(c,INK,5)
    c.restore()
def magnifier(c): bar(c,0,30,0,-30,12,'8A5230'); ell(c,0,-78,46,46); out(c,'D8F2FF',11)
# ---- added 1 January 2027 (The goalkeeper's glasses): school pitch, goal, football, mud, blurry eyes
P.update(toto=dict(top='F5B82E',cut='plain',hair='curly',haircol='1E1614',hat='none',shoe='E2574C',skin='A86F45',size=.9),
 rima=dict(top='8A6BD0',cut='dress',trim='FFE27A',hair='long',haircol='5A2E1E',hat='none',glasses=1,shoe='F28BB0',skin='F3CBA0',size=.86),
 jad=dict(top='D9423D',cut='plain',hair='spiky',haircol='7A3B22',hat='none',shoe='2B2F4A',skin='F3CBA0',size=.96),
 kofi=dict(top='D9423D',cut='plain',hair='short',haircol='1A1414',hat='none',shoe='2B2F4A',skin='7A4A30',size=.93),
 lin=dict(top='D9423D',cut='plain',hair='bun',haircol='1E1A24',hat='none',shoe='2B2F4A',skin='F6D8B4',size=.9),
 zed=dict(top='2F6FC0',cut='plain',hair='short',haircol='C98A3A',hat='none',shoe='1E1A1C',skin='F0C9A2',size=1.08))
P['totog']=dict(P['toto'],glasses=1); P['rimab']=dict(P['rima'],glasses=0)
def blurred(c,f,r,n=22):
    """draw f(c) out of focus: r = blur radius in px, 0 = sharp"""
    if r<1.5: f(c); return
    c.push_group(); f(c); p=c.pop_group()
    for i in range(n): a=i*2.4; q=r*math.sqrt(i/n); c.save(); c.translate(q*math.cos(a),q*math.sin(a)); c.set_source(p); c.paint_with_alpha(1/(i+1)); c.restore()
def football(c,x,y,r,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); ell(c,0,0,r,r); out(c,'FFFFFF',max(4,r*.13)); ell(c,0,0,r*.95,r*.95); c.clip()
    def pent(a,b,q,o): c.new_path(); [(c.line_to if i else c.move_to)(a+q*math.sin(o+i*2*math.pi/5),b-q*math.cos(o+i*2*math.pi/5)) for i in range(5)]; c.close_path(); fill(c,INK)
    pent(0,0,r*.36,0)
    for i in range(5): an=i*2*math.pi/5; c.move_to(r*.34*math.sin(an),-r*.34*math.cos(an)); c.line_to(r*.75*math.sin(an),-r*.75*math.cos(an)); c.set_source_rgb(*hx(INK)); c.set_line_width(r*.08); c.stroke(); pent(r*.95*math.sin(an),-r*.95*math.cos(an),r*.33,an+math.pi)
    c.restore()
def pitch(c,t,sc=(0,5),tm='89:00',m='noon',goal=1,shk=0):
    """muddy school pitch seen from the penalty spot; the goal is 130..950, y 980..1530"""
    c.save(); sky(c,'62B8E8','EAF4DE'); sun(c,250,330,80,t); cloud(c,(t*18+300)%1500-200,470,1.15); cloud(c,(t*12+900)%1500-200,640,.8)
    c.rectangle(-200,900,1500,500); out(c,'E8B98A',8); c.rectangle(-220,870,1540,46); out(c,'B5563F',8)
    for i in range(9): c.rectangle(-150+i*160,960,92,110); out(c,'BFE3F2',7); c.move_to(-104+i*160,960); c.line_to(-104+i*160,1070); stroke(c,INK,5)
    for i in range(8): x=-160+i*190; ell(c,x,1270,120,110); out(c,('4E9A4A','5BAA52')[i%2],7)
    c.rectangle(-400,1330,1900,900); p=C.LinearGradient(0,1330,0,1920); p.add_color_stop_rgb(0,*hx('7CC25A')); p.add_color_stop_rgb(1,*hx('3E8040')); c.set_source(p); c.fill(); [(c.move_to(540+(i-4)*190,1330),c.line_to(540+(i-3)*190,1330),c.line_to(540+(i-3)*420,2300),c.line_to(540+(i-4)*420,2300),c.close_path(),fill(c,'FFFFFF',.09)) for i in range(0,9,2)]
    c.move_to(-400,1540); c.line_to(1500,1540); c.set_source_rgba(1,1,1,.85); c.set_line_width(12); c.stroke()
    for x,y,w in((540,1580,330),(230,1690,150),(860,1740,190),(430,1850,210)): ell(c,x,y,w,w*.15); fill(c,'7A5232',.9); ell(c,x-w*.15,y-3,w*.6,w*.07); fill(c,'9A6E48'); ell(c,x+w*.2,y+2,w*.3,w*.035); fill(c,'BFD8E4',.6)
    # score board
    bar(c,880,900,880,820,16,'46506A'); bar(c,1010,900,1010,820,16,'46506A'); rr(c,800,640,270,190,18); out(c,'22304A',9); text(c,'%d : %d'%sc,84,935,630,'FFD94A',1,900,ltr=True); text(c,tm,40,935,750,'FFFFFF',1,800,ltr=True)
    if goal:
        c.set_line_width(4); z=14*math.sin(shk*26)*math.exp(-4*shk) if shk>0 else 0
        for i in range(17): x=150+i*49; c.move_to(x,1000); c.curve_to(x+z,1200,x+(540-x)*.08+z,1350,x+(540-x)*.1,1500); c.set_source_rgba(1,1,1,.62); c.stroke()
        for i in range(11): y=1010+i*48; c.move_to(145,y); c.curve_to(400,y+z,680,y+z,935,y); c.set_source_rgba(1,1,1,.62); c.stroke()
        bar(c,130,1545,130,985,22,'FFFFFF'); bar(c,950,1545,950,985,22,'FFFFFF'); bar(c,130,985,950,985,22,'FFFFFF')
    c.restore()
def mudspots(c,x,y,s,seed=1,n=9): 
    r=random.Random(seed); [(ell(c,x+r.uniform(-60,60)*s,y+r.uniform(-330,-20)*s,r.uniform(7,19)*s,r.uniform(6,15)*s),fill(c,'6A4428',.95)) for _ in range(n)]
def mop_(c,x,y,s=1): c.save(); c.translate(x,y); c.scale(s,s); bar(c,0,0,30,-400,12,'C98A4E'); [(c.move_to(26,-396),c.curve_to(q*30,-450,q*60,-380,q*62,-300),stroke(c,INK,24),c.move_to(26,-396),c.curve_to(q*30,-450,q*60,-380,q*62,-300),stroke(c,'F0E6D0',14)) for q in(-1.1,-.6,0,.6,1.1)]; c.move_to(-70,-70); c.line_to(70,-70); c.line_to(54,40); c.line_to(-54,40); c.close_path(); out(c,'4C9ED0',8); c.restore()
def specs(c,s=1): c.save(); c.scale(s,s); [(ell(c,q*30,0,23,23),c.set_source_rgba(.85,.95,1,.35),c.fill_preserve(),stroke(c,INK,6)) for q in(-1,1)]; c.move_to(-7,0); c.line_to(7,0); stroke(c,INK,6); c.restore()
# ---- added 1 January 2027 (The empty chair): garden wedding at sunset, string lights, chairs, wedding cake, shy neighbour's house
def _flowerc(c,k,t): [(ell(c,-66+26*i,-70-26*math.sin(i*math.pi/5),17,16),out(c,('F7A8C0','FFFFFF','F28B70')[i%3],5)) for i in range(6)]
def _bow(c,k,t): [(c.move_to(20,-104),c.line_to(20+q*44,-128),c.line_to(20+q*44,-82),c.close_path(),out(c,k.get('hatcol','E2574C'),6)) for q in(-1,1)]; ell(c,20,-104,11,11); out(c,k.get('hatcol','E2574C'),5)
HAT.update(flowers=_flowerc,bow=_bow)
P.update(noor=dict(top='FFFFFF',cut='dress',trim='F7C8D8',hair='long',haircol='3A1E1A',hat='flowers',shoe='FFFFFF',skin='DDA27C'),
 elias=dict(top='3B4F8A',cut='suit',trim='F28B70',hair='curly',haircol='2B1A14',hat='none',shoe='2B1A14',skin='B57F56',size=1.05),
 hugo=dict(top='7FA08A',cut='plain',hair='short',haircol='A9A9B4',hat='none',glasses=1,beard='A9A9B4',shoe='6B4A33',skin='F3CBA0',size=1.02),
 hugos=dict(top='8A5A44',cut='suit',trim='F5C83A',hair='short',haircol='A9A9B4',hat='none',glasses=1,beard='A9A9B4',shoe='3A2620',skin='F3CBA0',size=1.02),
 pia=dict(top='F5B0C8',cut='dress',trim='FFFFFF',hair='curly',haircol='C9682E',hat='bow',hatcol='FFFFFF',shoe='FFFFFF',skin='F9DEC0',size=.66),
 tante=dict(top='3FA0A8',cut='dress',trim='F5C83A',hair='bun',haircol='6B4A3A',hat='none',shoe='F5C83A',skin='E9BD8E',size=.97),
 uncle=dict(top='C98A3A',cut='suit',trim='3F6FA8',hair='short',haircol='1E1614',beard='1E1614',hat='none',shoe='3A2620',skin='8A5A3A',size=1.04))
def lightstring(c,x0,y0,x1,y1,t,sag=90,n=9,on=1,k=0):
    c.move_to(x0,y0); c.curve_to(L(x0,x1,.33),y0+sag*1.3,L(x0,x1,.66),y1+sag*1.3,x1,y1); stroke(c,'3A2A3A',5)
    for i in range(1,n): q=i/n; x=L(x0,x1,q); y=L(y0,y1,q)+sag*1.3*3*q*(1-q)*1.0; on and glow(c,x,y+16,74,'FFD98A',.55*on*(.8+.2*math.sin(t*3+i*2+k))); ell(c,x,y+15,11,15); out(c,'FFE9A8' if on else 'C9C2B4',4)
def wedding(c,t,k=0,house=1,on=1):
    """garden at sunset; k 0 sunset .. 1 dusk with stars; the shy neighbour's house is on the right behind the hedge"""
    c.save(); sky(c,mix('F0785A','2E2A66',k),mix('FFE0A0','E58A8A',k)); k>.4 and stars(c,t,int(60*k)); k<.7 and sun(c,300,L(1010,1230,k),110,t,'FFB84A'); cloud(c,(t*10+620)%1500-200,430,1,mix('FFD0B8','8A6AA0',k)); cloud(c,(t*7+120)%1500-200,600,.7,mix('FFD0B8','8A6AA0',k))
    c.move_to(-400,1500); [c.line_to(x,1250-60*math.sin(x*.005+1)) for x in range(-400,1500,30)]; c.line_to(1500,1500); c.close_path(); fill(c,mix('C9805E','5A4676',k))
    if house:
        c.rectangle(800,1010,300,420); out(c,mix('EAD2B0','A58AA0',k),8); c.move_to(760,1020); c.line_to(950,850); c.line_to(1140,1020); c.close_path(); out(c,mix('A8563F','6E3E58',k),8); rr(c,850,1110,120,130,10); out(c,'FFE39A',8); c.move_to(910,1110); c.line_to(910,1240); stroke(c,INK,5)
    for i in range(13): x=-280+i*140; ell(c,x,1400,96,84+8*(i%3)); out(c,mix(('5E9A4A','6BAA54')[i%2],'2F4A5A',k*.75),7); [(ell(c,x-40+34*j,1370+22*(j%2),9,9),fill(c,('F7A8C0','FFFFFF','F28B70')[(i+j)%3])) for j in range(3)]
    p=C.LinearGradient(0,1430,0,1920); p.add_color_stop_rgb(0,*hx(mix('9CC860','4E6A6E',k))); p.add_color_stop_rgb(1,*hx(mix('5A9048','26384E',k))); c.rectangle(-400,1430,1900,1100); c.set_source(p); c.fill(); q=random.Random(7)
    for i in range(60): x,y=q.randint(-200,1300),q.randint(1450,1900); c.move_to(x,y); c.line_to(x+4*math.sin(t*2+i),y-22); c.set_source_rgba(*hx(mix('4E8A3E','2A4450',k)),.8); c.set_line_width(6); c.set_line_cap(1); c.stroke()
    [bar(c,x,1450,x,760,16,'8A5A3A') for x in(20,1060)]; lightstring(c,20,770,1060,770,t,130,12,on); lightstring(c,-300,700,20,770,t,60,5,on,2); lightstring(c,1060,770,1380,700,t,60,5,on,4); c.restore()
def chair(c,x,y,s=1,ribbon='F7A8C0',f=1):
    c.save(); c.translate(x,y); c.scale(s*f,s); bar(c,-52,0,-46,-130,12,'FFFFFF'); bar(c,52,0,46,-130,12,'FFFFFF'); bar(c,-46,-130,-58,-330,12,'FFFFFF'); [bar(c,-51-i*2.5,-180-i*46,46-i*2,-180-i*46,9,'FFFFFF') for i in range(0)]; rr(c,-66,-146,130,26,10); out(c,'FFFFFF',7); rr(c,-74,-344,30,190,12); out(c,'FFFFFF',7)
    ribbon and (c.move_to(-60,-250),c.curve_to(-110,-280,-120,-220,-62,-240),c.curve_to(-110,-200,-96,-170,-58,-232),c.close_path(),out(c,ribbon,5)); c.restore()
def ltable(c,x,y,w=620,cloth='FFFFFF'):
    c.move_to(x-w/2,y-190); c.line_to(x+w/2,y-190); c.line_to(x+w/2+14,y-10); n=int(w/70)
    for i in range(n): X=x+w/2+14-(w+28)*(i+.5)/n; c.curve_to(X+24,y+16,X-24,y+16,x+w/2+14-(w+28)*(i+1)/n,y-10)
    c.close_path(); out(c,cloth,8); rr(c,x-w/2-10,y-206,w+20,28,10); out(c,cloth,7); [(c.move_to(x-w/2+w*(i+.5)/6,y-170),c.line_to(x-w/2+w*(i+.5)/6+4,y-20),c.set_source_rgba(.5,.3,.4,.18),c.set_line_width(8),c.stroke()) for i in range(6)]
def wcake(c,x=0,y=0,s=1,col='FFF4E6',top=1,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,4,140,20); out(c,'D8C0A0',7)
    for w,h,b,cc in((112,84,0,col),(80,76,-84,'F9D2DC'),(50,66,-160,col)): rr(c,-w,b-h,2*w,h,14); out(c,cc,7); [(ell(c,-w+16+i*(2*w-32)/6,b-h+8,13,12),fill(c,'FFFFFF')) for i in range(7)]; [(ell(c,-w+26+i*(2*w-52)/4,b-h*.38,9,9),out(c,('E2574C','F28B70')[i%2],4)) for i in range(5)]
    if top: heart(c,0,-252,1.1)
    c.restore()
def splat(c,x,y,u):
    """a cake that has just hit the grass"""
    k=min(1,back(u,.35)); ell(c,x,y,190*k,34*k); out(c,'FFF4E6',7); [(ell(c,x+a*k,y-14-b*k,r,r*.8),out(c,cc,6)) for a,b,r,cc in((-90,10,44,'F9D2DC'),(10,30,56,'FFF4E6'),(96,8,38,'F9D2DC'),(-30,58,30,'FFF4E6'))]; [(ell(c,x-130+44*i,y-6-18*(i%3),9,9),out(c,'E2574C',4)) for i in range(7)]
    if u<.8:
        r=random.Random(5)
        for i in range(20): vx,vy=r.uniform(-420,420),r.uniform(300,900); ell(c,x+vx*u,y-20-vy*u+1400*u*u,13*(1-u),13*(1-u)); fill(c,('FFF4E6','F9D2DC')[i%2])
def hugohome(c,t,mood='laugh'):
    """the neighbour's kitchen in the evening, window to the party"""
    c.save(); sky(c,'C9A07E','DDB890'); [(c.rectangle(x,-300,46,1760),fill(c,'FFFFFF',.10)) for x in range(-400,1500,120)]; c.rectangle(-400,1440,1900,1000); fill(c,'8A5A44'); [(c.rectangle(-400,1440+i*84,1900,5),fill(c,'000000',.14)) for i in range(7)]; c.rectangle(-400,1412,1900,30); out(c,'FFF6E4',6)
    rr(c,560,600,440,430,14); out(c,'8A5230',20); c.save(); c.rectangle(574,614,412,402); c.clip(); sky(c,'F0785A','FFE0A0'); c.translate(560,470); c.scale(.42,.42); wedding(c,t,0,0); [fig(c,w,x,1560,.9,1,lh=(-90,-60),rh=(90,-70+20*math.sin(t*6+i)),mood=mood,t=t+i) for i,(w,x) in enumerate((('tante',250),('uncle',500),('pia',720)))]; c.restore(); c.move_to(780,610); c.line_to(780,1020); c.move_to(570,815); c.line_to(990,815); stroke(c,INK,10); c.rectangle(530,1024,500,28); out(c,'8A5230',8); c.restore()
# ---- added 1 January 2027 (The night shift): security room with a wall of screens, street at midnight
P.update(ben=dict(top='2F4A7A',cut='suit',trim='1E2A44',hair='short',haircol='2B1B1A',beard='2B1B1A',hat='guard',shoe='1E1A1C',skin='C98F62',size=1.04),
 lou=dict(top='F5C83A',cut='hoodie',trim='E2574C',hair='pigtails',haircol='2B1B1A',hat='none',shoe='8A5BB5',skin='D9A273',size=.72),
 wife=dict(top='B5485E',cut='dress',trim='F5C83A',hair='long',haircol='3A201A',hat='none',shoe='5A2A3A',skin='E0AE84',size=.97),
 omi=dict(top='7A9AB5',cut='dress',trim='FFFFFF',hair='bun',haircol='E9E4DC',hat='none',glasses=1,shoe='4A4A5A',skin='C98F62',size=.9))
def _guard(c,k,t): c.move_to(-86,-44); c.curve_to(-96,-112,-60,-128,0,-128); c.curve_to(60,-128,96,-112,90,-44); c.close_path(); out(c,'24365C',8); rr(c,-90,-62,184,26,10); out(c,'1A2440',7); c.move_to(20,-44); c.curve_to(80,-46,120,-30,124,-16); c.curve_to(90,-28,50,-30,16,-32); c.close_path(); out(c,'1A2440',7); ell(c,10,-92,15,17); out(c,'F5C83A',5)
HAT['guard']=_guard
def screen(c,x,y,w,h,f,lab='',on=1):
    rr(c,x-12,y-12,w+24,h+24,16); out(c,'20263A',9); c.save(); rr(c,x,y,w,h,8); c.clip(); c.translate(x,y); f(c); [(c.rectangle(0,i*9,w,3),fill(c,'000000',.07)) for i in range(int(h//9)+1)]; c.restore(); lab and text(c,lab,30,x+w/2,y+h-52,'FFFFFF',.9,800,ltr=True)
def cupcake(c,x=0,y=0,s=1,t=0,lit=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-36,-44); c.line_to(36,-44); c.line_to(26,0); c.line_to(-26,0); c.close_path(); out(c,'E2574C',6); [(ell(c,a,b,r,r*.8),out(c,'FFF0DC',6)) for a,b,r in((-20,-52,24),(20,-52,24),(0,-72,25))]; bar(c,0,-92,0,-130,7,'8FC4FF')
    if lit: glow(c,0,-146,110,'FFD27A',.6); w=3*math.sin(t*11); c.move_to(-8,-134); c.curve_to(-11,-150,w,-158,w,-170); c.curve_to(6,-156,12,-148,8,-134); c.close_path(); fill(c,'FFB03A')
    c.restore()
