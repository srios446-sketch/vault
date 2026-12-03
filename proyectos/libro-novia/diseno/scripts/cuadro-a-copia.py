import cv2,numpy as np,sys
src,dst=sys.argv[1],sys.argv[2]
im=cv2.imread(src)
sm=cv2.bilateralFilter(cv2.pyrMeanShiftFiltering(im,12,28),9,40,9)
H_,S,V=[c.astype(int) for c in cv2.split(cv2.cvtColor(sm,cv2.COLOR_BGR2HSV))]
names=['amarillo','azul','rosa','vino','rojo','negro']
PAL={'amarillo':(232,228,118),'azul':(30,98,178),'rosa':(192,74,92),'vino':(112,44,38),'rojo':(196,50,48),'negro':(28,26,28)}
L=np.zeros(H_.shape,int)  # amarillo por defecto
L[(H_>=80)&(H_<=140)&(S>70)]=1
reds=(H_<=15)|(H_>=150)
L[reds&(H_>=160)&(V>=110)]=2
L[reds&(V<128)]=3
L[(H_<=15)&(V>=128)&(S>120)]=4
o=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.2),cv2.COLOR_BGR2HSV).astype(int)
blk=(((o[...,2]<100)&(o[...,1]<150))|(o[...,2]<60))&~((o[...,0]<=15)|(o[...,0]>=160))&(o[...,1]<150) | (o[...,2]<55)
L[blk]=5
k_neg=5;K=6;h,w=L.shape
g=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.0),cv2.COLOR_BGR2GRAY).astype(np.float32)
loc=cv2.medianBlur(g.astype(np.uint8),31).astype(np.float32)
yel=(o[...,0]>=18)&(o[...,0]<=45)
blk=blk|((loc-g>55)&cv2.dilate(yel.astype(np.uint8),np.ones((15,15),np.uint8)).astype(bool)&(o[...,1]<140))
b=cv2.morphologyEx(blk.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
n,cc,st,_=cv2.connectedComponentsWithStats(b,8)
b=np.isin(cc,np.where(st[:,4]>=60)[0][1:]).astype(np.uint8)
votes=np.zeros((K,h,w),np.float32)
for k in range(5): votes[k]=cv2.GaussianBlur(((L==k)&(b==0)).astype(np.float32),(0,0),6)
Lc=votes.argmax(0)
for src_k,dst_k in ((2,4),(4,2),(4,3),(2,3)):
    n,cc,st,_=cv2.connectedComponentsWithStats((Lc==src_k).astype(np.uint8),8)
    dil=cv2.dilate((Lc==dst_k).astype(np.uint8),np.ones((7,7),np.uint8))
    for i in range(1,n):
        if st[i,4]<15000:
            m=cc==i
            if dil[m].any(): Lc[m]=dst_k
cb=np.array([PAL[n][::-1] for n in names],np.float32)
base=cb[Lc]
big=cv2.resize(base,(w*2,h*2),interpolation=cv2.INTER_NEAREST);big=cv2.GaussianBlur(big,(0,0),1.5);base=cv2.resize(big,(w,h),interpolation=cv2.INTER_AREA)
bm=cv2.GaussianBlur(b.astype(np.float32),(0,0),1.3);bm=np.clip((bm-0.35)/0.3,0,1)
nz=np.zeros_like(b)
cv2.line(nz,(590,642),(593,735),1,9,cv2.LINE_AA);cv2.line(nz,(631,642),(628,725),1,9,cv2.LINE_AA)
bm=np.maximum(bm,cv2.GaussianBlur(nz.astype(np.float32),(0,0),1.0))
out=base*(1-bm[...,None])+cb[5]*bm[...,None]
cv2.imwrite(dst,out.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
