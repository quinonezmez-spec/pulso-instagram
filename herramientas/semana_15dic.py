import asyncio, pathlib, json
src = (pathlib.Path(__file__).parent / 'plantilla_base.py').read_text()
exec(src.split('# ---------- POST 1')[0])
from playwright.async_api import async_playwright

OUT2 = pathlib.Path('/home/claude/ig/semana_15dic'); OUT2.mkdir(parents=True, exist_ok=True)

def card_list(items, size=36):
    return ''.join(f'<div style="display:flex;gap:28px;align-items:flex-start;padding:26px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:44px;min-width:90px">{n}</span><div><div style="font-size:{size+4}px;font-weight:700">{t}</div><div class="body" style="font-size:{size-4}px;margin-top:6px">{d}</div></div></div>' for n,t,d in items)

def cta(title, body, n, size=84):
    return f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:{size}px">{title}</h2>
<p class="body" style="font-size:44px">{body}</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Escribinos: link en la bio.</p>
{foot(n,n)}</div>'''

posts = []  # (fecha, dia_texto, tema, slides, alts, texto)

# 1 · Mar 15 · Calendario de fin de año (1 imagen)
fechas = [('Hasta el 18','Aguinaldo','Tu promo para el que cobra.'),
          ('24 y 25','Nochebuena y Navidad','Horarios especiales y encargos.'),
          ('31','Fin de año','Último día para pedir y retirar.'),
          ('6 de enero','Reyes','Regalos, con tiempo.')]
rows = ''.join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:24px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:34px;min-width:250px">{a}</span><div><div style="font-size:40px;font-weight:700">{t}</div><div class="body" style="font-size:32px;margin-top:4px">{d}</div></div></div>' for a,t,d in fechas)
posts.append(('2026-12-15','Martes 15 de diciembre','Fechas que quedan del año',[f'''<div class="slide" style="justify-content:center;gap:40px">
<span class="eyebrow">Fechas del mes</span>
<h1 class="h" style="font-size:92px">Lo que queda del año, <span class="o">fecha por fecha.</span></h1>
<div>{rows}</div>
{foot(1,1)}</div>'''],
['Lo que queda del año, fecha por fecha: aguinaldo hasta el 18, Nochebuena y Navidad el 24 y 25, fin de año el 31 y Reyes el 6 de enero, con una idea de aviso para cada una.'],
"""Quedan pocas semanas y cada una tiene su aviso 🗓️

💸 Aguinaldo (hasta el 18): tu promo para el que cobra.
🎄 24 y 25: horarios especiales y encargos.
🥂 31: último día para pedir y retirar.
🎁 Reyes: que te encuentren con tiempo.

Guardalo y armá tu aviso para cada fecha 📌

#fiestas #pymes #comercioslocales #pantallasled #zonasur"""))

# 2 · Mié 16 · Colores que se leen de lejos (carrusel 4)
def sw(bg, fg, txt, ok):
    mark = '<span style="font-size:30px;font-weight:800;color:#FF5B1F">SÍ</span>' if ok else '<span style="font-size:30px;font-weight:800;color:#8E8780">NO</span>'
    return f'<div style="display:flex;align-items:center;gap:28px"><div style="flex:1;height:150px;border-radius:22px;background:{bg};display:flex;align-items:center;justify-content:center;{"border:2px solid #2A2826" if bg=="#0D0D0F" else ""}"><span class="h" style="font-size:46px;color:{fg}">{txt}</span></div><div style="min-width:70px;text-align:center">{mark}</div></div>'
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Consejo para tu aviso</span>
<h1 class="h" style="font-size:100px">Colores que se leen <span class="o">de lejos.</span></h1>
<p class="body">Y los que hacen que tu aviso desaparezca.</p>
{foot(1,4,True)}</div>''',
f'''<div class="slide" style="gap:30px;justify-content:center">
<span class="eyebrow">Funcionan</span>
{sw('#0D0D0F','#F4F1EC','2x1 hoy',True)}
{sw('#F4F1EC','#0D0D0F','2x1 hoy',True)}
{sw('#FF5B1F','#0D0D0F','2x1 hoy',True)}
<p class="body" style="font-size:34px">Claro sobre oscuro, o al revés. Mucha diferencia entre el fondo y la letra.</p>
{foot(2,4)}</div>''',
f'''<div class="slide" style="gap:30px;justify-content:center">
<span class="eyebrow" style="color:#8E8780">Se pierden</span>
{sw('#6B6763','#8E8A86','2x1 hoy',False)}
{sw('#2F6B3A','#C8402F','2x1 hoy',False)}
{sw('#F4F1EC','#E9D86A','2x1 hoy',False)}
<p class="body" style="font-size:34px">Gris sobre gris, rojo sobre verde, amarillo sobre blanco: de cerca zafan, de lejos no.</p>
{foot(3,4)}</div>''',
f'''<div class="slide" style="justify-content:center;gap:44px">
<span class="eyebrow">La prueba</span>
<h2 class="h" style="font-size:84px">Achicá tu aviso y <span class="o">alejalo.</span></h2>
<p class="body" style="font-size:44px">Ponelo en el celu, estirá el brazo y miralo un segundo. Si no leés la oferta, la calle tampoco.</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">¿Dudas con el tuyo? Link en la bio.</p>
{foot(4,4)}</div>''']
posts.append(('2026-12-16','Miércoles 16 de diciembre','Colores que se leen de lejos',s,
['Colores que se leen de lejos, y los que hacen que tu aviso desaparezca.',
 'Combinaciones que funcionan: letra clara sobre negro, letra negra sobre fondo claro y letra negra sobre naranja.',
 'Combinaciones que se pierden: gris sobre gris, rojo sobre verde y amarillo sobre blanco.',
 'La prueba: achicá tu aviso en el celular, estirá el brazo y miralo un segundo. Si no leés la oferta, la calle tampoco.'],
"""Un aviso lindo que no se lee de lejos no sirve 👀

✅ Claro sobre oscuro, o al revés.
❌ Gris sobre gris, rojo sobre verde, amarillo sobre blanco.

La prueba más fácil: achicalo en el celu, estirá el brazo y miralo un segundo. Deslizá 👉

#diseñopublicitario #publicidad #pantallasled #pymes #zonasur"""))

