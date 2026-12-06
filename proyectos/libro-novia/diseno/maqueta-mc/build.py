import re, html, json, os, glob
from PIL import Image, ImageOps
B=os.path.dirname(os.path.abspath(__file__)); V="/home/user/vault/proyectos/libro-novia"
SP=os.path.dirname(B); T=V+"/textos/"
W,H=1721,2621  # 145.7x221.9mm @300ppp (media carta + 3mm rebase)
def crop(src,dst,pos="50% 50%"):
    im=ImageOps.exif_transpose(Image.open(src)).convert("RGB"); w,h=im.size; r=W/H
    px,py=[float(v.strip('%'))/100 for v in pos.split()]
    if w/h>r: cw=round(h*r); x=round((w-cw)*px); im=im.crop((x,0,x+cw,h))
    else: ch=round(w/r); y=round((h-ch)*py); im=im.crop((0,y,w,y+ch))
    im.resize((W,H),Image.LANCZOS).save(dst,quality=92,dpi=(300,300))
ALB=json.load(open(SP+"/lector/album.json"))
for a in ALB:
    d=f"{B}/img/{a['f']}"
    if not os.path.exists(d): crop(f"{SP}/fotos/mejoradas/{a['f']}",d,a["pos"])
# facsimil de la carta (solo local)
sc=Image.open(V+"/fotos/carta-14-feb-escaneo.jpg").convert("RGB").crop((940,10,1980,1530)); sc.save(B+"/img/carta.jpg",quality=92)

CSS=open(B+"/estilo.css").read()
PAGE={'fixed':'@page{size:145.7mm 221.9mm;margin:0}','flow':'@page{size:145.7mm 221.9mm;margin:23mm 18mm 27mm 24mm}@page:left{margin:23mm 24mm 27mm 18mm}'}
def doc(body,cls=""): return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,300..600&family=Caveat:wght@600&family=Literata:ital,opsz,wght@0,7..72,300..500;1,7..72,400&display=block"><style>{CSS}{PAGE[cls]}</style></head><body class="{cls}">{body}</body></html>'
def inline(t):
    t=html.escape(t,quote=False); t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t); return re.sub(r'\*(.+?)\*',r'<em>\1</em>',t)
def para(b,carta):
    b=b.strip()
    if b.startswith('>'): return '<blockquote>'+'<br>'.join(inline(l.lstrip('> ')) for l in b.split('\n'))+'</blockquote>'
    if re.fullmatch(r'\*[^*]+\*',b): return f'<p class="dest">{inline(b)[4:-5]}</p>'
    if carta and b=='Sebash': return '<p class="firma">Sebash</p>'
    if carta and b.endswith(':') and len(b)<30: return f'<p class="saludo">{inline(b)}</p>'
    return '<p>'+'<br>'.join(inline(l) for l in b.split('\n'))+'</p>'
SOL='<svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="46" fill="#E2A431"/><g stroke="#E2A431" stroke-width="5" stroke-linecap="round">'+''.join(f'<line x1="100" y1="30" x2="100" y2="12" transform="rotate({a} 100 100)"/>' for a in range(0,360,30))+'</g></svg>'
LUNA='<svg viewBox="0 0 200 200"><defs><mask id="mk"><rect width="200" height="200" fill="#fff"/><circle cx="122" cy="84" r="50" fill="#000"/></mask></defs><circle cx="100" cy="100" r="58" fill="#F1F0EC" mask="url(#mk)"/></svg>'
EST='<svg class="est" viewBox="0 0 100 140" preserveAspectRatio="xMidYMid slice"><g fill="#F1F0EC">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" opacity=".7"/>' for x,y,r in [(12,14,.5),(30,30,.35),(48,10,.45),(70,22,.35),(88,12,.5),(80,40,.3),(20,58,.3),(60,70,.35),(92,90,.4),(10,100,.35),(40,120,.4),(75,128,.3),(55,45,.25),(30,88,.25)])+'</g></svg>'
chunks=[]  # (nombre, html, tipo) tipo: flow|fixed
def pg(inner,cls=""): return f'<div class="pg {cls}">{inner}</div>'
blank=pg("")
front=pg('<div class="tit"><div class="sol-m">'+SOL+'</div><h1>Las cosas pasan por algo</h1><p>Nuestra historia, Evasof</p></div>')+blank
ded=[l for l in open(T+"00-dedicatoria.md").read().strip().split('\n\n')]
SOLL=open(B+'/ilustraciones/sol.svg').read()
front+=pg('<div class="ded-mano"><div class="ded-ico">'+SOLL+'</div>'+'<div class="renglon"></div>'*10+'</div>')+blank
front+=pg('<div class="epi"><p>Let me be the one who shines with you</p><span>Oasis, «Slide Away»</span></div>')+blank
chunks.append(("00_inicio",doc(front,"fixed"),"fixed"))
RAYL='<svg class="dec" viewBox="0 0 145.7 221.9" xmlns="http://www.w3.org/2000/svg"><g stroke="#D9A33A" stroke-width="0.4" stroke-linecap="round"><line x1="143.85" y1="122.93" x2="140.42" y2="170.81"/><line x1="138.05" y1="132.18" x2="126.99" y2="182.99"/><line x1="136.61" y1="121.36" x2="119.84" y2="166.33"/><line x1="128.45" y1="128.60" x2="103.53" y2="174.24"/><line x1="130.12" y1="117.81" x2="101.35" y2="156.24"/><line x1="120.24" y1="122.46" x2="83.47" y2="159.23"/><line x1="124.89" y1="112.58" x2="86.46" y2="141.35"/><line x1="114.10" y1="114.25" x2="68.46" y2="139.17"/><line x1="121.34" y1="106.09" x2="76.37" y2="122.86"/><line x1="110.52" y1="104.65" x2="59.71" y2="115.71"/><line x1="119.77" y1="98.85" x2="71.89" y2="102.28"/><line x1="109.79" y1="94.43" x2="57.92" y2="90.72"/><line x1="120.29" y1="91.47" x2="73.39" y2="81.27"/><line x1="111.97" y1="84.42" x2="63.25" y2="66.25"/><line x1="122.88" y1="84.54" x2="80.75" y2="61.54"/><line x1="116.88" y1="75.43" x2="75.25" y2="44.26"/><line x1="127.32" y1="78.62" x2="93.37" y2="44.67"/><line x1="124.13" y1="68.18" x2="92.96" y2="26.55"/><line x1="133.24" y1="74.18" x2="110.24" y2="32.05"/><line x1="133.12" y1="63.27" x2="114.95" y2="14.55"/><line x1="140.17" y1="71.59" x2="129.97" y2="24.69"/><line x1="143.13" y1="61.09" x2="139.42" y2="9.22"/></g></svg>'
RAYR='<svg class="dec" viewBox="0 0 145.7 221.9" xmlns="http://www.w3.org/2000/svg"><defs><mask id="mt"><rect width="200" height="300" fill="#fff"/><rect x="21" y="0" width="200" height="300" fill="#000"/></mask></defs><g stroke="#D9A33A" stroke-width="0.4" stroke-linecap="round" mask="url(#mt)"><line x1="12.46" y1="119.82" x2="21.00" y2="135.46"/><line x1="12.58" y1="130.73" x2="21.00" y2="153.30"/><line x1="5.53" y1="122.41" x2="15.73" y2="169.31"/><line x1="7.65" y1="61.82" x2="18.71" y2="11.01"/><line x1="9.09" y1="72.64" x2="21.00" y2="40.70"/></g></svg>'
CSSOL=('<style>.sol2{background:#F6EFCF}.sol2 .dec{position:absolute;inset:0;width:100%;height:100%}'
       '.sol2 .port{z-index:1}.sol2 h2{color:#1C1A1C}.sol2 .etq{color:#702C26}'
       '.sol2 .cuadro.foto{box-shadow:1.3mm 1.3mm 0 #E7DCB0}.sol2 .cuadro.foto img{box-shadow:none;border:.9mm solid #1C1A1C}'
       '.noche .cuadro.foto{box-shadow:1.3mm 1.3mm 0 #2C3759}.noche .cuadro.foto img{box-shadow:none;border:.9mm solid #0F1424}.noche .port{z-index:1}</style>')
