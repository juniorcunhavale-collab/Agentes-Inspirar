#!/usr/bin/env python3
"""Gera as artes das campanhas (Black Week e Cyber Week), story 1080x1920 e feed 1080x1350.
Uso: python3 gerar.py && node shot.js     (saída em ./saida/)
Edite CURSOS (preços, textos) e FAIXA (texto da faixa preta; '' = sem faixa)."""
import pathlib
NOTA="Valor final considerando o desconto da campanha promocional + 10% de desconto por pontualidade (pagando em dia). Condição válida enquanto a campanha estiver no ar."
CURSOS=[
 dict(id='black-pedagogia',tema='black',titulo='Pedagogia',sub='Semipresencial, com encontros no polo',de='R$ 546,99',por='196,92',foto='foto-ped-mulher.jpg',palavra='PROFESSOR',faixa='PRORROGADA',faixa2='BOLSA PARA O CURSO TODO',selo='BLACK WEEK UNICESUMAR'),
 dict(id='black-administracao',tema='black',titulo='Administração',sub='',de='R$ 530,99',por='191,16',foto='foto-adm.jpg',palavra='GESTÃO',faixa='PRORROGADA',selo='BLACK WEEK UNICESUMAR'),
 dict(id='cyber-ads',tema='cyber',titulo='Análise e Desenvolvimento de Sistemas',sub='Graduação · aprenda a programar',de='R$ 530,99',por='238,95',icone='&lt;/&gt;',palavra='TECNOLOGIA',faixa='',selo='CYBER WEEK UNICESUMAR'),
 dict(id='cyber-ia',tema='cyber',titulo='Inteligência Artificial',sub='Graduação · o curso do futuro',de='R$ 530,99',por='238,95',icone='IA',palavra='TECNOLOGIA',faixa='',selo='CYBER WEEK UNICESUMAR'),
]
T={'black':dict(bg='radial-gradient(900px 700px at 100% 0%,#fff 0%,transparent 60%),linear-gradient(180deg,#e3f2f9,#e9f2f7)',txt='#1c2452',rib='#ffc43d',ribt='#1c2452',ribs='#d9a21c',card='#fff',cardb='none',de='#4a5280',cta='#ff7a45',ctat='#fff',ctab='#ffc43d',pill='#0d153d',marca='#ffc43d',nota='#2f3868',val='#1c2452'),
   'cyber':dict(bg='radial-gradient(800px 600px at 85% 8%,#3a1d8f66,transparent 60%),radial-gradient(700px 600px at 0% 100%,#00c8ff33,transparent 60%),linear-gradient(180deg,#060a22,#0b1038)',txt='#fff',rib='#19e3ff',ribt='#04112b',ribs='#0a8aa6',card='#0c1340',cardb='3px solid #19e3ff',de='#a9b6ff',cta='linear-gradient(90deg,#7a4dff,#19b6ff)',ctat='#fff',ctab='#7dffea',pill='#19e3ff',marca='#7a4dff',nota='#b9c4ff',val='#fff')}
F={'story':dict(W=1080,H=1920,rib=(40,292,650,100),logo=(730,252,290),faixa=452,tit=566,sub=718,vis=(415,748,250),card=(90,1000,900,270),cta=(90,1285,900,95),pill=(90,1392,900,116),end=1528,nota=1592),
   'feed':dict(W=1080,H=1350,rib=(40,40,620,90),logo=(740,10,280),faixa=184,tit=286,sub=416,vis=(415,456,250),card=(60,722,960,215),cta=(60,950,960,88),pill=(60,1050,960,104),end=1172,nota=1245)}
