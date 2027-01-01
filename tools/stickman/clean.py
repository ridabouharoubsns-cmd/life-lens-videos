"""Clean stereo sound with real recorded instruments (FluidSynth + the free FluidR3 sound font). Import after stick.py / tube.py.
Needs once per machine:  apt-get install -y fluidsynth fluid-soundfont-gm
RULE (the user, 31 December 2026): sound must be clean and mean something. No synthetic voices, humming, laughs, crowd noise or hiss.
  S=Song(T); pi=S.inst(0,vol=95,pan=60); pi.n(1.5,'C4 E4 G4',2,80); S.thump(t); S.wind(t0,t1); return S.out()
Useful programs: 0 piano, 8 celesta, 9 glockenspiel, 10 music box, 11 vibraphone, 12 marimba, 14 tubular bell, 24 guitar, 32 bass, 40 violin, 42 cello,
45 pizzicato, 46 harp, 47 timpani, 48 strings, 49 slow strings, 52 choir, 56 trumpet, 60 horn, 68 oboe, 71 clarinet, 73 flute, 116 taiko, 119 reverse cymbal, 122 sea, 123 birds, 126 applause; drums: S.drum"""
import numpy as np, subprocess, struct, os, re, tempfile
SR=44100; SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
_N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def num(s): return s if isinstance(s,(int,np.integer)) else _N[s[0]]+s.count('#')-s[1:].count('b')+12*(int(s[-1])+1)
class Inst:
    def __init__(s,song,ch): s.song,s.ch=song,ch
    def n(s,t,notes,d=1,vel=80):
        for x in (notes.split() if isinstance(notes,str) else notes if isinstance(notes,(list,tuple)) else [notes]):
            if t<s.song.T-.05: s.song.ev.append((t,1,s.ch,num(x),int(max(1,min(127,vel))))); s.song.ev.append((min(t+d,s.song.T-.02),0,s.ch,num(x),0))
    def seq(s,t,text,beat,vel=80,leg=1.0):
        """'E5:2 G5 -:1 A5+C6:3' : note[:beats], - is a rest, + a chord; returns the end time"""
        for w in text.split():
            a,l=(w.split(':')+['1'])[:2]; l=float(l)
            if a!='-': s.n(t,a.replace('+',' '),l*beat*leg,vel)
            t+=l*beat
        return t
    def arp(s,t0,t1,chords,step,pat=(0,1,2,1),per=8,vel=62,d=None,grow=0):
        i=0; t=t0
        while t<t1-.05: c=chords[(i//per)%len(chords)].split(); p=pat[i%len(pat)]; p is not None and s.n(t,c[p%len(c)],d or step*2.2,(vel+(10 if i%per==0 else 0))*(1+grow*(t-t0)/(t1-t0))); t+=step; i+=1
    def pad(s,t0,t1,chords,each,vel=55):
        i=0; t=t0
        while t<t1-.1: s.n(t,chords[i%len(chords)],min(each,t1-t)+.12,vel); t+=each; i+=1
class Song:
    def __init__(s,T): s.T=T; s.ev=[]; s.pr=[]; s.sfx=np.zeros((int(T*SR)+SR,2)); s.drum=Inst(s,9); s.c=0; s.rng=np.random.default_rng(3)
    def inst(s,prog,bank=0,vol=95,pan=64,rev=55):
        ch=s.c; s.c+=1; 
        if s.c==9: s.c=10
        assert ch<16,'too many instruments'; s.pr.append((ch,prog,bank,vol,pan,rev)); return Inst(s,ch)
    def add(s,t,y,v=1,pan=0):
        i=int(max(0,t)*SR); y=y[:max(0,len(s.sfx)-i)]; a=(pan+1)*np.pi/4; s.sfx[i:i+len(y),0]+=v*np.cos(a)*1.3*y; s.sfx[i:i+len(y),1]+=v*np.sin(a)*1.3*y
    # soft, short effects that only mark what is seen
    def thump(s,t,v=.35,f=70,pan=0): x=np.arange(int(.5*SR))/SR; s.add(t,np.sin(2*np.pi*(f*x-f*.55*x*x))*np.exp(-9*x)*np.minimum(1,x/.004),v,pan)
    def step(s,t,v=.10,pan=0): x=np.arange(int(.12*SR))/SR; y=np.sin(2*np.pi*(140*x-330*x*x))*np.exp(-38*x)*np.minimum(1,x/.003); s.add(t,y,v*(1+.25*s.rng.uniform(-1,1)),pan)
    def steps(s,t0,t1,gap,v=.10): [s.step(t,v,.25*(-1)**i) for i,t in enumerate(np.arange(t0,t1,gap))]
    def _low(s,d,fc,seed=1):
        n=int(d*SR); z=np.fft.rfft(np.random.default_rng(seed).normal(size=n)); f=np.fft.rfftfreq(n,1/SR); z/=1+(f/fc)**3; z[f<40]=0; y=np.fft.irfft(z,n); return y/np.abs(y).max()
    def wind(s,t0,t1,v=.05,fc=260):
        d=t1-t0; x=np.arange(int(d*SR))/SR; e=np.minimum(1,x/1.2)*np.minimum(1,(d-x)/1.2)*(.65+.35*np.sin(2*np.pi*.21*x)); [s.add(t0,s._low(d,fc,3+q)[:len(x)]*e,v,q*.8) for q in(-1,1)]
    def rumble(s,t0,d,v=.3): x=np.arange(int(d*SR))/SR; s.add(t0,s._low(d,75,9)[:len(x)]*np.minimum(1,x/.12)*np.minimum(1,(d-x)/(d*.6)),v)
    def boom(s,t,v=.6): s.rumble(t,2.6,v*.8); s.thump(t,v,58)
    def whoosh(s,t,d=.5,v=.06): x=np.arange(int(d*SR))/SR; s.add(t,s._low(d,900,5)[:len(x)]*np.sin(np.pi*x/d)**2,v)
    def birds(s,t,v=62): s.b=getattr(s,'b',None) or s.inst(123,vol=62,rev=70); s.b.n(t,72,1.1,v)
    def bell(s,t,note='C4',vel=95): s.tb=getattr(s,'tb',None) or s.inst(14,vol=105,rev=80); s.tb.n(t,note,3.2,vel)
    def out(s,lufs=-15.5):
        d=tempfile.mkdtemp(); K=960; tr=[]
        for ch,p,b,v,pan,rev in s.pr: tr+=[(0,bytes([0xB0|ch,0,b])),(0,bytes([0xC0|ch,p])),(0,bytes([0xB0|ch,7,v])),(0,bytes([0xB0|ch,10,pan])),(0,bytes([0xB0|ch,91,rev]))]
        tr+=[(0,bytes([0xB9,7,88])),(0,bytes([0xB9,91,45]))]+[(int(t*K)+1,bytes([(0x90 if on else 0x80)|ch,k,v])) for t,on,ch,k,v in sorted(s.ev,key=lambda e:(e[0],e[1]))]
        def var(n):
            o=bytes([n&127]); n>>=7
            while n: o=bytes([(n&127)|128])+o; n>>=7
            return o
        body=b'\x00\xff\x51\x03\x07\xa1\x20'; last=0
        for t,m in tr: body+=var(t-last)+m; last=t
        body+=var(K)+b'\xff\x2f\x00'; open(d+'/a.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,480)+b'MTrk'+struct.pack('>I',len(body))+body)
        subprocess.run(['fluidsynth','-ni','-q','-g','.55','-r',str(SR),'-o','synth.reverb.room-size=.55','-o','synth.reverb.level=.5','-o','synth.chorus.active=0','-T','wav','-O','float','-F',d+'/m.wav',SF,d+'/a.mid'],check=True)
        raw=subprocess.run(['ffmpeg','-v','error','-i',d+'/m.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],check=True,capture_output=True).stdout; y=np.frombuffer(raw,'<f4').reshape(-1,2); n=int(s.T*SR); a=np.zeros((n,2)); k=min(n,len(y)); a[:k]=y[:k]; a+=s.sfx[:n]
        e=np.minimum(1,(np.arange(n)[::-1]/SR)/1.0)[:,None]; a*=e; a.astype('<f4').tofile(d+'/x.raw'); src=['-f','f32le','-ar',str(SR),'-ac','2','-i',d+'/x.raw']; CP='highpass=f=32,acompressor=threshold=-26dB:ratio=2.4:attack=25:release=320:knee=6'  # evens out quiet and loud scenes for phones
        L_=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-nostats',*src,'-af',CP+',ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
        raw=subprocess.run(['ffmpeg','-v','error',*src,'-af',CP+f',volume={lufs-L_}dB,alimiter=limit=0.84:attack=4:release=90:level=0','-f','f32le','-ar',str(SR),'-'],check=True,capture_output=True).stdout
        subprocess.run(['rm','-rf',d]); z=np.frombuffer(raw,'<f4').reshape(-1,2)[:n]; return np.clip(z,-1,1)