# 3 · Jue 17 · Preguntas frecuentes, parte 2 (carrusel 4)
faq = [('¿El spot tiene sonido?','No. En la calle se mira, no se escucha. Lo armamos para que se entienda sin audio.'),
       ('¿Lo veo antes de que salga?','Sí. Te lo mostramos y sale recién cuando lo aprobás.'),
       ('¿Puedo cambiar el aviso?','Sí. Si cambia tu promo, nos escribís y ajustamos el spot.'),
       ('¿Necesito web o redes?','No. Alcanza con un WhatsApp o una dirección para que te encuentren.')]
def qa(items, n0):
    return ''.join(f'<div style="padding:34px 0;border-top:2px solid #2A2826"><div style="display:flex;gap:24px;align-items:baseline"><span class="num" style="font-size:40px;min-width:80px">{n0+i:02d}</span><div><div style="font-size:44px;font-weight:700">{q}</div><div class="body" style="font-size:34px;margin-top:10px">{a}</div></div></div></div>' for i,(q,a) in enumerate(items))
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Preguntas frecuentes · parte 2</span>
<h1 class="h" style="font-size:100px">Lo que nos <span class="o">preguntan</span> antes de arrancar.</h1>
<p class="body">4 respuestas cortas.</p>
{foot(1,4,True)}</div>''',
f'''<div class="slide" style="gap:24px;justify-content:center"><span class="eyebrow">Preguntas frecuentes</span><div>{qa(faq[:2],1)}</div>{foot(2,4)}</div>''',
f'''<div class="slide" style="gap:24px;justify-content:center"><span class="eyebrow">Preguntas frecuentes</span><div>{qa(faq[2:],3)}</div>{foot(3,4)}</div>''',
cta('¿Te quedó otra duda?','Preguntanos por WhatsApp. Te respondemos sin vueltas.',4)]
posts.append(('2026-12-17','Jueves 17 de diciembre','Preguntas frecuentes parte 2',s,
['Preguntas frecuentes, parte 2: lo que nos preguntan antes de arrancar.',
 '¿El spot tiene sonido? No, en la calle se mira, no se escucha. ¿Lo veo antes de que salga? Sí, sale cuando lo aprobás.',
 '¿Puedo cambiar el aviso? Sí, si cambia tu promo ajustamos el spot. ¿Necesito web o redes? No, alcanza con un WhatsApp o una dirección.',
 '¿Te quedó otra duda? Preguntanos por WhatsApp. Link en la bio.'],
"""Más preguntas que nos hacen 👇

🔇 ¿Tiene sonido? No: en la calle se mira, no se escucha.
👀 ¿Lo veo antes? Sí, sale cuando lo aprobás.
🔄 ¿Lo puedo cambiar? Sí, si cambia tu promo lo ajustamos.
📱 ¿Necesito web o redes? No, alcanza con un WhatsApp.

¿Tenés otra? Dejala en los comentarios 💬

#preguntasfrecuentes #pantallasled #publicidad #pymes #zonasur"""))

# 4 · Vie 18 · Ideas de fin de año por rubro (carrusel 4)
rubros = [('Gastronomía','Encargos para las fiestas, con el último día para pedir.'),
          ('Peluquerías y estética','Turnos para antes del 24 y del 31.'),
          ('Gimnasios','El plan de verano para arrancar enero.'),
          ('Jugueterías y regalerías','Reyes: lo más pedido, con tiempo.')]
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Ideas por rubro · fin de año</span>
<h1 class="h" style="font-size:96px">Qué anunciar en las <span class="o">fiestas</span> según tu rubro.</h1>
<p class="body">Deslizá y buscá el tuyo.</p>
{foot(1,4,True)}</div>''',
f'''<div class="slide" style="gap:36px;justify-content:center"><span class="eyebrow">Fin de año</span>
<div>{card_list([(f"0{i+1}",t,d) for i,(t,d) in enumerate(rubros[:2])],40)}</div>{foot(2,4)}</div>''',
f'''<div class="slide" style="gap:36px;justify-content:center"><span class="eyebrow">Fin de año</span>
<div>{card_list([(f"0{i+3}",t,d) for i,(t,d) in enumerate(rubros[2:])],40)}</div>{foot(3,4)}</div>''',
cta('Una fecha, una oferta, un aviso.','Contanos qué querés vender en las fiestas y armamos tu spot.',4,80)]
posts.append(('2026-12-18','Viernes 18 de diciembre','Ideas de fin de año por rubro',s,
['Qué anunciar en las fiestas según tu rubro.',
 'Gastronomía: encargos para las fiestas, con el último día para pedir. Peluquerías y estética: turnos para antes del 24 y del 31.',
 'Gimnasios: el plan de verano para arrancar enero. Jugueterías y regalerías: Reyes, lo más pedido, con tiempo.',
 'Una fecha, una oferta, un aviso. Contanos qué querés vender en las fiestas y armamos tu spot.'],
"""Las fiestas no son iguales para todos los rubros 🎄

🍝 Gastronomía: encargos, con el último día para pedir.
💇 Peluquerías: turnos antes del 24 y del 31.
🏋️ Gimnasios: el plan de verano para enero.
🧸 Jugueterías: Reyes, con tiempo.

¿Tu rubro no está? Escribinos y te tiramos una idea.

#fiestas #ideasdenegocio #pantallasled #pymes #zonasur"""))

