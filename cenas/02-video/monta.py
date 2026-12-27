import cv2,numpy as np,json,os,sys
S=json.load(open('caminho.json'));X=16;Z=42;os.makedirs('base',exist_ok=True)
R=lambda k:cv2.imread(f'fr/{k+1:04d}.jpg')
Y,Xg=np.mgrid[0:1080,0:1920].astype(np.float32)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def fl(a,b):
    p=[cv2.GaussianBlur(cv2.cvtColor(cv2.resize(x,(960,540),interpolation=3),6),(0,0),1.2) for x in(a,b)]
    f=dis.calc(p[0],p[1],None);f=cv2.GaussianBlur(f,(0,0),5);return cv2.resize(f,(1920,1080))*2
def W(im,f,s):return cv2.remap(im,Xg-f[...,0]*s,Y-f[...,1]*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def baixa(im):
    p=cv2.resize(im,(240,135),interpolation=cv2.INTER_AREA).astype(np.float32);return cv2.resize(cv2.GaussianBlur(p,(0,0),6),(1920,1080),interpolation=cv2.INTER_CUBIC)
n=0
for q,(a,b) in enumerate(S):
    pi=S[q-1][1]                       # quadro em que o trecho anterior terminou
    for k in range(a,b):
        t=k-a
        if t<X:
            A=R(pi+t);B=R(k);s=(t+1)/(X+1);s=s*s*(3-2*s);f=fl(A,B);g=fl(B,A)
            im=cv2.addWeighted(W(A,f,s),1-s,W(B,g,1-s),s,0)
        else:im=R(k)
        if t<Z:                        # a nevoa muda devagar; as arvores, no tempo delas
            z=(t+1)/(Z+1);z=z*z*(3-2*z);alvo=baixa(R(pi-1))*(1-z)+baixa(R(k))*z;im=np.clip(im.astype(np.float32)+(alvo-baixa(im)),0,255).astype(np.uint8)
        cv2.imwrite(f'base/{n:04d}.jpg',im,[1,95]);n+=1
print('quadros',n)