def html(c,f):
    t=T[c['tema']];g=F[f];W,H=g['W'],g['H']
    vx,vy,vd=g['vis']
    if c['tema']=='cyber':
        vis=f'<div class="abs vis" style="left:{vx}px;top:{vy}px;width:{vd}px;height:{vd}px">{c["icone"]}</div>'
    else:
        vis=f'<img class="abs foto" src="{c["foto"]}" style="left:{vx}px;top:{vy}px;width:{vd}px;height:{vd}px">'
    faixa=f'<div class="faixa">★ {c["faixa"]} ★</div>' if c['faixa'] else ''
    if c.get('faixa2'): faixa+=f'<div class="faixa2" style="top:{g["card"][1]-62}px">{c["faixa2"]}</div>'
    cx,cy,cw,ch=g['card'];rx,ry,rw,rh=g['rib'];lx,ly,lw=g['logo'];px,py,pw,ph=g['pill'];kx,ky,kw,kh=g['cta']
    grade='<div class="grade"></div>' if c['tema']=='cyber' else ''
    pillcor='#04112b' if c['tema']=='cyber' else '#fff'
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;font-family:"Inter",Arial,sans-serif;color:{t['txt']};background:{t['bg']}}}
.abs{{position:absolute}}.grade{{position:absolute;inset:0;background-image:linear-gradient(#19e3ff14 1px,transparent 1px),linear-gradient(90deg,#19e3ff14 1px,transparent 1px);background-size:60px 60px}}
.ribbon{{left:{rx}px;top:{ry}px;width:{rw}px;height:{rh}px;background:{t['rib']};color:{t['ribt']};font-weight:900;font-size:{int(rh*.37)}px;display:flex;align-items:center;justify-content:center;clip-path:polygon(0 0,100% 0,96% 50%,100% 100%,0 100%,4% 50%);box-shadow:0 8px 0 {t['ribs']}}}
.logo{{left:{lx}px;top:{ly}px;width:{lw}px;{'background:#fff;border-radius:22px;padding:10px 14px' if c['tema']=='cyber' else ''}}}
.titulo{{left:0;width:{W}px;top:{g['tit']}px;text-align:center;font-weight:900;white-space:nowrap}}
.marca{{position:absolute;background:{t['marca']};border-radius:14px;transform:rotate(-1.6deg);z-index:-1;clip-path:polygon(0 18%,3% 0,30% 8%,60% 0,100% 10%,98% 55%,100% 100%,70% 92%,35% 100%,4% 90%)}}
.sub{{left:0;width:{W}px;top:{g['sub']}px;text-align:center;font-weight:600;font-size:32px}}
.foto{{border-radius:50%;border:12px solid #fff;object-fit:cover;box-shadow:0 14px 34px #1c245240}}
.vis{{border-radius:50%;border:6px solid #19e3ff;background:radial-gradient(circle,#2b1a7a,#0b1038);display:flex;align-items:center;justify-content:center;font-weight:900;font-size:{int(vd*.34)}px;color:#7dffea;box-shadow:0 0 60px #19e3ffaa,inset 0 0 40px #7a4dff88}}
.card{{left:{cx}px;top:{cy}px;width:{cw}px;height:{ch}px;background:{t['card']};border:{t['cardb']};border-radius:44px;box-shadow:0 14px 34px #0004;text-align:center;padding-top:{int(ch*.1)}px}}
.de{{font-size:36px;font-weight:600;color:{t['de']}}}.de s{{color:#ff5a5a;text-decoration-thickness:4px}}
.preco{{display:flex;justify-content:center;align-items:baseline;gap:10px}}.rs{{font-size:56px;font-weight:800}}.valor{{font-size:{int(ch*.5)}px;font-weight:900;letter-spacing:-3px;line-height:1.05;color:{t['val']}}}.mes{{font-size:44px;font-weight:700}}
.cta{{left:{kx}px;top:{ky}px;width:{kw}px;height:{kh}px;background:{t['cta']};border-radius:60px;color:{t['ctat']};font-weight:800;font-size:{int(kh*.43)}px;display:flex;align-items:center;justify-content:center}}.cta b{{color:{t['ctab']};margin:0 12px}}
.pill{{left:{px}px;top:{py}px;width:{pw}px;height:{ph}px;background:{t['pill']};border-radius:70px;color:{pillcor};text-align:center;padding-top:{int(ph*.08)}px}}.pill .a{{font-size:28px;font-weight:600}}.pill .b{{font-size:{int(ph*.5)}px;font-weight:900;line-height:1.1}}
.rod{{left:60px;width:960px;text-align:center;color:{t['nota']}}}.end{{top:{g['end']}px;font-size:26px;line-height:1.25;font-weight:700}}.nota{{top:{g['nota']}px;font-size:21px;line-height:1.3;font-weight:500}}
.faixa2{{position:absolute;left:150px;width:780px;height:70px;background:#0a0a0f;transform:rotate(1.6deg);display:flex;align-items:center;justify-content:center;color:#fff;font-weight:900;font-size:40px;letter-spacing:2px;border:5px solid #ffc43d;border-radius:12px;box-shadow:0 8px 20px #0a0a0f66;z-index:6}}
.faixa{{position:absolute;left:-60px;top:{g['faixa']}px;width:1200px;height:86px;background:#0a0a0f;transform:rotate(-2.2deg);display:flex;align-items:center;justify-content:center;color:#ffc43d;font-weight:900;font-size:52px;letter-spacing:4px;border-top:7px solid #ff7a45;border-bottom:7px solid #ff7a45;box-shadow:0 10px 24px #0a0a0f55;z-index:5}}
</style></head><body>{grade}
<div class="abs ribbon">{c['selo']}</div><img class="abs logo" src="logo.png">
<div class="abs titulo" id="t"><span id="tt" style="position:relative;display:inline-block;z-index:1">{c['titulo']}<span class="marca" id="m"></span></span></div>
<div class="abs sub">{c['sub']}</div>{vis}
<div class="abs card"><div class="de">de <s>{c['de']}</s> por</div><div class="preco"><span class="rs">R$</span><span class="valor">{c['por']}</span><span class="mes">/mês</span></div></div>
<div class="abs cta">Mande<b>{c['palavra']}</b>no WhatsApp</div>
<div class="abs pill"><div class="a">WhatsApp</div><div class="b">(42) 99988-6565</div></div>
<div class="abs rod end">Polo UniCesumar Pinhão<br><span style="font-weight:500">Rua XV de Novembro, nº 54, Sala 2, Centro, Pinhão, Paraná</span></div>
<div class="abs rod nota">{NOTA}</div>{faixa}
<script>const t=document.getElementById('t'),tt=document.getElementById('tt'),m=document.getElementById('m');let s=130;t.style.fontSize=s+'px';while(tt.offsetWidth>940&&s>50){{s-=4;t.style.fontSize=s+'px'}}
m.style.left='-26px';m.style.right='-26px';m.style.bottom='4px';m.style.height=(s*0.52)+'px';</script></body></html>'''
pathlib.Path('saida').mkdir(exist_ok=True)
for c in CURSOS:
    for f in F: pathlib.Path(f"saida/{c['id']}-{f}.html").write_text(html(c,f))
import shutil,glob
for f in ['logo.png']+glob.glob('foto-*.jpg'): shutil.copy(f,'saida/'+f)
print(len(CURSOS)*2,'artes')
