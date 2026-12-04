import json,os
IL='/tmp/claude-0/-home-user-vault/54a293e7-f021-5ec7-8a9f-573e5fe03baf/scratchpad/a5/ilustraciones/'
def svg(n,col,sw=1.6): return open(IL+n+'.svg').read().replace('#1a1a1a',col).replace('stroke-width="1.2"',f'stroke-width="{sw}"')
# medidas (mm) — media carta, tapa dura; provisionales hasta plantilla de la imprenta
TW,TH=139.7,215.9; BW,BH=TW+3,TH+6; J=8; S=13; WR=17
W=WR*2+BW*2+J*2+S; H=WR*2+BH
xs=dict(back=WR, spine=WR+BW+J, front=WR+BW+J+S+J)
NOCHE='#1E2742'; CREMA='#F3ECDD'; SOL='#E2A431'
def page(guias):
    g=''
    if guias:
        L=lambda x,c='#ff3b6b':f'<div style="position:absolute;left:{x}mm;top:0;bottom:0;border-left:.3mm dashed {c}"></div>'
        T=lambda y,c='#ff3b6b':f'<div style="position:absolute;top:{y}mm;left:0;right:0;border-top:.3mm dashed {c}"></div>'
        for x in [WR,WR+BW,xs['spine'],xs['spine']+S,xs['front'],xs['front']+BW]: g+=L(x)
        for y in [WR,WR+BH]: g+=T(y)
        lab=lambda x,y,t:f'<div style="position:absolute;left:{x}mm;top:{y}mm;font:7pt system-ui;color:#ff8fa8">{t}</div>'
        g+=lab(2,2,'vuelta 17 mm')+lab(WR+3,WR+2,'CONTRAPORTADA')+lab(xs['front']+3,WR+2,'PORTADA')+lab(xs['spine']-7,WR+BH+3,f'bisagra {J} · lomo {S} · bisagra {J} mm')
    return f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,300..600&family=Literata:ital,opsz,wght@0,7..72,300..500;1,7..72,400&display=block">
<style>@page{{size:{W}mm {H}mm;margin:0}}html,body{{margin:0}}body{{width:{W}mm;height:{H}mm;background:{NOCHE};position:relative;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.f{{position:absolute;left:{xs['front']}mm;top:{WR}mm;width:{BW}mm;height:{BH}mm;display:flex;flex-direction:column;align-items:center;text-align:center}}
.f .ico{{margin-top:52mm;display:flex;gap:5mm;align-items:center}}.f .ico svg{{width:20mm;height:20mm}}
.f h1{{font:500 30pt/1.05 "Bricolage Grotesque";color:{CREMA};margin:13mm 14mm 0;letter-spacing:-.01em}}
.f p{{font:italic 11pt Literata;color:{SOL};margin:7mm 0 0}}
.s{{position:absolute;left:{xs['spine']}mm;top:{WR}mm;width:{S}mm;height:{BH}mm;display:flex;align-items:center;justify-content:center}}
.s span{{writing-mode:vertical-rl;font:500 11pt "Bricolage Grotesque";color:{CREMA};letter-spacing:.02em}}
.s .mini{{position:absolute;bottom:12mm;left:50%;transform:translateX(-50%);width:7mm}}.s .mini svg{{width:7mm;height:7mm;display:block}}
.b{{position:absolute;left:{xs['back']}mm;top:{WR}mm;width:{BW}mm;height:{BH}mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.b .msg{{font:italic 11.5pt/1.6 Literata;color:{CREMA};opacity:.9;margin:0 26mm;padding:0}}

.b .fel{{display:block;margin-top:9mm;font:500 10pt 'Bricolage Grotesque';font-style:normal;color:{SOL};letter-spacing:.01em}}
.b .ico svg{{width:9mm;height:9mm;margin-top:14mm}}
</style></head><body>
<div class="b"><div class="msg">Nunca había escrito nada.<br>Me faltaba una razón,<br>y la razón eras tú.<span class="fel">Feliz primer aniversario, mi amor.</span></div><div class="ico">{svg('luna',CREMA,2)}</div></div>
<div class="s"><span>Las cosas pasan por algo</span><div class="mini">{svg('sol',SOL,3)}</div></div>
<div class="f"><div class="ico">{svg('sol',SOL)}{svg('luna',CREMA)}</div><h1>Las cosas<br>pasan por algo</h1><p>Nuestra historia, Evasof</p></div>
{g}</body></html>'''
open('forro.html','w').write(page(False)); open('forro_guias.html','w').write(page(True))
json.dump(dict(W=W,H=H),open('dims.json','w')); print(round(W,1),round(H,1))
