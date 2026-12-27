"""Faz radio.ogg: radio distante, sintetizado aqui (sem Suno, sem gravacao de terceiros). 7 min, comeca e termina em silencio para repetir sem emenda."""
import numpy as np, subprocess
from scipy.signal import butter, sosfilt, fftconvolve
S=24000; T=420; N=S*T; r=np.random.default_rng(3); o=np.zeros(N)
def bp(x,a,b): return sosfilt(butter(3,[a,b],"band",fs=S,output="sos"),x)
def env(n,a,b): t=np.arange(n)/S; return np.clip(t/a,0,1)*np.clip((n/S-t)/b,0,1)
def poe(x,t): i=int(t*S); o[i:i+len(x)]+=x
def estatica(d):
    n=int(d*S); f=.45+.55*np.interp(np.arange(n),np.linspace(0,n,int(d*1.3)+2),r.random(int(d*1.3)+2)); e=r.standard_normal(n)
    e+=(r.random(n)<4e-4)*r.standard_normal(n)*18   # estalos
    return bp(e,450,2600)*f*env(n,2.5,3.5)*.32
def sintonia(d,a,b):
    n=int(d*S); t=np.linspace(0,1,n); f=a+(b-a)*t**1.6+18*np.sin(t*40); return np.sin(2*np.pi*np.cumsum(f)/S)*env(n,1.2,1.5)*.05
M=dict(A=".-",L=".-..",O="---",N="-.",E=".")
def morse(p,u=.13,h=610):
    s=[]
    for c in p:
        for k in M[c]:
            n=int(u*S*(3 if k=="-" else 1)); s+=[np.sin(2*np.pi*h*np.arange(n)/S)*env(n,.008,.008),np.zeros(int(u*S))]
        s.append(np.zeros(int(2*u*S)))
    return np.concatenate(s)*.13
for t,d in ((14,17),(66,13),(121,22),(190,14),(243,19),(305,15),(362,21)): poe(estatica(d),t)
for t,d,a,b in ((20,5,1500,700),(129,7,600,1250),(249,6,1700,900),(370,6,800,1400)): poe(sintonia(d,a,b),t)
for t in (72,134,310): poe(morse("ALONE"),t)      # o nome do canal em codigo Morse
n=int(3.5*S); k=np.arange(n)/S; w=np.zeros((2,N))
for c in (0,1):
    ir=r.standard_normal(n)*np.exp(-k*1.7); ir/=np.sqrt((ir**2).sum()); w[c]=.55*o+.6*fftconvolve(o,ir)[:N]
w*=.5/np.abs(w).max(); w[:,-S*3:]*=np.linspace(1,0,S*3)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","f32le","-ar",str(S),"-ac","2","-i","-","-ar","48000","-c:a","libvorbis","-q:a","4","radio.ogg"],input=w.T.astype("f4").tobytes(),check=True)
