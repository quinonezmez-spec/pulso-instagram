import asyncio, pathlib, json
src = (pathlib.Path(__file__).parent / 'plantilla_base.py').read_text()
exec(src.split('# ---------- POST 1')[0])
from playwright.async_api import async_playwright

OUT2 = pathlib.Path('/home/claude/ig/semana_08dic'); OUT2.mkdir(parents=True, exist_ok=True)

def card_list(items, size=36):
    return ''.join(f'<div style="display:flex;gap:28px;align-items:flex-start;padding:26px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:44px;min-width:90px">{n}</span><div><div style="font-size:{size+4}px;font-weight:700">{t}</div><div class="body" style="font-size:{size-4}px;margin-top:6px">{d}</div></div></div>' for n,t,d in items)

def cta(title, body, n, size=84):
    return f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:{size}px">{title}</h2>
<p class="body" style="font-size:44px">{body}</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Escribinos: link en la bio.</p>
{foot(n,n)}</div>'''

posts = []  # (fecha, dia_texto, tema, slides, alts, texto)

# 1 · Mar 8 · Feriado (1 imagen)
posts.append(('2026-12-08','Martes 8 de diciembre','Feriado: avisá si abrís',[f'''<div class="slide" style="justify-content:center;gap:52px">
<span class="eyebrow">Hoy es feriado</span>
<h1 class="h" style="font-size:112px">¿Abrís hoy? <span class="o">Que se sepa.</span></h1>
<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:40px 48px">
<span class="h" style="font-size:52px">Abierto</span><span class="h o" style="font-size:52px">9 a 13 h</span></div>
<p class="body">En los feriados la gente sale con dudas. Si abrís, decilo grande. Si cerrás, avisá cuándo volvés.</p>
{foot(1,1)}</div>'''],
['¿Abrís hoy? Que se sepa. En los feriados la gente sale con dudas: si abrís, decilo grande; si cerrás, avisá cuándo volvés.'],
"""Feriado = la gente sale sin saber qué está abierto 🤔

Si abrís, que se vea.
Si cerrás, avisá cuándo volvés.
Y si tenés horario especial, ponelo grande.

Con una pantalla, ese aviso se cambia en el día, sin imprimir nada.

#feriado #pymes #comercioslocales #pantallasled #zonasur"""))

# 2 · Mié 9 · Qué mandarnos para tu spot (carrusel 5)
items = [('01','Tu logo, en buena calidad','El archivo original o un PNG con fondo transparente. Una foto del cartel no sirve.'),
         ('02','Fotos con buena luz','De tu producto, tu local o tu equipo. Mejor pocas y buenas que muchas y oscuras.'),
         ('03','Una sola oferta','La promo, el producto o el servicio que querés empujar este mes.'),
         ('04','Cómo encontrarte','WhatsApp, redes o dirección. Lo que quieras que la gente haga después de verte.')]
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Antes de tu spot</span>
<h1 class="h" style="font-size:100px">Qué nos tenés que <span class="o">mandar.</span></h1>
<p class="body">4 cosas. El resto lo hacemos nosotros.</p>
{foot(1,5,True)}</div>''']
s.append(f'''<div class="slide" style="gap:36px;justify-content:center"><span class="eyebrow">Lo que necesitamos</span>
<div>{card_list(items[:2],40)}</div>{foot(2,5)}</div>''')
s.append(f'''<div class="slide" style="gap:36px;justify-content:center"><span class="eyebrow">Lo que necesitamos</span>
<div>{card_list(items[2:],40)}</div>{foot(3,5)}</div>''')
s.append(f'''<div class="slide" style="justify-content:center;gap:44px">
<span class="eyebrow">Lo que no hace falta</span>
<h2 class="h" style="font-size:84px">Ni video, ni diseñador, ni <span class="o">editor.</span></h2>
<p class="body" style="font-size:44px">Con ese material armamos, animamos y te mostramos tu spot antes de que salga.</p>
{foot(4,5)}</div>''')
s.append(cta('¿Lo tenés a mano?','Mandánoslo por WhatsApp y arrancamos con tu spot.',5))
posts.append(('2026-12-09','Miércoles 9 de diciembre','Qué mandarnos para tu spot',s,
['Qué nos tenés que mandar para tu spot: 4 cosas, el resto lo hacemos nosotros.',
 '01 Tu logo en buena calidad. 02 Fotos con buena luz.',
 '03 Una sola oferta. 04 Cómo encontrarte.',
 'Lo que no hace falta: ni video, ni diseñador, ni editor.',
 '¿Lo tenés a mano? Mandánoslo por WhatsApp. Link en la bio.'],
"""¿Querés anunciar pero no tenés nada armado? Tranqui 👇

Solo necesitamos:
1️⃣ Tu logo en buena calidad.
2️⃣ Un par de fotos con buena luz.
3️⃣ La oferta que querés empujar.
4️⃣ Cómo te encuentran.

Del video, el diseño y la animación nos encargamos nosotros 🎬

#pantallasled #publicidad #pymes #emprendedores #zonasur"""))

