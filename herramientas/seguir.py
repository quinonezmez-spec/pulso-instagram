"""Arma la lista semanal de comercios para seguir desde @pulso.pantallas.
Uso: python3 seguir.py plan.json salida.html
plan.json: {"semana": "8 al 14 de diciembre", "dias": [{"dia": "Martes 8", "rubro": "Gimnasios", "zona": "Quilmes",
            "busquedas": ["gimnasio quilmes"], "semillas": [["Start Fitness Quilmes", "fuente-url"], ...]}, ...]}
"""
import json, sys, html, urllib.parse

def ig(q):
    return 'https://www.instagram.com/explore/search/keyword/?q=' + urllib.parse.quote(q)

plan = json.load(open(sys.argv[1], encoding='utf-8'))
dias = []
for k, d in enumerate(plan['dias']):
    seeds = ''.join(
        f'<li><label><input type="checkbox" data-k="{k}-s{i}"> <a href="{ig(n)}" target="_blank">{html.escape(n)}</a></label>'
        f'<span class="src"> · <a href="{html.escape(src)}" target="_blank">dónde lo encontré</a></span></li>'
        for i, (n, src) in enumerate(d.get('semillas', [])))
    search = ' · '.join(f'<a href="{ig(q)}" target="_blank">{html.escape(q)}</a>' for q in d['busquedas'])
    extra = ''.join(f'<li><label><input type="checkbox" data-k="{k}-e{i}"> Comercio de la búsqueda #{i+1}</label></li>'
                    for i in range(max(0, plan.get('por_dia', 12) - len(d.get('semillas', [])))))
    dias.append(f'''<section><h2>{html.escape(d["dia"])} <span>{html.escape(d["rubro"])} · {html.escape(d["zona"])}</span></h2>
<p class="s">Buscá en Instagram: {search}</p>
{'<p class="t">Ya identificados (tocá el nombre y elegí la cuenta del local):</p><ul>' + seeds + '</ul>' if seeds else ''}
<p class="t">Completá con la búsqueda:</p><ul>{extra}</ul></section>''')

page = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Para seguir - {html.escape(plan["semana"])}</title><style>
:root{{--bg:#0D0D0F;--fg:#F4F1EC;--o:#FF5B1F;--s:#2A2826;--m:#8E8780}}
body{{background:var(--bg);color:var(--fg);font:16px/1.5 Inter,system-ui,sans-serif;max-width:760px;margin:0 auto;padding:24px 16px}}
h1{{font-size:28px;text-transform:uppercase;letter-spacing:.5px}} h1 b{{color:var(--o)}}
section{{border-top:2px solid var(--s);padding:16px 0}} h2{{font-size:20px;margin:0 0 6px}} h2 span{{color:var(--o);font-weight:600;font-size:16px}}
a{{color:var(--fg)}} .s a{{color:var(--o)}} .s,.t,.src{{color:var(--m);font-size:14px}} ul{{list-style:none;padding:0;margin:6px 0}} li{{padding:4px 0}}
input{{accent-color:var(--o);transform:scale(1.2);margin-right:8px}} .reglas{{background:#161517;border:1px solid var(--s);border-radius:12px;padding:12px 16px;font-size:14px}}
</style></head><body>
<h1>Para seguir · <b>{html.escape(plan["semana"])}</b></h1>
<div class="reglas"><b>Cómo:</b> seguí la cuenta del local (no el perfil personal del dueño), dale like a su último posteo y, si da, dejá un comentario corto y genuino.
<br><b>Filtro:</b> comercio de zona sur, que haya publicado en el último mes, que no sea una cadena grande.
<br><b>Ritmo:</b> {plan.get("por_dia", 12)} por día como máximo, repartidos en el día. No dejes de seguir a nadie de golpe.</div>
{"".join(dias)}
<script>document.querySelectorAll('input[data-k]').forEach(c=>{{const k='ps-{plan["semana"]}-'+c.dataset.k;
try{{c.checked=localStorage.getItem(k)==='1'}}catch(e){{}} c.onchange=()=>{{try{{localStorage.setItem(k,c.checked?'1':'0')}}catch(e){{}}}}}});</script>
</body></html>'''
open(sys.argv[2], 'w', encoding='utf-8').write(page)
print('ok', sys.argv[2])
