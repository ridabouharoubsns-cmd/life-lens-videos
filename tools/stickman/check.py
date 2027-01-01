"""python3 check.py stNN : draw every shot at 15 fps and make the sound once, to catch errors before a render"""
import sys,importlib,math,cairocffi as C,numpy as np
m=importlib.import_module(sys.argv[1]); st=[0]
for d,f in m.SH:
    for i in range(int((d+.33)*15)+1): sf=C.ImageSurface(C.FORMAT_ARGB32,1080,1920); f(C.Context(sf),i/15,d)
    st.append(st[-1]+d)
a=m.audio(st[-1],st); a=a.mean(1) if a.ndim==2 else a; r=np.sqrt((a**2).mean()); print(sys.argv[1],'ok',round(st[-1],2),'s; mean dB',round(20*math.log10(r),1),'peak',round(float(abs(a).max()),2))
print('level per 2 s:',[round(20*math.log10(np.sqrt((a[i:i+88200]**2).mean())+1e-6)) for i in range(0,len(a),88200)])
