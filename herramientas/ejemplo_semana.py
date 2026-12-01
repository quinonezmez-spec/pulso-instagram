import asyncio, pathlib, re, sys
sys.argv = ['x']
src = pathlib.Path('/home/claude/ig/render.py').read_text()
# reuse base helpers (everything before POST 1)
exec(src.split('# ---------- POST 1')[0])
from playwright.async_api import async_playwright

OUT2 = pathlib.Path('/mnt/user-data/outputs/ig/semana_28nov'); OUT2.mkdir(parents=True, exist_ok=True)

def card_list(items, size=36):
    return ''.join(f'<div style="display:flex;gap:28px;align-items:flex-start;padding:26px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:44px;min-width:90px">{n}</span><div><div style="font-size:{size+4}px;font-weight:700">{t}</div><div class="body" style="font-size:{size-4}px;margin-top:6px">{d}</div></div></div>' for n,t,d in items)

posts = {}

# 1 · Sáb 28 · La fórmula del aviso (1 imagen)
posts['2026-11-28 La formula del aviso'] = ([f'''<div class="slide" style="justify-content:center;gap:44px">
<span class="eyebrow">La fórmula</span>
<h1 class="h" style="font-size:92px">Un aviso que funciona tiene <span class="o">3 cosas.</span></h1>
<div style="display:flex;gap:20px">{''.join(f'<div class="card" style="flex:1;text-align:center;padding:40px 20px"><div class="num" style="font-size:40px">{n}</div><div style="font-size:38px;font-weight:700;margin-top:14px">{t}</div></div>' for n,t in [('01','Tu marca'),('02','Una oferta'),('03','Cómo llegar')])}</div>
<p class="body">Todo lo demás estorba. En la calle tenés unos segundos: usalos para lo que hace que te elijan.</p>
{foot(1,1)}</div>'''],
"""Si tu aviso tiene más de 3 cosas, le sobra algo.

1️⃣ Tu marca: que se reconozca de un vistazo.
2️⃣ Una oferta: una sola, clara.
3️⃣ Cómo llegar: dirección, WhatsApp o redes.

Guardalo para cuando armes tu próximo aviso 📌

#publicidad #pantallasled #zonasur #pymes #marketinglocal""")

# 2 · Dom 29 · Marca (1 imagen)
posts['2026-11-29 Que tu marca se sienta'] = ([f'''<div class="slide" style="justify-content:center;align-items:center;text-align:center;gap:60px">
{VISOR.format(s=260, c="#F4F1EC")}
<h1 class="h" style="font-size:86px">Que tu marca se sienta en la <span class="o">ciudad.</span></h1>
<p class="body" style="max-width:800px">Pantallas LED en zona sur, con tu spot animado incluido.</p>
{foot(1,1)}</div>'''],
"""Hay marcas que la gente ve todos los días camino al trabajo, al colegio o al súper.

Con PULSO la tuya puede ser una de esas: pantallas LED en zona sur y el spot animado lo hacemos nosotros.

Escribinos: link en la bio 👆

#pantallasled #publicidadexterior #zonasur #pymes #quilmes""")

# 3 · Lun 30 · Detrás de un spot (carrusel 5)
steps = [('01','Qué querés decir','Una idea, una oferta. Lo definimos juntos por WhatsApp.'),
         ('02','Lo diseñamos','Tu logo, tus colores, texto grande para que se lea de lejos.'),
         ('03','Lo animamos','Edición y motion en After Effects: movimiento justo, sin efectos de más.'),
         ('04','Lo aprobás','Te mandamos el spot. Si querés cambiar algo, lo cambiamos.'),]
s3 = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Detrás de escena</span>
<h1 class="h" style="font-size:100px">Cómo nace un spot de <span class="o">15 segundos.</span></h1>
{foot(1,6,True)}</div>''']
for i,(n,t,d) in enumerate(steps):
    s3.append(f'''<div class="slide" style="justify-content:center;gap:40px">
