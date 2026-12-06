# Copia plana de la luna (cuadro de Sebastian). Uso: python3 cuadro-luna-a-copia.py luna-recto.jpg salida.jpg
import cv2,numpy as np,sys,os,tempfile
SRC,DST=sys.argv[1],sys.argv[2]
S=tempfile.mkdtemp()+'/'
im=cv2.imread(SRC)
o=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.0),cv2.COLOR_BGR2HSV).astype(int)
g=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.0),cv2.COLOR_BGR2GRAY).astype(np.float32)
loc=cv2.medianBlur(g.astype(np.uint8),41).astype(np.float32)
blk=((o[...,2]<55))|((loc-g>40)&(o[...,2]<90))
b=cv2.morphologyEx(blk.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
n,cc,st,_=cv2.connectedComponentsWithStats(b,8)
b=np.isin(cc,np.where(st[:,4]>=80)[0][1:]).astype(np.uint8)
np.save(S+'b.npy',b)
top=np.zeros_like(b);top[:800]=b[:800]
wall=cv2.dilate(b,np.ones((15,15),np.uint8))|cv2.dilate(top,np.ones((61,61),np.uint8))
n,cc=cv2.connectedComponents((1-wall).astype(np.uint8),4)
np.save(S+'sky61.npy',cc==cc[700,800])
im=cv2.imread(SRC);h,w=im.shape[:2]
b=np.load(S+'b.npy'); sky=np.load(S+'sky61.npy').astype(np.uint8)
free=(1-cv2.dilate(b,np.ones((3,3),np.uint8)))
for _ in range(32): sky=cv2.dilate(sky,np.ones((3,3),np.uint8))&free
sky=sky.astype(bool)
wall=cv2.dilate(b,np.ones((7,7),np.uint8))
n_,cc_=cv2.connectedComponents((1-wall).astype(np.uint8),4)
moonreg=(cc_==cc_[1400,1200]).astype(np.uint8)
print('moon frac',moonreg.mean())
for _ in range(6): moonreg=cv2.dilate(moonreg,np.ones((3,3),np.uint8))&free
moonreg=moonreg.astype(bool)
sky=sky&~moonreg
objz=sky|moonreg
o=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),0.8),cv2.COLOR_BGR2HSV).astype(int)
# líneas dentro de la luna: más finas
mz=cv2.erode(moonreg.astype(np.uint8),np.ones((15,15),np.uint8)).astype(bool)
b=b.copy(); b[mz]=0
bin_=((o[...,2]<95)&mz).astype(np.uint8)
n_,cc2,st2,_=cv2.connectedComponentsWithStats(bin_,8)
b[np.isin(cc2,np.where(st2[:,4]>=12)[0][1:])]=1
sm=cv2.bilateralFilter(cv2.pyrMeanShiftFiltering(im,10,24),9,40,9)
H,Sa,V=[c.astype(int) for c in cv2.split(cv2.cvtColor(sm,cv2.COLOR_BGR2HSV))]
names=['azul','marino','nube','blanco','amarillo','cafe','grisluna','negro']
PAL={'azul':(30,74,182),'marino':(26,42,96),'nube':(96,120,162),'blanco':(238,240,234),'amarillo':(226,214,74),'cafe':(128,96,58),'grisluna':(196,204,206),'negro':(18,20,30)}
K=7
L=np.full((h,w),-1)
# objetos (dentro del cielo): luna, estrellas, ojos
white=((Sa<80)&(V>150))|((o[...,1]<125)&(o[...,2]>165)); yel=(H>=18)&(H<=45)&(Sa>70)&(V>110); caf=((H<=24)&(Sa>45)&(V<190)&(V>40))|((o[...,0]<=26)&(o[...,1]>35)&(o[...,2]<205))
# fondo
bg=np.zeros((h,w),int)
bg[V<120]=1; bg[(Sa<150)&(V>=100)]=2
votes=np.zeros((K,h,w),np.float32)
out=~objz
for k in range(3):
    m=(bg==k)
    votes[k]=cv2.GaussianBlur((m&out&(b==0)).astype(np.float32),(0,0),14)*out
votes[0]+=sky*0.6
votes[3]+=moonreg*0.5  # cielo azul
for k,m in ((3,white),(4,yel),(5,caf)):
    votes[k]=cv2.GaussianBlur((m&(b==0)).astype(np.float32),(0,0),1.6)*1.9*objz
Lc=votes.argmax(0)
# luna: componente grande blanca -> rellenar huecos (cráteres) en blanco
moon=(Lc==3).astype(np.uint8)
n,cc,st,_=cv2.connectedComponentsWithStats(moon,8)
big=np.argmax(st[1:,4])+1
mm=(cc==big).astype(np.uint8)
mm=cv2.morphologyEx(mm|cv2.dilate(b,np.ones((3,3),np.uint8))*0,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
hull=np.zeros_like(mm); cs,_=cv2.findContours(mm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
cv2.drawContours(hull,cs,-1,1,-1)
inside=hull.astype(bool)
Lc[inside&(Lc==0)]=3
# cráteres grises suaves
gs=(Sa<60)&(V>100)&(V<185)&inside
gv=cv2.GaussianBlur(gs.astype(np.float32),(0,0),5)>0.55
Lc[gv&(Lc==3)]=6
np.save(S+'Lc.npy',Lc)
# retoque local de boca y ojo: directo del original, sin suavizado grueso
ob=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),1.2),cv2.COLOR_BGR2HSV).astype(int)
for (x0,x1,y0,y1) in ((915,1030,1455,1560),(1040,1230,1390,1490)):
    hh,ss,vv=ob[y0:y1,x0:x1,0],ob[y0:y1,x0:x1,1],ob[y0:y1,x0:x1,2]
    isblue=(hh>=95)&(hh<=135)&(ss>110)
    lc=Lc[y0:y1,x0:x1]; bb=b[y0:y1,x0:x1]
    keep=isblue
    lc[~keep]=3
    br=(hh<=28)&(ss>40)&(vv<200)&~keep
    br=cv2.GaussianBlur(br.astype(np.float32),(0,0),1.5)>0.4
    lc[br]=5
    dk=((vv<88)&~(isblue&(vv>60))).astype(np.uint8)
    edge=bb.copy(); edge[2:-2,2:-2]=0
    bb[:]=np.maximum(dk,edge*bb)
    Lc[y0:y1,x0:x1]=lc
cb=np.array([PAL[n][::-1] for n in names],np.float32)
base=cb[Lc]
bg2=cv2.resize(base,(w*2,h*2),interpolation=cv2.INTER_NEAREST);bg2=cv2.GaussianBlur(bg2,(0,0),1.5);base=cv2.resize(bg2,(w,h),interpolation=cv2.INTER_AREA)
bm=cv2.GaussianBlur(b.astype(np.float32),(0,0),1.1);bm=np.clip((bm-0.35)/0.3,0,1)
# quitar sombra negra del borde inferior izq (no es línea)
bm[int(h*0.88):,:int(w*0.45)]*=0
outi=base*(1-bm[...,None])+cb[7]*bm[...,None]
cv2.imwrite(DST,outi.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
