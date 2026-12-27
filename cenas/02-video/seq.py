import cv2,numpy as np,glob,json,random
F=sorted(glob.glob('fr/*.jpg'));N=len(F);A,B=34,236
V=[]
for f in F[:B+12]:
    im=cv2.cvtColor(cv2.resize(cv2.imread(f),(640,360),interpolation=3),6).astype(np.float32)
    h=cv2.GaussianBlur(im,(0,0),1)-cv2.GaussianBlur(im,(0,0),9)          # so o desenho das arvores, sem a nevoa
    r=h[60:285,0:640].copy();r[165:,300:]=0;r[60:,515:560]*=.3
    V.append(np.concatenate([r.ravel()*2.2,(cv2.GaussianBlur(im,(0,0),12)[::8,::8]).ravel()*2.0]))
V=np.array(V);n2=(V**2).sum(1);D=np.sqrt(np.maximum(n2[:,None]+n2[None]-2*V@V.T,0))/np.sqrt(V.shape[1])
K=6;W=np.full_like(D,9e9);M=len(V)
for i in range(K,M-K):
    for j in range(K,M-K):W[i,j]=np.mean([D[i+k,j+k] for k in range(-K,K+1,2)])
viz=np.mean([D[i,i+1] for i in range(A,B)]);print('vizinho',viz.round(2))
c=[(W[i,j],i,j) for i in range(A,B) for j in range(A,B) if abs(i-j)>20];c.sort()
esc=[]
for w,i,j in c:
    if all(abs(i-a)+abs(j-b)>10 for _,a,b in esc):esc.append((float(w),i,j))
    if len(esc)>=60:break
for e in esc[:40]:print(round(e[0],2),e[1],'->',e[2],'volta' if e[2]<e[1] else 'avanca')
json.dump(esc,open('saltos.json','w'))
# caminho fechado de 60 s (1440 quadros), so com saltos bons
T=1440;X=16  # X = quadros da costura
bons={}
usados=[]
for w,i,j in c:
    if w<8.2 and all(abs(i-a)+abs(j-b)>5 for a,b in usados):usados.append((i,j));bons.setdefault(i,[]).append((w,j))
print('saltos',len(usados))
rnd=random.Random(4);best=None
import time
t0=time.time()
while time.time()-t0<95:
    s=rnd.randrange(50,150);p=s;seg=[];tot=0;cost=0;rec={}
    while tot<1500 and len(seg)<40:
        ops=[(i,j,w) for i in range(p+44,min(B,p+190)) for w,j in bons.get(i,[])]
        if not ops:break
        i,j,w=min(rnd.sample(ops,min(7,len(ops))),key=lambda o:.8*o[2]+14*rec.get((o[0]//6,o[1]//6),0)+(5.5 if p<166<o[0] else 0)+(2.5 if o[1]>150 else 0)+.045*max(0,o[0]-196))
        rec[(i//6,j//6)]=rec.get((i//6,j//6),0)+1
        seg.append((p,i,w));tot+=i-p;cost+=w;p=j
        if tot>1150:
            ks=[k for k in range(max(K,p+44),min(B,p+190)) if 1380<=tot+k-p<=1500 and W[k,s]<8.4]
            if ks:
                k=min(ks,key=lambda k:W[k,s]);S=seg+[(p,k,float(W[k,s]))];TT=tot+k-p;ws=[x[2] for x in S]
                cal=sum(max(0,b-max(a,196)) for a,b,_ in S)/TT;fog=sum(a<166<b for a,b,_ in S)
                vento=sum(max(0,min(b,165)-max(a,60)) for a,b,_ in S)/TT
                sc=np.mean(ws)+.25*max(ws)+12*max(0,cal-.15)+1.3*max(0,fog-4)-7*vento+1.2*max(rec.values())
                if best is None or sc<best[0]:best=(sc,S,cal,fog,vento,TT)
                break
print(best[0],'calmo',round(best[2],2),'rajadas de nevoa',best[3],'vento',round(best[4],2))
for a,b,w in best[1]:print(a,b,b-a,round(float(w),1))
json.dump([(a,b) for a,b,_ in best[1]],open('caminho.json','w'))

print('total',best[5])
