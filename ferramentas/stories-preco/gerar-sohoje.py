import json, sys, pathlib
cursos=[
 dict(id='administracao',titulo='Administração',sub='',de='R$ 530,99',por='191,16',foto='foto-adm.jpg',palavra='GESTÃO'),
 dict(id='ciencias-contabeis',titulo='Ciências Contábeis',sub='',de='R$ 556,99',por='200,52',foto='foto-cont.jpg',palavra='GESTÃO'),
 dict(id='pedagogia',titulo='Pedagogia',sub='Semipresencial, com encontros no polo',de='R$ 546,99',por='196,92',foto='foto-ped.jpg',palavra='PROFESSOR'),
]
tpl=open('modelo-sohoje.html').read()
for c in cursos:
    h=tpl
    for k,v in c.items(): h=h.replace('{{'+k+'}}',v)
    pathlib.Path(f"{c['id']}-sohoje.html").write_text(h)
print([c['id'] for c in cursos])
