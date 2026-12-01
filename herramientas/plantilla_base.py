import asyncio, pathlib
from playwright.async_api import async_playwright

OUT = pathlib.Path('/home/claude/ig/out'); OUT.mkdir(parents=True, exist_ok=True)
FONT = pathlib.Path.home() / '.fonts' / 'Archivo.ttf'

VISOR = ('<svg viewBox="0 0 120 120" width="{s}" height="{s}"><path d="M8 38 V14 a6 6 0 0 1 6 -6 H38 M82 8 H106 a6 6 0 0 1 6 6 V38 '
         'M112 82 V106 a6 6 0 0 1 -6 6 H82 M38 112 H14 a6 6 0 0 1 -6 -6 V82" fill="none" stroke="{c}" stroke-width="11" '
         'stroke-linecap="round"/><circle cx="60" cy="60" r="16" fill="#FF5B1F"/></svg>')

BASE_CSS = f"""
@font-face {{ font-family: 'Archivo'; src: url('file://{FONT}'); font-weight: 100 900; font-stretch: 62% 125%; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1350px; background: #0D0D0F; color: #F4F1EC; font-family: Inter, sans-serif; }}
.slide {{ width: 1080px; height: 1350px; padding: 96px 88px; display: flex; flex-direction: column; position: relative; overflow: hidden; }}
.h {{ font-family: Archivo; font-weight: 900; font-stretch: 125%; text-transform: uppercase; line-height: 1.0; letter-spacing: -0.5px; }}
.eyebrow {{ font-size: 28px; font-weight: 700; letter-spacing: 4px; text-transform: uppercase; color: #FF5B1F; }}
.o {{ color: #FF5B1F; }}
.body {{ font-size: 40px; line-height: 1.4; color: #CFC9C1; font-weight: 500; }}
.foot {{ position: absolute; left: 88px; right: 88px; bottom: 72px; display: flex; justify-content: space-between; align-items: center; font-size: 26px; color: #8E8780; font-weight: 600; }}
.brand {{ display: flex; align-items: center; gap: 16px; }}
.brand b {{ font-family: Archivo; font-weight: 900; font-stretch: 125%; font-size: 30px; color: #F4F1EC; letter-spacing: 1px; }}
.num {{ font-family: Archivo; font-weight: 900; font-stretch: 125%; color: #FF5B1F; }}
.card {{ background: #161517; border: 2px solid #2A2826; border-radius: 28px; padding: 44px 48px; }}
"""

def foot(i, n, swipe=False):
    right = 'Deslizá →' if swipe else f'{i} / {n}'
    return (f'<div class="foot"><div class="brand">{VISOR.format(s=44, c="#F4F1EC")}<b>PULSO</b></div>'
            f'<span>{right}</span></div>')

def page(inner):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body>{inner}</body></html>'

# ---------- POST 1: Qué es PULSO ----------
p1 = []
p1.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Nuevo en zona sur</span>
<h1 class="h" style="font-size:118px">Tu marca, en pantallas <span class="o">LED.</span></h1>
<p class="body" style="font-size:46px;max-width:820px">Y el spot animado lo hacemos nosotros.</p>
{foot(1,4,True)}</div>''')
steps = [('01','Elegís la pantalla','Puntos con mucho movimiento de zona sur.'),
         ('02','Nos pasás tu material','Logo, fotos y lo que querés contar.'),
         ('03','Hacemos tu spot','Lo editamos y animamos. Vos lo aprobás.'),
         ('04','Salís al aire','Tu marca en la calle, todos los días.')]
rows = ''.join(f'<div style="display:flex;gap:36px;align-items:flex-start;padding:30px 0;border-top:2px solid #2A2826"><span class="num" style="font-size:52px;min-width:110px">{n}</span><div><div style="font-size:42px;font-weight:700;color:#F4F1EC">{t}</div><div class="body" style="font-size:34px;margin-top:6px">{d}</div></div></div>' for n,t,d in steps)
p1.append(f'''<div class="slide" style="gap:40px">
<span class="eyebrow">Cómo funciona</span>
<h2 class="h" style="font-size:72px">Al aire en<br>4 pasos.</h2>
<div>{rows}</div>{foot(2,4)}</div>''')
p1.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Nosotros hacemos el spot</span>
<h2 class="h" style="font-size:84px">Detrás de PULSO hay un <span class="o">editor de video.</span></h2>
<p class="body">Cada spot lo edita y anima alguien que vive de esto. Pensado para la calle: se lee de lejos, se entiende sin sonido y en 15 segundos tu marca queda clara.</p>
{foot(3,4)}</div>''')
p1.append(f'''<div class="slide" style="justify-content:center;align-items:center;text-align:center;gap:52px">
{VISOR.format(s=200, c="#F4F1EC")}
<h2 class="h" style="font-size:80px">Reservá<br>tu lugar.</h2>
<p class="body" style="max-width:780px">Escribinos por WhatsApp.<br>El link está en la bio.</p>
<p style="font-size:30px;color:#8E8780;font-weight:600">Que tu marca se sienta en la ciudad.</p>
{foot(4,4)}</div>''')

