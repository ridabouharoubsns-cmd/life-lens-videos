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
def fig(c,who,x,y,s=1,face=1,hip=205,lf=(-34,0),rf=(34,0),lh=(-50,120),rh=(50,120),lean=0,tilt=0,mood='smile',t=0,look=0,hold=None):
    """x,y = ground point; feet from ground point; hands from the shoulder"""
    k=P[who]; br=math.sin(t*2.6+len(who)); hip+=2.5*br; lh=(lh[0],lh[1]+3*br); rh=(rh[0],rh[1]+3*br); tilt+=.025*math.sin(t*1.7+len(who)); s*=k.get('size',1); c.save(); c.translate(x,y); c.save(); c.scale(s,s); [(ell(c,10,5,130-14*i,19-3*i),fill(c,'1A1030',.075)) for i in range(4)]; c.restore(); c.scale(s*face,s)
    hp=(0,-hip); sh=(hp[0]+165*math.sin(lean),hp[1]-165*math.cos(lean)); bd=-1
    limb(c,(hp[0]-8,hp[1]),lf,bd,20,112,k['shoe'])
    A=lambda h:(sh[0]+h[0],sh[1]+22+h[1])
    b1=limb(c,A((-6,0)),A(lh),1,18,86,None,1)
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
        im=[cv2.resize(fr(t),(432,768),interpolation=3) for t in only]; rows=[np.hstack(im[i:i+4]) for i in range(0,len(im),4)]; Image.fromarray(np.vstack(rows)).resize((1296,576*len(rows))).save(out_); return
    au=audio(T,st); w=wave.open('a.wav','wb'); w.setparams((1,2,44100,0,'NONE','')); w.writeframes((au*32767).astype('<i2').tobytes()); w.close()
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {fps} -i - -i a.wav -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE)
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
    a=ez(u/.5); rr(c,60,230,960,330,46); c.set_source_rgba(.06,.09,.12,.78*a); c.fill(); text(c,l1,80,540,265,'FFF3D6',a,900,ltr=True); text(c,l2,80,540,385,'FFD24A',ez((u-.7)/.5),900,ltr=True); text(c,'Life Lens',56,540,590,'FFFFFF',ez((u-1.3)/.5),800,ltr=True)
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
def dog(c,x,y,s=1,face=1,pose='stand',pose2=None,k=0,t=0,mood='happy',wag=1,run=0,ear=0,mouth=0,hold=None):
    """x,y ground point. Pose blends to pose2 by k. mood happy|sad|alert|sleep; run = gait phase; ear 0 hangs, 1 up; mouth 0..1"""
    A,B=DOG[pose],DOG[pose2 or pose]; R,S,Hd,f1,f2,b1,b2=[(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k) for a,b in zip(A,B)]
    if run:
        g=lambda p,o:(p[0]+42*math.sin(run+o),p[1]-max(0,30*math.cos(run+o))); f1,f2,b1,b2=g(f1,0),g(f2,.7),g(b1,3.1),g(b2,3.8); z=9*math.sin(run*2); R=(R[0],R[1]+z); S=(S[0],S[1]-z); Hd=(Hd[0],Hd[1]-z*.6)
    b=2.5*math.sin(t*3); S=(S[0],S[1]+b*.5); Hd=(Hd[0],Hd[1]+b)
    c.save(); c.translate(x,y); c.scale(s*face,s); [(ell(c,5,4,135-14*i,16-3*i),fill(c,'1A1030',.075)) for i in range(4)]
    c.set_line_cap(1); c.set_line_join(1); F_,D='D39A5B','B97C42'
    def line(pts,w,col): c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.set_source_rgb(*hx(col)); c.set_line_width(w); c.stroke()
    def leg(a,p,bd,col): e,p=ik(a,p,64,64,bd); line((a,e,p),35,INK); line((a,e,p),21,col); ell(c,p[0]+7,p[1]-7,20,12); out(c,'FFF0D6',6)
    lg=lambda i:((S[0]-4,S[1]+18),(f1,f2)[i],1) if i<2 else ((R[0],R[1]+12),(b1,b2)[i-2],-1)
    w=.5*math.sin(t*16)*wag; ta=(-2.2 if mood!='sad' else 2.6)+w; tp=(R[0]-28+70*math.cos(ta)*(1 if mood!='sad' else .7),R[1]-14+76*math.sin(ta)); q0=(R[0]-26,R[1]-10)
    for wd,col in((32,INK),(19,D)): c.move_to(*q0); c.curve_to(q0[0]-34,q0[1]-6,tp[0]-12,tp[1]+20,*tp); c.set_source_rgb(*hx(col)); c.set_line_width(wd); c.stroke()
    leg(*lg(0),D); leg(*lg(2),D)
    N=(Hd[0]-14,Hd[1]+16); line((R,S),104,INK); line((S,N),74,INK); line((R,S),88,F_); line((S,N),58,F_); line(((R[0]+6,R[1]+27),(S[0]-6,S[1]+27)),24,'F0CE9A'); line(((R[0]-6,R[1]-26),(S[0]-20,S[1]-26)),9,'E9BC84')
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
    c.translate(-22,-26); c.rotate(.25-2.35*ear+.05*math.sin(t*2.5)); c.move_to(-16,-8); c.curve_to(-44,28,-30,74,-6,72); c.curve_to(18,66,20,20,16,-8); c.close_path(); out(c,'8F5A2E',7); c.restore()
    line(((S[0]+4,S[1]-30),(S[0]+30,S[1]+4)),0.1,D); c.restore()

# ---- more places (each fills the frame; people stand near GY)
def city(c,t,night=0):
    sky(c,*(('141A3C','3E4E86') if night else ('7EC4EA','F6E7CF'))); (moon(c,840,300,70),stars(c,t)) if night else sun(c,860,300,74,t)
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