# 5 · Sáb 19 · Mitos (carrusel 3)
mitos = [('“Es solo para marcas grandes.”','Es para cualquier negocio que quiera que lo vean en su zona.'),
         ('“Necesito tener un video.”','No. Con tu logo y un par de fotos lo armamos nosotros.'),
         ('“Cuanta más info, mejor.”','Al revés: una sola oferta se recuerda; diez cosas, ninguna.')]
rows = ''.join(f'<div style="padding:30px 0;border-top:2px solid #2A2826"><div style="font-size:40px;font-weight:700;color:#8E8780;text-decoration:line-through">{m}</div><div style="font-size:36px;font-weight:600;margin-top:12px">{v}</div></div>' for m,v in mitos)
s = [f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Mitos</span>
<h1 class="h" style="font-size:100px">3 cosas que <span class="o">no son así.</span></h1>
<p class="body">Lo que escuchamos sobre anunciar en pantallas.</p>
{foot(1,3,True)}</div>''',
f'''<div class="slide" style="gap:24px;justify-content:center"><span class="eyebrow">Mito y realidad</span><div>{rows}</div>{foot(2,3)}</div>''',
cta('¿Tenías alguno de estos?','Preguntanos lo que quieras antes de anunciar.',3,84)]
posts.append(('2026-12-19','Sábado 19 de diciembre','Mitos de anunciar en pantallas',s,
['3 cosas que no son así: lo que escuchamos sobre anunciar en pantallas.',
 'Mito: es solo para marcas grandes. Realidad: es para cualquier negocio que quiera que lo vean en su zona. Mito: necesito tener un video. Realidad: con tu logo y fotos lo armamos nosotros. Mito: cuanta más info, mejor. Realidad: una sola oferta se recuerda.',
 '¿Tenías alguno de estos? Preguntanos lo que quieras antes de anunciar. Link en la bio.'],
"""Tres cosas que escuchamos seguido y no son así 🙅

❌ “Es solo para marcas grandes.”
❌ “Necesito tener un video.”
❌ “Cuanta más info, mejor.”

Deslizá y mirá por qué 👉

#mitos #publicidad #pantallasled #pymes #zonasur"""))

# 6 · Dom 20 · Lona al sol vs pantalla (1 imagen)
posts.append(('2026-12-20','Domingo 20 de diciembre','La lona al sol vs la pantalla',[f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Cartel vs pantalla</span>
<h1 class="h" style="font-size:96px">La lona se destiñe. <span class="o">Tu spot, no.</span></h1>
<div style="display:flex;gap:24px">
<div class="card" style="flex:1;display:flex;flex-direction:column;gap:20px"><div style="height:200px;border-radius:18px;background:linear-gradient(135deg,#B9A79A,#D8CDC4);display:flex;align-items:center;justify-content:center"><span class="h" style="font-size:40px;color:#EFE7E0">Promo</span></div><span style="font-size:30px;color:#8E8780;font-weight:600">Lona, después del verano</span></div>
<div class="card" style="flex:1;display:flex;flex-direction:column;gap:20px;border-color:#FF5B1F"><div style="height:200px;border-radius:18px;background:#FF5B1F;display:flex;align-items:center;justify-content:center"><span class="h" style="font-size:40px;color:#0D0D0F">Promo</span></div><span style="font-size:30px;font-weight:700">Spot, el primer día y el último</span></div>
</div>
<p class="body">El sol de enero no le saca color a una pantalla.</p>
{foot(1,1)}</div>'''],
['La lona se destiñe, tu spot no. Una lona pierde color con el sol del verano; un spot en pantalla se ve igual el primer día y el último.'],
"""Se viene el sol fuerte ☀️ y las lonas lo sienten.

Después de un verano en la calle, el cartel impreso pierde color y tu marca se ve gastada.

En una pantalla, tu spot se ve igual el primer día y el último. Escribinos: link en la bio 👆

#publicidadexterior #pantallasled #zonasur #pymes #quilmes"""))

