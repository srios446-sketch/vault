# --- Portadilla Primera parte: doble página (variante B, crema + solecitos) ---
# Sustituye la línea chunks.append(("01_sol", ...)) de build.py. Requiere `import math`.
import math
SOLP=[(12,14,.5),(30,30,.35),(48,10,.45),(70,22,.35),(88,12,.5),(80,40,.3),(20,58,.3),(60,70,.35),(92,90,.4),(10,100,.35),(40,120,.4),(75,128,.3),(55,45,.25),(30,88,.25)]  # = posiciones de EST
def SOLES(der=False):
    s=max(145.7/100,221.9/140); ox=(145.7-100*s)/2; oy=(221.9-140*s)/2; g=''
    for x,y,k in SOLP:
        x,y,r=ox+x*s,oy+y*s,k*3.2
        if der and (20<=x<=126 and 35<=y<=160 or 30<=x<=116 and 155<=y<=186): continue  # libre alrededor del cuadro y el título
        g+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/>'+''.join(f'<line x1="{x+math.cos(a)*r*1.6:.2f}" y1="{y+math.sin(a)*r*1.6:.2f}" x2="{x+math.cos(a)*r*2.5:.2f}" y2="{y+math.sin(a)*r*2.5:.2f}"/>' for a in [j*math.pi/4 for j in range(8)])
    return f'<svg class="dec" viewBox="0 0 145.7 221.9"><g fill="none" stroke="#D9A33A" stroke-width=".32" stroke-linecap="round">{g}</g></svg>'
CSSOL=('<style>.sol2{background:#F6EFCF}.sol2 .dec{position:absolute;inset:0;width:100%;height:100%}'
       '.sol2 .port{z-index:1}.sol2 h2{color:#1C1A1C}.sol2 .etq{color:#702C26}'
       '.sol2 .cuadro.foto{box-shadow:1.3mm 1.3mm 0 #E7DCB0}.sol2 .cuadro.foto img{box-shadow:none;border:.9mm solid #1C1A1C}</style>')
chunks.append(("01_sol",doc(CSSOL+pg(SOLES(),'sol2')+pg(SOLES(True)+'<div class="port"><div class="cuadro foto"><img src="../img/cuadro-sol.jpg"></div><p class="etq">Primera parte</p><h2>Nuestra historia</h2></div>','sol2'),"fixed"),"album"))
# tipo "album" => merge.py la arranca en página PAR (izquierda), igual que la luna.