<span class="num" style="font-size:180px;line-height:1">{n}</span>
<h2 class="h" style="font-size:84px">{t}</h2>
<p class="body" style="font-size:44px">{d}</p>
{foot(i+2,6)}</div>''')
s3.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:84px">Y sale a la calle.</h2>
<p class="body" style="font-size:44px">Todo eso viene incluido cuando anunciás en PULSO. Vos no tenés que conseguir diseñador ni editor.</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Reservá tu lugar: link en la bio.</p>
{foot(6,6)}</div>''')
posts['2026-11-30 Como nace un spot'] = (s3,
"""¿Qué pasa entre que nos escribís y tu marca aparece en la pantalla? 👇

1. Definimos qué querés decir.
2. Lo diseñamos con tu logo y tus colores.
3. Lo animamos en After Effects.
4. Lo aprobás y sale a la calle.

Todo eso viene incluido cuando anunciás en PULSO.

#motiongraphics #aftereffects #publicidad #pantallasled #zonasur""")

# 4 · Mar 1 · Ideas por rubro (carrusel 4)
rubros = [('Concesionarias','El modelo del mes, la tasa o el anticipo. Un auto en movimiento llama más que uno quieto.'),
          ('Inmobiliarias','Una propiedad destacada por semana. La cambiás sin reimprimir nada.'),
          ('Gimnasios','Promo de inscripción por temporada: verano, vuelta de vacaciones, año nuevo.'),
          ('Gastronomía','El plato o la promo del día, justo a la hora en que la gente tiene hambre.')]
s4 = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Ideas por rubro</span>
<h1 class="h" style="font-size:96px">¿Qué pondrías vos en la <span class="o">pantalla?</span></h1>
<p class="body">4 ideas para 4 rubros. Deslizá y fijate cuál es el tuyo.</p>
{foot(1,4,True)}</div>''']
s4.append(f'''<div class="slide" style="gap:36px"><span class="eyebrow">Ideas por rubro</span>
<div>{card_list([(f"0{i+1}",t,d) for i,(t,d) in enumerate(rubros[:2])],40)}</div>{foot(2,4)}</div>''')
s4.append(f'''<div class="slide" style="gap:36px"><span class="eyebrow">Ideas por rubro</span>
<div>{card_list([(f"0{i+3}",t,d) for i,(t,d) in enumerate(rubros[2:])],40)}</div>{foot(3,4)}</div>''')
s4.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:80px">¿Tu rubro no está?</h2>
<p class="body" style="font-size:44px">Escribinos y te armamos una idea de spot para tu negocio, sin compromiso.</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Link en la bio.</p>
{foot(4,4)}</div>''')
posts['2026-12-01 Ideas por rubro'] = (s4,
"""Cada rubro tiene su mejor aviso 👇

🚗 Concesionarias: el modelo del mes.
🏠 Inmobiliarias: una propiedad por semana.
💪 Gimnasios: la promo de la temporada.
🍔 Gastronomía: el plato del día, a la hora justa.

¿Tu rubro no está? Escribinos y te armamos una idea de spot.

#publicidad #pantallasled #zonasur #pymes #emprendedores""")

# 5 · Mié 2 · Preguntas frecuentes (carrusel 4)
faqs = [('¿Tengo que tener el video hecho?','No. El spot animado lo hacemos nosotros y viene incluido.'),
        ('¿Cuánto dura mi aviso?','15 segundos, y se repite durante todo el día.'),
        ('¿Puedo cambiarlo?','Sí. Una promo o un precio se actualizan a distancia, sin reimprimir.'),
        ('¿Dónde están las pantallas?','En puntos con mucho movimiento de zona sur. Escribinos y te mostramos cuáles están disponibles.')]
s5 = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Preguntas frecuentes</span>
<h1 class="h" style="font-size:104px">Lo que más nos <span class="o">preguntan.</span></h1>
{foot(1,4,True)}</div>''']
for k in range(2):
    rows = ''.join(f'<div class="card" style="display:flex;flex-direction:column;gap:14px"><div style="font-size:40px;font-weight:700">{q}</div><div class="body" style="font-size:34px">{a}</div></div>' for q,a in faqs[k*2:k*2+2])
    s5.append(f'''<div class="slide" style="gap:32px;justify-content:center"><span class="eyebrow">Preguntas frecuentes</span>{rows}{foot(k+2,4)}</div>''')
s5.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:80px">¿Te quedó alguna duda?</h2>
<p class="body" style="font-size:44px">Mandanos un WhatsApp y te respondemos en el día.</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Link en la bio.</p>
{foot(4,4)}</div>''')
posts['2026-12-02 Preguntas frecuentes'] = (s5,
"""Las 4 preguntas que más nos hacen 👇

¿Tengo que tener el video? No, lo hacemos nosotros.
¿Cuánto dura? 15 segundos, todo el día.
¿Puedo cambiarlo? Sí, sin reimprimir nada.
¿Dónde están las pantallas? En zona sur. Escribinos y te mostramos cuáles hay.

#pantallasled #publicidadexterior #zonasur #pymes #quilmes""")