chunks.append(("01_sol",doc(CSSOL+pg(RAYL,'sol2')+pg(RAYR+'<div class="port"><div class="cuadro foto"><img src="../img/cuadro-sol.jpg"></div><p class="etq">Primera parte</p><h2>Nuestra historia</h2></div>','sol2'),"fixed"),"album"))
V2=T+"v2/"
ORD=[("01-los-jueves","ojos"),("02-la-nieve","cono-nieve"),("03-slide-away","audifonos-nota"),("04-bajo-las-estrellas","tienda-campana"),("05-paz","flor"),("06-un-dia-extra","contenedor-nogal"),("07-sin-pedirmelo","gato"),("n3-al-pendiente","taza-te-cobija"),("08-lo-que-nunca-te-he-dicho","corazon-linea"),("n2-maru-y-maribel","libro-abierto"),("09-carta-final","carta-sobre")]
for k,(fn,ico) in enumerate(ORD,1):
    md=open(V2+fn+".md").read().strip(); first,rest=md.split('\n',1)
    m=re.match(r'#\s*(?:(\d+)\.\s*)?(.+)',first); tit=m.group(2)
    num=str(k) if k<len(ORD) else None
    parts=re.split(r'\n---\n',rest); narr=parts[0]; carta=''
    if len(parts)>1: carta=re.sub(r'^\s*##\s*Carta\s*','',parts[1].strip())
    ILU='<div class="ilu">'+open(B+'/ilustraciones/'+ico+'.svg').read()+'</div>'
    head=ILU+f'<p class="etq">{"Capítulo" if num else "Para cerrar"}</p>'+(f'<p class="num">{num}</p>' if num else '')+f'<h2>{inline(tit)}</h2>'
    es_final=not num
    body='<section class="ap">'+head+''.join(para(b,es_final) for b in re.split(r'\n\s*\n',narr.strip()) if b.strip())+'</section>'
    if carta: body+='<section class="carta"><p class="etq">Carta</p>'+''.join(para(b,True) for b in re.split(r'\n\s*\n',carta) if b.strip())+'</section>'
    chunks.append((f"{k+1:02d}_cap{k:02d}",doc(body,"flow"),"flow"))
    if fn.startswith("04"): chunks.append(("05b_carta_eva",doc(pg('<img class="facs" src="../img/carta.jpg">','facsim')+blank,"fixed"),"fixed"))
chunks.append(("20_cafe",doc(pg('<div class="cafe"><div class="marco"></div><p>Café de gatos y tortugas, Parras.<br>Pendiente.</p></div>'),"fixed"),"fixed"))
chunks.append(("30_luna",doc(CSSOL+pg(EST,'noche')+pg(EST+'<div class="port"><div class="cuadro foto"><img src="../img/cuadro-luna.jpg"></div><p class="etq">Segunda parte</p><h2>Álbum</h2></div>','noche'),"fixed"),"album"))
chunks.append(("31_album",doc(''.join(pg(f'<img class="full" src="../img/{a["f"]}">','foto') for a in ALB),"fixed"),"fixed"))
for n,h,t in chunks: open(f"{B}/html/{n}.html","w").write(h)
json.dump([[n,t] for n,h,t in chunks],open(B+"/chunks.json","w"))
print(len(chunks),"bloques")