# 3 · Jue 10 · 15 segundos (1 imagen)
seg = [('0–3 s','Tu marca','Que se sepa quién sos desde el arranque.'),
       ('3–10 s','La oferta','Una sola idea, en letra grande.'),
       ('10–15 s','Cómo llegar','WhatsApp, redes o dirección, y tu logo al cierre.')]
bar = ''.join(f'<div style="flex:{w};height:26px;background:{c};border-radius:6px"></div>' for w,c in [(3,'#F4F1EC'),(7,'#FF5B1F'),(5,'#2A2826')])
rows = ''.join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:34px;min-width:190px">{a}</span><div><div style="font-size:40px;font-weight:700">{t}</div><div class="body" style="font-size:32px;margin-top:4px">{d}</div></div></div>' for a,t,d in seg)
posts.append(('2026-12-10','Jueves 10 de diciembre','Qué entra en 15 segundos',[f'''<div class="slide" style="justify-content:center;gap:40px">
<span class="eyebrow">Detrás del spot</span>
<h1 class="h" style="font-size:88px">Así se reparten <span class="o">15 segundos.</span></h1>
<div style="display:flex;gap:10px;margin:8px 0">{bar}</div>
<div>{rows}</div>
{foot(1,1)}</div>'''],
['Así se reparten 15 segundos de un spot: de 0 a 3 segundos tu marca, de 3 a 10 la oferta, de 10 a 15 cómo llegar y tu logo al cierre.'],
"""15 segundos parecen poco. Bien usados, alcanzan ⏱️

0 a 3 s: tu marca.
3 a 10 s: la oferta, una sola.
10 a 15 s: cómo llegar y tu logo al cierre.

Así pensamos cada spot que hacemos en PULSO. Guardalo para tu próximo aviso 📌

#motiongraphics #publicidad #pantallasled #pymes #zonasur"""))