# ---------- POST 2: 3 errores ----------
p2 = []
p2.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<span class="eyebrow">Para tu próximo aviso</span>
<h1 class="h" style="font-size:104px"><span class="o">3 errores</span> que hacen que nadie lea tu aviso.</h1>
{foot(1,5,True)}</div>''')
errs = [('Error 01','Querer decir todo.','En la calle te miran unos segundos. Una sola idea por aviso y pocas palabras: lo que no se lee de un vistazo, no se lee.',
         '<div class="card" style="display:flex;flex-direction:column;gap:18px"><div style="font-size:26px;color:#8E8780;line-height:1.3;text-decoration:line-through">Somos una empresa familiar con 20 años de trayectoria, envíos a todo el país, cuotas sin interés, atención personalizada y los mejores precios del mercado</div><div class="h" style="font-size:52px">20 % off <span class="o">este finde</span></div></div>'),
        ('Error 02','Letra chica y colores que se pierden.','Texto grande y mucho contraste: claro sobre oscuro, o al revés. Si lo tenés que forzar para leerlo en tu celular, en la calle no existe.',
         '<div style="display:flex;gap:24px"><div class="card" style="flex:1;background:#5E5A57;border:none;display:flex;align-items:center;justify-content:center;height:220px"><span style="font-size:24px;color:#7A7571">Promo de verano</span></div><div class="card" style="flex:1;background:#FF5B1F;border:none;display:flex;align-items:center;justify-content:center;height:220px"><span class="h" style="font-size:46px;color:#0D0D0F">Promo<br>de verano</span></div></div>'),
        ('Error 03','No decir qué hacer después.','Cerrá siempre con una acción concreta: una dirección, un WhatsApp o una oferta con fecha. Si no, te ven y siguen de largo.',
         '<div class="card" style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:34px;font-weight:700">Av. San Martín 450</span><span class="o" style="font-size:34px;font-weight:700">Hasta el domingo</span></div>')]
for k,(e,t,d,vis) in enumerate(errs):
    p2.append(f'''<div class="slide" style="gap:44px">
<span class="eyebrow">{e}</span>
<h2 class="h" style="font-size:78px">{t}</h2>
<p class="body">{d}</p>
<div style="margin-top:12px">{vis}</div>
{foot(k+2,5)}</div>''')
p2.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:80px">¿Tu aviso tiene alguno de estos errores?</h2>
<p class="body" style="font-size:44px">En PULSO el spot animado viene incluido. Lo pensamos para la calle, para que tu marca se lea y se recuerde.</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Escribinos: link en la bio.</p>
{foot(5,5)}</div>''')

# ---------- POST 3: Cartel vs pantalla ----------
p3 = []
p3.append(f'''<div class="slide" style="justify-content:center;gap:56px">
<h1 class="h" style="font-size:100px">Un cartel se mira una vez.</h1>
<h1 class="h o" style="font-size:100px">Una pantalla se mira siempre.</h1>
{foot(1,3,True)}</div>''')
cmp = [('Movimiento','Imagen fija','Spot animado'),('Cambiar el aviso','Reimprimir y volver a colocar','A distancia, en el día'),
       ('De noche','Depende de la luz','Pantalla encendida'),('Diseño','Lo resolvés aparte','Spot incluido'),('Cuánto pagás','Impresión + colocación + alquiler','Un precio por mes')]
crow = ''.join(f'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;padding:26px 0;border-top:2px solid #2A2826;font-size:30px;align-items:center"><span style="font-weight:700">{a}</span><span style="color:#8E8780">{b}</span><span style="color:#F4F1EC;font-weight:600">{c}</span></div>' for a,b,c in cmp)
p3.append(f'''<div class="slide" style="gap:36px">
<span class="eyebrow">Cara a cara</span>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;font-size:28px;font-weight:700;margin-top:8px"><span></span><span style="color:#8E8780">Cartel de lona</span><span class="h o" style="font-size:30px">PULSO</span></div>
<div>{crow}</div>{foot(2,3)}</div>''')
p3.append(f'''<div class="slide" style="justify-content:center;gap:48px">
<h2 class="h" style="font-size:84px">Pasate a la pantalla.</h2>
<p class="body" style="font-size:44px">Pantallas LED en zona sur, con tu spot animado incluido. Lugares limitados.</p>
<p style="font-size:36px;font-weight:700;color:#FF5B1F">Reservá tu lugar: link en la bio.</p>
{foot(3,3)}</div>''')

# ---------- Highlight covers (1080x1920) ----------
ICONS = {
 'como_funciona': '<path d="M9 7l8 5-8 5z" fill="#FF5B1F" stroke="none"/><circle cx="12" cy="12" r="10"/>',
 'clientes': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.6 2.7-6 6-6s6 2.4 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M16 14.2c3 .2 5 2.4 5 5.8"/>',
 'ejemplos': None,
 'precios': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.6" fill="#FF5B1F"/>',
}
covers = {}
for k,v in ICONS.items():
    icon = VISOR.format(s=300, c="#FF5B1F") if v is None else f'<svg viewBox="0 0 24 24" width="300" height="300" fill="none" stroke="#FF5B1F" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{v}</svg>'
    covers[k] = f'<div style="width:1080px;height:1920px;background:#0D0D0F;display:flex;align-items:center;justify-content:center"><div style="width:620px;height:620px;border-radius:50%;background:#161517;border:4px solid #2A2826;display:flex;align-items:center;justify-content:center">{icon}</div></div>'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width':1080,'height':1350})
        for name, slides in (('post1_que_es_pulso',p1),('post2_3_errores',p2),('post3_cartel_vs_pantalla',p3)):
            for i,s in enumerate(slides,1):
                await pg.set_content(page(s)); await pg.wait_for_timeout(250)
                await pg.screenshot(path=str(OUT/f'{name}_{i}.png'))
        await pg.set_viewport_size({'width':1080,'height':1920})
        for k,h in covers.items():
            await pg.set_content(page(h).replace('height: 1350px','height: 1920px')); await pg.wait_for_timeout(150)
            await pg.screenshot(path=str(OUT/f'destacada_{k}.png'))
        await b.close()
asyncio.run(main())
