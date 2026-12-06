import json, io
from pypdf import PdfReader, PdfWriter, PageObject
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
ch=json.load(open('chunks.json')); Wp,Hp=145.7*mm,221.9*mm
out=PdfWriter(); folios=[]  # indices de página con folio
def n(): return len(out.pages)
def blank(): out.add_page(PageObject.create_blank_page(width=Wp,height=Hp))
mapa=[]
for name,t in ch:
    r=PdfReader(f'pdf/{name}.pdf'); pages=list(r.pages)
    if name=='05b_carta_eva': pages=pages[:1]
    if t=='flow':
        if n()%2==1: blank()          # empezar en impar (derecha)
    if t=='album':
        if n()%2==0: blank()          # la página azul a la izquierda, luna a la derecha
    start=n()+1
    for i,p in enumerate(pages):
        out.add_page(p)
        if t=='flow' and i>0: folios.append(n()-1)
    mapa.append((name,start,n()))
while n()%4: blank()
for idx in folios:
    buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=(Wp,Hp)); c.setFont('Helvetica',7.5); c.setFillColorRGB(.35,.37,.43)
    c.drawCentredString(Wp/2,13*mm,str(idx+1)); c.setFillColorRGB(.886,.643,.192)
    c.circle(Wp/2-5*mm,13*mm+1.1*mm,0.9*mm,stroke=0,fill=1); c.circle(Wp/2+5*mm,13*mm+1.1*mm,0.9*mm,stroke=0,fill=1); c.save()
    out.pages[idx].merge_page(PdfReader(buf).pages[0])
out.write('Libro_MediaCarta_v2.pdf')
for m in mapa: print(m)
print('total',n())