# 4 · Vie 11 · Más ideas por rubro (carrusel 4)
rubros = [('Salud y odontología','Un tratamiento por mes y cómo pedir turno.'),
          ('Institutos y colegios','Las inscripciones abiertas, con fecha de cierre.'),
          ('Ópticas','La promo en anteojos de sol para el verano.'),
          ('Corralones y ferreterías','Lo que más buscan en temporada, con tu marca bien grande.')]
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Ideas por rubro · parte 2</span>
<h1 class="h" style="font-size:96px">4 rubros más, 4 <span class="o">ideas</span> de aviso.</h1>
<p class="body">Deslizá y buscá el tuyo.</p>
{foot(1,4,True)}</div>''']
s.append(f'''<div class="slide" style="gap:36px;justify-content:center"><span class="eyebrow">Ideas por rubro</span>
<div>{card_list([(f"0{i+1}",t,d) for i,(t,d) in enumerate(rubros[:2])],40)}</div>{foot(2,4)}</div>''')
s.append(f'''<div class="slide" style="gap:36px;justify-content:center"><span class="eyebrow">Ideas por rubro</span>
<div>{card_list([(f"0{i+3}",t,d) for i,(t,d) in enumerate(rubros[2:])],40)}</div>{foot(3,4)}</div>''')
s.append(cta('¿Tu rubro tampoco está?','Contanos qué vendés y te armamos una idea de spot.',4,80))
posts.append(('2026-12-11','Viernes 11 de diciembre','Más ideas por rubro',s,
['Ideas por rubro, parte 2: 4 rubros más, 4 ideas de aviso.',
 'Salud y odontología: un tratamiento por mes y cómo pedir turno. Institutos y colegios: inscripciones abiertas con fecha de cierre.',
 'Ópticas: promo en anteojos de sol para el verano. Corralones y ferreterías: lo que más buscan en temporada.',
 '¿Tu rubro tampoco está? Contanos qué vendés y te armamos una idea de spot.'],
"""Segunda tanda de ideas por rubro 👇

🦷 Salud: un tratamiento por mes y cómo pedir turno.
📚 Institutos: inscripciones abiertas, con fecha de cierre.
🕶️ Ópticas: anteojos de sol para el verano.
🧱 Corralones: lo que más buscan en temporada.

¿Tu rubro no apareció? Escribinos y te tiramos una idea.

#publicidad #pantallasled #pymes #emprendedores #zonasur"""))

# 5 · Sáb 12 · Frases que sobran (carrusel 3)
frases = [('Somos líderes en el rubro','Envío gratis este finde'),
          ('Calidad y servicio','Turnos en el día'),
          ('Los mejores precios','2x1 hasta el domingo'),
          ('Consultá sin compromiso','Escribinos al WhatsApp')]
rows = ''.join(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:28px;padding:28px 0;border-top:2px solid #2A2826;align-items:center"><span style="font-size:34px;color:#8E8780;text-decoration:line-through">{a}</span><span style="font-size:36px;font-weight:700">{b}</span></div>' for a,b in frases)
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Consejo para tu aviso</span>
<h1 class="h" style="font-size:100px">Frases que <span class="o">sobran</span> en tu aviso.</h1>
<p class="body">Las ves en todos lados. Por eso nadie las lee.</p>
{foot(1,3,True)}</div>''',
f'''<div class="slide" style="gap:32px;justify-content:center">
<div style="display:grid;grid-template-columns:1fr 1fr;gap:28px"><span class="eyebrow" style="color:#8E8780">En vez de esto</span><span class="eyebrow">Probá con esto</span></div>
<div>{rows}</div>
<p class="body" style="font-size:34px">Algo concreto le gana siempre a algo lindo.</p>
{foot(2,3)}</div>''',
cta('¿Tu aviso tiene alguna?','Mandánoslo y te ayudamos a dejarlo más corto y más claro.',3,80)]
posts.append(('2026-12-12','Sábado 12 de diciembre','Frases que sobran en tu aviso',s,
['Frases que sobran en tu aviso: las ves en todos lados, por eso nadie las lee.',
 'En vez de "Somos líderes en el rubro", probá "Envío gratis este finde". En vez de "Calidad y servicio", "Turnos en el día". En vez de "Los mejores precios", "2x1 hasta el domingo". En vez de "Consultá sin compromiso", "Escribinos al WhatsApp".',
 '¿Tu aviso tiene alguna? Mandánoslo y te ayudamos a dejarlo más corto y más claro.'],
"""“Calidad y servicio”. “Los mejores precios”. “Consultá sin compromiso”.

Las leíste mil veces y por eso ya no las ves 🙈

Cambialas por algo concreto: una oferta, una fecha, un dato. Deslizá y mirá los ejemplos 👉

#publicidad #diseñopublicitario #consejosdemarketing #pymes #zonasur"""))