# 7 · Lun 21 · Arranca el verano (1 imagen)
cambios = [('Tu horario','¿Abrís más tarde? ¿Cerrás un día?'),
           ('Tu producto','Lo que se vende con calor, adelante.'),
           ('Tus fotos','Afuera las de invierno.')]
rows = ''.join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:34px;min-width:80px">{i+1:02d}</span><div><div style="font-size:40px;font-weight:700">{t}</div><div class="body" style="font-size:32px;margin-top:4px">{d}</div></div></div>' for i,(t,d) in enumerate(cambios))
posts.append(('2026-12-21','Lunes 21 de diciembre','Arranca el verano',[f'''<div class="slide" style="justify-content:center;gap:40px">
<span class="eyebrow">Hoy arranca el verano</span>
<h1 class="h" style="font-size:96px">¿Tu aviso ya cambió <span class="o">de estación?</span></h1>
<div>{rows}</div>
{foot(1,1)}</div>'''],
['Hoy arranca el verano. ¿Tu aviso ya cambió de estación? Revisá tu horario, el producto que mostrás y las fotos.'],
"""Hoy arranca el verano ☀️ ¿Tu aviso se enteró?

1️⃣ Tu horario: ¿cambia con el calor?
2️⃣ Tu producto: lo que se vende en verano, adelante.
3️⃣ Tus fotos: chau invierno.

Con una pantalla, el cambio de temporada sale sin reimprimir nada 📺

#verano #pymes #comercioslocales #pantallasled #zonasur"""))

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
