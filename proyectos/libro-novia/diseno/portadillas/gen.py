# Genera las 3 variantes de la portadilla doble "Primera parte". No toca build.py ni estilo.css.
import math, os
D=os.path.dirname(os.path.abspath(__file__)); MC=os.path.dirname(D)
CSS=open(MC+'/estilo.css').read()
PW,PH=145.7,221.9
# mismas posiciones que las estrellas de la luna (EST, viewBox 100x140, slice -> escala por ancho/alto)
EP=[(12,14,.5),(30,30,.35),(48,10,.45),(70,22,.35),(88,12,.5),(80,40,.3),(20,58,.3),(60,70,.35),(92,90,.4),(10,100,.35),(40,120,.4),(75,128,.3),(55,45,.25),(30,88,.25)]
LIBRE=[(20,35,126,160),(30,155,116,186)]
def libre(x,y,lado): return lado=='L' or not any(a<=x<=c and b<=y<=d for a,b,c,d in LIBRE)
def pos(x,y):  # EST usa slice: escala = max(PW/100, PH/140)
    s=max(PW/100,PH/140); ox=(PW-100*s)/2; oy=(PH-140*s)/2; return ox+x*s, oy+y*s
def svg(inner): return f'<svg class="dec" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

# ---------- A: rayos finos desde el lomo ----------
def rayos(lado, col, cy=97.0, n=44):
    out=[]
    for i in range(n):
        a=math.pi*2*i/n + math.pi/n
        dx,dy=math.cos(a),math.sin(a)
        if (lado=='L' and dx>-0.02) or (lado=='R' and dx<0.02): continue
        r0=26 if i%2 else 36; r1=74 if i%2 else 88
        # coordenadas en el pliego: lomo en x=PW
        x0,y0=PW+dx*r0,cy+dy*r0; x1,y1=PW+dx*r1,cy+dy*r1
        off=0 if lado=='L' else PW
        if lado=='R':  # recorta al tramo visible junto al lomo (x<21) y descarta migajas
            xa,xb=x0-PW,min(x1-PW,21)
            if xb-xa<6: continue
            t=(xb-xa)/(x1-x0); x1,y1=PW+xb,y0+(y1-y0)*t
        out.append(f'<line x1="{x0-off:.2f}" y1="{y0:.2f}" x2="{x1-off:.2f}" y2="{y1:.2f}"/>')
    m='' if lado=='L' else ' mask="url(#mt)"'
    mk='' if lado=='L' else '<defs><mask id="mt"><rect width="200" height="300" fill="#fff"/><rect x="21" y="0" width="200" height="300" fill="#000"/></mask></defs>'
    return mk+f'<g stroke="{col}" stroke-width="0.3" stroke-linecap="round"{m}>'+''.join(out)+'</g>'

# ---------- B: soles de línea en las posiciones de las estrellas ----------
def solecito(x,y,k,col):
    r=k*3.2; g=[f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/>']
    for j in range(8):
        a=math.pi*j/4; g.append(f'<line x1="{x+math.cos(a)*r*1.6:.2f}" y1="{y+math.sin(a)*r*1.6:.2f}" x2="{x+math.cos(a)*r*2.5:.2f}" y2="{y+math.sin(a)*r*2.5:.2f}"/>')
    return ''.join(g)
def soles(col,lado='L'): return f'<g fill="none" stroke="{col}" stroke-width="0.32" stroke-linecap="round">'+''.join(solecito(*pos(x,y),r,col) for x,y,r in EP if libre(*pos(x,y),lado))+'</g>'

# ---------- C: destellos de 4 puntas + nubecitas de línea ----------
def destello(x,y,k):
    a=k*7; b=a*0.18
    return f'<path d="M{x:.2f} {y-a:.2f}Q{x+b:.2f} {y-b:.2f} {x+a:.2f} {y:.2f}Q{x+b:.2f} {y+b:.2f} {x:.2f} {y+a:.2f}Q{x-b:.2f} {y+b:.2f} {x-a:.2f} {y:.2f}Q{x-b:.2f} {y-b:.2f} {x:.2f} {y-a:.2f}Z"/>'
def destellos(col,lado='L'): return f'<g fill="{col}">'+''.join(destello(*pos(x,y),r) for x,y,r in EP if libre(*pos(x,y),lado))+'</g>'
def nube(x,y,s,col):
    # nubecita de línea: tres lóbulos sobre una base
    p=f'M{x:.2f} {y:.2f}h{16*s:.2f}a{3.2*s:.2f} {3.2*s:.2f} 0 0 0 -2.6 -{5*s:.2f}a{4.6*s:.2f} {4.6*s:.2f} 0 0 0 -{8*s:.2f} -{1.6*s:.2f}a{3.6*s:.2f} {3.6*s:.2f} 0 0 0 -{5.4*s:.2f} {6.6*s:.2f}z'
    return f'<path d="{p}" fill="none" stroke="{col}" stroke-width="0.4" stroke-linejoin="round" stroke-linecap="round"/>'

V={
 'A':dict(nombre='Rayos del lomo', bg='#E8E476',
   L=lambda: svg(rayos('L','#FBF8E4')), R=lambda: svg(rayos('R','#FBF8E4')),
   css='.cuadro.foto img{box-shadow:none;border:.7mm solid #1C1A1C}'
       '.cuadro.foto{box-shadow:1.4mm 1.4mm 0 #D2CD5A}'
       '.sol2 .etq{color:#1E62B2}'),
 'B':dict(nombre='Crema con solecitos', bg='#F6EFCF',
   L=lambda: svg(soles('#D9A33A')), R=lambda: svg(soles('#D9A33A','R')),
   css='.cuadro.foto img{box-shadow:none;border:.9mm solid #1C1A1C}'
       '.cuadro.foto{box-shadow:1.3mm 1.3mm 0 #E7DCB0}'
       '.sol2 .etq{color:#702C26}'),
 'C':dict(nombre='Amarillo con destellos', bg='#E8E476',
   L=lambda: svg(destellos('#FBF8E4')), R=lambda: svg(destellos('#FBF8E4','R')),
   css='.cuadro.foto img{box-shadow:none;border:2.4mm solid #FBF8E4;outline:.25mm solid #1C1A1C}'
       '.cuadro.foto{box-shadow:1.4mm 1.4mm 0 #D2CD5A}'
       '.sol2 .etq{color:#1E62B2}'),
}
BASE='.sol2{background:var(--bgsol)}.sol2 .dec{position:absolute;inset:0;width:100%;height:100%}.sol2 h2{color:#1C1A1C}.sol2 .port{z-index:1}'
HEAD='<!doctype html><html lang="es"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,300..600&family=Caveat:wght@600&family=Literata:ital,opsz,wght@0,7..72,300..500;1,7..72,400&display=block">'
PORT='<div class="port"><div class="cuadro foto"><img src="../img/cuadro-sol.jpg"></div><p class="etq">Primera parte</p><h2>Nuestra historia</h2></div>'
for k,v in V.items():
    style=f':root{{--bgsol:{v["bg"]}}}'+BASE+v['css']
    body=f'<div class="pg sol2">{v["L"]()}</div><div class="pg sol2">{v["R"]()}{PORT}</div>'
    h=HEAD+f'<style>{CSS}@page{{size:145.7mm 221.9mm;margin:0}}{style}</style></head><body class="fixed">{body}</body></html>'
    open(f'{D}/variante-{k}.html','w').write(h)
    # fragmento para build.py (estilo en línea, mismas clases)
    open(f'{D}/fragmento-{k}.html','w').write(f'<style>{style}</style>'+body)
print('ok')