# 6 · Jue 3 · Fin de año (carrusel 3)
s6 = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Diciembre</span>
<h1 class="h" style="font-size:100px">Fin de año se juega en la <span class="o">calle.</span></h1>
{foot(1,3,True)}</div>''',
f'''<div class="slide" style="justify-content:center;gap:40px">
<span class="eyebrow">Ideas para tu aviso de fiestas</span>
<div>{card_list([('01','Tu promo de fiestas','Regalos, combos o descuentos de fin de año.'),('02','Horarios especiales','Que sepan que abrís el 24 y el 31.'),('03','Tu saludo de marca','Un cierre de año que te deje en la cabeza de la gente.')],40)}</div>
{foot(2,3)}</div>''',
f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:84px">Los lugares de diciembre se llenan primero.</h2>
<p class="body" style="font-size:44px">Reservá el tuyo y te hacemos el spot de fiestas.</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Escribinos: link en la bio.</p>
{foot(3,3)}</div>''']
posts['2026-12-03 Fin de ano en la calle'] = (s6,
"""Diciembre es el mes en que más se sale a comprar 🎄

Tres ideas para tu aviso de fiestas:
🎁 Tu promo de fin de año.
🕒 Tus horarios especiales del 24 y el 31.
✨ Un saludo de marca que te deje en la cabeza de la gente.

Reservá tu lugar y te hacemos el spot de fiestas.

#publicidad #pantallasled #zonasur #pymes #navidad""")

# 7 · Vie 4 · Checklist (1 imagen)
checks = ['Se lee en 3 segundos','Tiene una sola oferta','La letra es grande y contrasta','Tu logo se reconoce','Dice cómo encontrarte']
rows = ''.join(f'<div style="display:flex;gap:28px;align-items:center;padding:24px 0;border-top:2px solid #2A2826"><span style="width:56px;height:56px;border-radius:14px;background:#FF5B1F;display:flex;align-items:center;justify-content:center"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#0D0D0F" stroke-width="3" stroke-linecap="round"><path d="M5 12l5 5L20 7"/></svg></span><span style="font-size:42px;font-weight:700">{c}</span></div>' for c in checks)
posts['2026-12-04 Checklist del aviso'] = ([f'''<div class="slide" style="gap:40px;justify-content:center">
<span class="eyebrow">Checklist</span>
<h1 class="h" style="font-size:78px">Tu aviso está listo si…</h1>
<div>{rows}</div>{foot(1,1)}</div>'''],
"""Antes de mandar tu aviso a imprimir o a la pantalla, pasale este checklist ✅

✔ Se lee en 3 segundos.
✔ Tiene una sola oferta.
✔ La letra es grande y contrasta.
✔ Tu logo se reconoce.
✔ Dice cómo encontrarte.

Si le falta alguno, escribinos: el spot lo hacemos nosotros.

#publicidad #diseñopublicitario #pantallasled #pymes #zonasur""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width':1080,'height':1350})
        for folder,(slides,caption) in posts.items():
            d = OUT2/folder; d.mkdir(exist_ok=True)
            for i,s in enumerate(slides,1):
                await pg.set_content(page(s)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=str(d/f'{i}.png'))
            dia = folder[:10]
            (d/'texto.txt').write_text(f'PUBLICACIÓN: {dia} · 19:30\nImágenes: {len(slides)} · en orden · formato 4:5\n\n{caption}\n', encoding='utf-8')
        await b.close()
asyncio.run(main())
for f,(s,c) in posts.items():
    print(f, len(s), 'imgs', len(re.findall(r'#\w+', c)), 'hashtags')