# 6 · Dom 13 · Marca (1 imagen)
posts.append(('2026-12-13','Domingo 13 de diciembre','Tu marca en el camino de siempre',[f'''<div class="slide" style="justify-content:center;gap:56px">
{VISOR.format(s=150, c="#F4F1EC")}
<h1 class="h" style="font-size:96px">Te ven cuando van.<br><span class="o">Te ven cuando vuelven.</span></h1>
<p class="body" style="max-width:820px">Tu spot en pantallas LED de zona sur, en el camino de todos los días.</p>
{foot(1,1)}</div>'''],
['Te ven cuando van. Te ven cuando vuelven. Tu spot en pantallas LED de zona sur, en el camino de todos los días.'],
"""La gente hace el mismo camino todos los días: al trabajo, al colegio, al súper 🚶‍♀️🚗

Si tu marca está en ese camino, te ven a la ida y a la vuelta.

Pantallas LED en zona sur, con tu spot animado incluido. Escribinos: link en la bio 👆

#pantallasled #publicidadexterior #zonasur #pymes #quilmes"""))

# 7 · Lun 14 · Cambiar tu promo: cartel vs pantalla (carrusel 3)
def col(title, steps, hl):
    li = ''.join(f'<div style="display:flex;gap:18px;align-items:center;padding:18px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:30px;min-width:52px;color:{"#FF5B1F" if hl else "#5E5A57"}">{i+1:02d}</span><span style="font-size:32px;font-weight:{700 if hl else 500};color:{"#F4F1EC" if hl else "#8E8780"}">{t}</span></div>' for i,t in enumerate(steps))
    return f'<div class="card" style="flex:1;padding:36px 36px;{"border-color:#FF5B1F" if hl else ""}"><div class="h" style="font-size:36px;margin-bottom:18px;{"color:#FF5B1F" if hl else "color:#8E8780"}">{title}</div>{li}</div>'
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Cartel vs pantalla</span>
<h1 class="h" style="font-size:96px">Cambió tu promo. <span class="o">¿Y ahora?</span></h1>
<p class="body">Lo que tenés que hacer con un cartel y con una pantalla.</p>
{foot(1,3,True)}</div>''',
f'''<div class="slide" style="gap:36px;justify-content:center">
<span class="eyebrow">Para cambiar el aviso</span>
<div style="display:flex;gap:24px">{col('Cartel',['Rediseñar','Imprimir otra lona','Coordinar la colocación','Esperar'],False)}{col('PULSO',['Nos escribís','Ajustamos el spot','Lo aprobás','Sale al aire'],True)}</div>
{foot(2,3)}</div>''',
cta('Tu aviso, al día con tu negocio.','Con una pantalla, la promo nueva sale sin reimprimir nada.',3,80)]
posts.append(('2026-12-14','Lunes 14 de diciembre','Cambiar tu promo: cartel vs pantalla',s,
['Cambió tu promo, ¿y ahora? Lo que tenés que hacer con un cartel y con una pantalla.',
 'Con un cartel: rediseñar, imprimir otra lona, coordinar la colocación y esperar. Con PULSO: nos escribís, ajustamos el spot, lo aprobás y sale al aire.',
 'Tu aviso, al día con tu negocio. Con una pantalla, la promo nueva sale sin reimprimir nada.'],
"""Cambió el precio, terminó la promo o arrancó la temporada. ¿Qué hacés con tu aviso? 🤷

🪧 Con un cartel: rediseñar, reimprimir, volver a colocar y esperar.
📺 Con PULSO: nos escribís, ajustamos el spot, lo aprobás y sale.

Deslizá y comparalo 👉

#publicidadexterior #pantallasled #zonasur #pymes #quilmes"""))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width':1080,'height':1350})
        meta = []
        for fecha, dia, tema, slides, alts, texto in posts:
            d = OUT2/fecha; d.mkdir(exist_ok=True)
            assert len(alts) == len(slides), fecha
            for i, sl in enumerate(slides, 1):
                await pg.set_content(page(sl)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=str(d/f'{i}.png'))
            (d/'texto.txt').write_text(f'Fecha: {dia} de 2026\nHora: 19:30\nTema: {tema}\n\n{texto}\n', encoding='utf-8')
            meta.append(dict(fecha=fecha, dia=dia, tema=tema, n=len(slides), alts=alts, texto=texto))
        (OUT2/'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
        await b.close()
asyncio.run(main())
