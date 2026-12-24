# Genera bizcochos.html (página /bizcochos).
# Para agregar una repostería: añade un diccionario a REPOSTERIAS y ejecuta
#   python3 tools/bizcochos.py bizcochos.html
# Campos: nombre, zona, estilos (lista), desde (texto, ej. "$450.000"), descripcion,
#   portada (URL de foto), fotos (lista de 3 URLs, opcional), instagram (URL), whatsapp (ej. "573001234567"),
#   destacado (True/False, opcional: aparece primero con sello "Wedding Awards")
import html, sys

REPOSTERIAS = [
    # Ejemplo (borra el # para usarlo):
    # {'nombre': 'Nombre de la repostería', 'zona': 'Medellín', 'estilos': ['Clásico', 'Floral'],
    #  'desde': '$450.000', 'descripcion': 'Bizcochos de bodas hechos a mano, con prueba de sabores.',
    #  'portada': 'https://...', 'fotos': ['https://...', 'https://...', 'https://...'],
    #  'instagram': 'https://instagram.com/usuario', 'whatsapp': '573001234567', 'destacado': True},
]
ESTILOS = ['Clásico', 'Floral', 'Naked cake', 'Moderno', 'De exhibición', 'Mesa dulce']
ESPACIOS_LIBRES = 3   # tarjetas "Tu repostería aquí" que se muestran al final

WA_TM = '573217396623'
LOGO = 'https://static.wixstatic.com/media/c27dd5_adde11f06ec845d092e74f43e8acc02e~mv2.png/v1/crop/x_1700,y_1420,w_3050,h_505/fill/w_600,h_99,al_c,q_95,enc_auto/logo.png'
def WX(i, w, h):
    return f'https://static.wixstatic.com/media/{i}/v1/fill/w_{w},h_{h},al_c,q_80,enc_auto/f.jpg'
HERO = WX('nsplsh_66584175434d4559475934~mv2.jpg', 1000, 1100)
GALERIA = [  # fotos de bizcochos de la marca
    (WX('nsplsh_66584175434d4559475934~mv2.jpg', 600, 700), 'Bizcocho de bodas con flores'),
    (WX('c27dd5_a9cd6a7672ac410b80c276320cafb908~mv2.png', 600, 700), 'Mesa de bizcochos de boda'),
    (WX('c27dd5_d753513ca1c849a890b68be6f4913240~mv2.png', 600, 700), 'Bizcocho de boda en la playa'),
]
e = html.escape

def wa(num, txt):
    from urllib.parse import quote
    return f'https://wa.me/{num}?text={quote(txt)}'

def card(f):
    est = ''.join(f'<span>{e(x)}</span>' for x in f.get('estilos', []))
    fotos = ''.join(f'<img src="{e(u)}" alt="" loading="lazy">' for u in f.get('fotos', [])[:3])
    badge = '<span class="aw">Wedding Awards</span>' if f.get('destacado') else ''
    num = f.get('whatsapp') or WA_TM
    ig = f'<a class="btn btn-line" href="{e(f["instagram"])}" target="_blank" rel="noopener">Ver portafolio</a>' if f.get('instagram') else ''
    return f'''      <article class="f" data-est="{e('|'.join(f.get('estilos', [])))}" data-zona="{e(f.get('zona',''))}">
        <div class="cov"><img src="{e(f['portada'])}" alt="{e(f['nombre'])}" loading="lazy">{badge}</div>
        <div class="bd">
          <h3>{e(f['nombre'])}</h3>
          <p class="zn">{e(f.get('zona',''))}</p>
          <div class="est">{est}</div>
          <p class="ds">{e(f.get('descripcion',''))}</p>
          {f'<div class="mini">{fotos}</div>' if fotos else ''}
          <p class="pr">{'Desde <b>'+e(f['desde'])+'</b>' if f.get('desde') else ''}</p>
          <div class="acts">{ig}<a class="btn btn-coral" href="{wa(num, 'Hola, vi tu perfil en tu Matrimonio y quiero cotizar el bizcocho de mi boda.')}" target="_blank" rel="noopener">Cotizar</a></div>
        </div>
      </article>'''

def libre():
    return f'''      <article class="f libre">
        <div class="cov"><div class="ph"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"><path d="M5 20h14M6 20v-5h12v5M8 15v-4h8v4M10 11V8h4v3"/><path d="M12 8V5.5"/><path d="M12 5.5c-.8-.6-.8-1.6 0-2.5.8.9.8 1.9 0 2.5Z"/></svg></div></div>
        <div class="bd">
          <h3>Tu repostería aquí</h3>
          <p class="ds">¿Haces bizcochos de boda? Muestra tu trabajo a las novias que se están casando en Medellín.</p>
          <div class="acts"><a class="btn btn-coral" href="{wa(WA_TM, 'Hola, tengo una repostería de bizcochos de boda y quiero aparecer en tu Matrimonio.')}" target="_blank" rel="noopener">Quiero aparecer</a></div>
        </div>
      </article>'''

ords = sorted(REPOSTERIAS, key=lambda f: not f.get('destacado'))
cards = '\n'.join([card(f) for f in ords] + [libre() for _ in range(ESPACIOS_LIBRES)])
chips = '<button class="on" data-f="">Todos</button>' + ''.join(f'<button data-f="{e(x)}">{e(x)}</button>' for x in ESTILOS)
n = len(REPOSTERIAS)
TIPS = [
    ('Haz la prueba de sabores', 'Pide probar antes de decidir: bizcocho negro, de frutas, de vainilla o de chocolate, y sus rellenos.'),
    ('Calcula las porciones', 'Cuenta a tus invitados y suma un 10 %. Pregunta cuántas porciones da cada piso.'),
    ('Exhibición o real', 'Puedes alquilar un bizcocho de exhibición para la foto y servir porciones de cocina: ahorras sin perder el efecto.'),
    ('Pregunta por el montaje', 'Transporte, hora de entrega, base, decoración con flores y quién lo arma en el salón.'),
    ('Reserva con tiempo', 'Separa tu repostería de 3 a 6 meses antes, sobre todo si te casas en diciembre o en temporada.'),
]
tips = '\n'.join(f'      <div class="tip"><b>{i+1}</b><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(TIPS))
galeria = '\n'.join(f'      <img src="{e(u)}" alt="{e(a)}" loading="lazy">' for u, a in GALERIA)

page = f'''<!doctype html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bizcochos de boda en Medellín · Recomendados por tu Matrimonio</title>
<meta name="description" content="Bizcochos de boda en Medellín: reposterías recomendadas, estilos, precios, tips para elegir y cheque regalo de $150.000 en el alquiler del bizcocho de exhibición.">
<meta name="theme-color" content="#ff6161">
<link rel="canonical" href="https://www.tumatrimonio.com.co/bizcochos">
<meta property="og:title" content="Bizcochos de boda en Medellín · tu Matrimonio">
<meta property="og:image" content="{HERO}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M50 86C22 64 8 46 16 27 24 10 44 12 50 30 56 12 76 10 84 27 92 46 78 64 50 86Z' fill='none' stroke='%23ff6161' stroke-width='7' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Jost:wght@300;400;500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--coral:#ff6161;--coral-d:#ec4b4d;--coral-l:#ffe4e2;--blush:#fff6f4;--taupe:#d4cec5;--taupe-l:#ece8e2;--sand:#f7f4ef;--brown:#533b16;--ink:#3a2a10;--ink-2:#6e5f4c;--muted:#9a8f84;--line:#e8e2d9;--title:'Jost',system-ui,sans-serif;--sans:'Poppins',system-ui,sans-serif;--script:'Dancing Script',cursive;--shadow:0 24px 60px -24px rgba(83,59,22,.28)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:var(--sans);color:var(--ink);background:var(--sand);line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
img{{display:block;max-width:100%}}
a{{color:inherit;text-decoration:none}}
button{{font:inherit;cursor:pointer}}
.wrap{{width:min(1160px,100% - 40px);margin-inline:auto}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:12px 20px;border-radius:999px;font-weight:500;font-size:.86rem;border:0;transition:transform .3s,background .3s,color .3s}}
.btn:hover{{transform:translateY(-2px)}}
.btn-coral{{background:var(--coral);color:#fff;box-shadow:0 14px 30px -12px rgba(255,97,97,.75)}}
.btn-coral:hover{{background:var(--coral-d)}}
.btn-line{{border:1px solid var(--brown);color:var(--brown);background:transparent}}
.btn-line:hover{{background:var(--brown);color:#fff}}
.btn-white{{background:#fff;color:var(--coral)}}
.eyebrow{{font-family:var(--title);font-size:.74rem;letter-spacing:.28em;text-transform:uppercase;color:var(--coral)}}
.topbar{{background:var(--taupe);color:var(--brown);font-size:.78rem}}
.topbar .wrap{{display:flex;justify-content:center;align-items:center;height:36px}}
.nav{{background:#fff;border-bottom:1px solid var(--line)}}
.nav .wrap{{display:flex;justify-content:space-between;align-items:center;height:74px;gap:16px}}
.nav .logo img{{height:40px;width:auto}}
.menu{{display:flex;gap:24px;font-family:var(--title);font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;font-weight:500;color:var(--brown)}}
.menu a:hover,.menu a.on{{color:var(--coral)}}
.hero{{position:relative;background:linear-gradient(90deg,#e9e6e2,#f6f4f1 55%,#fbfaf8);overflow:hidden}}
.hero>img{{position:absolute;inset:0 auto 0 0;width:50%;height:100%;object-fit:cover;object-position:40% 30%;-webkit-mask-image:linear-gradient(90deg,#000 60%,transparent);mask-image:linear-gradient(90deg,#000 60%,transparent)}}
.hero .wrap{{position:relative;display:flex;justify-content:flex-end;padding:70px 0}}
.hero .cp{{width:min(520px,52%)}}
.hero h1{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.05em;color:var(--brown);font-size:clamp(1.8rem,3.6vw,2.8rem);line-height:1.1;margin-top:10px}}
.hero h1 span{{display:block;font-family:var(--script);text-transform:none;letter-spacing:0;color:var(--coral);font-size:1.35em;line-height:1.05}}
.hero p{{color:var(--ink-2);margin:14px 0 22px}}
.hero .acts{{display:flex;gap:10px;flex-wrap:wrap}}
.bar{{position:sticky;top:0;z-index:20;background:rgba(247,244,239,.95);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);padding:12px 0}}
.bar .wrap{{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;align-items:center}}
.bar button{{border:1px solid var(--line);background:#fff;border-radius:999px;padding:7px 15px;font-size:.8rem;color:var(--ink-2);transition:.25s}}
.bar button:hover{{border-color:var(--coral);color:var(--coral)}}
.bar button.on{{background:var(--coral);border-color:var(--coral);color:#fff}}
.sec{{padding:44px 0}}
.sec>.wrap>h2{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.1em;color:var(--brown);font-size:1.6rem;text-align:center}}
.sec>.wrap>h2 em{{font-family:var(--script);font-style:normal;text-transform:none;letter-spacing:0;color:var(--coral);font-size:1.25em}}
.cnt{{text-align:center;color:var(--muted);font-size:.85rem;margin-top:6px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;margin-top:28px}}
.f{{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column;transition:transform .35s,box-shadow .35s}}
.f:hover{{transform:translateY(-5px);box-shadow:var(--shadow)}}
.f .cov{{position:relative;aspect-ratio:3/2;background:var(--taupe-l);overflow:hidden}}
.f .cov img{{width:100%;height:100%;object-fit:cover}}
.f .aw{{position:absolute;left:12px;top:12px;background:#fff;color:var(--coral);font-family:var(--title);font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;padding:5px 12px;border-radius:999px}}
.f .bd{{padding:18px 20px 20px;display:flex;flex-direction:column;flex:1}}
.f h3{{font-family:var(--title);font-weight:500;color:var(--brown);font-size:1.2rem}}
.f .zn{{color:var(--muted);font-size:.82rem}}
.f .est{{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}}
.f .est span{{background:var(--blush);border:1px solid #f6dcd8;color:var(--ink-2);border-radius:999px;padding:3px 10px;font-size:.74rem}}
.f .ds{{color:var(--ink-2);font-size:.9rem;flex:1}}
.f .mini{{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:12px}}
.f .mini img{{aspect-ratio:1;object-fit:cover;border-radius:8px}}
.f .pr{{margin:12px 0 0;font-size:.88rem;color:var(--ink-2)}}
.f .pr b{{color:var(--coral)}}
.f .acts{{display:flex;gap:8px;margin-top:14px}}
.f .acts .btn{{flex:1}}
.f.libre{{border-style:dashed;background:var(--blush)}}
.f.libre .ph{{width:100%;height:100%;display:grid;place-items:center;color:var(--coral);background:linear-gradient(135deg,#fff6f4,#ece8e2)}}
.f.libre .ph svg{{width:64px;height:64px;opacity:.8}}
.f.hide{{display:none}}
.gal{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:26px}}
.gal img{{width:100%;aspect-ratio:6/7;object-fit:cover;border-radius:18px}}
.cheq{{background:var(--blush)}}
.cheq .wrap{{display:flex;align-items:center;justify-content:center;gap:40px;flex-wrap:wrap}}
.boleto{{position:relative;background:#fff;border:2px dashed var(--coral);border-radius:22px;padding:26px 34px;text-align:center;min-width:280px;box-shadow:var(--shadow)}}
.boleto .tag{{font-family:var(--title);font-size:.72rem;letter-spacing:.24em;text-transform:uppercase;color:var(--muted)}}
.boleto .val{{font-family:var(--title);font-weight:300;color:var(--coral);font-size:3rem;line-height:1.1}}
.boleto .val small{{font-size:.5em;vertical-align:top}}
.boleto h3{{font-family:var(--title);font-weight:500;color:var(--brown);font-size:1rem}}
.cheq .cp{{max-width:440px}}
.cheq .cp h2{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.08em;color:var(--brown);font-size:1.5rem}}
.cheq .cp h2 em{{font-family:var(--script);font-style:normal;text-transform:none;letter-spacing:0;color:var(--coral);font-size:1.25em}}
.cheq .cp p{{color:var(--ink-2);margin:10px 0 18px}}
.tips{{background:#fff}}
.tgrid{{display:grid;grid-template-columns:repeat(5,1fr);gap:16px;margin-top:28px}}
.tip{{background:var(--sand);border:1px solid var(--line);border-radius:16px;padding:20px}}
.tip b{{width:34px;height:34px;border-radius:50%;background:var(--coral);color:#fff;display:grid;place-items:center;font-weight:600;margin-bottom:10px}}
.tip h3{{font-family:var(--title);font-weight:500;color:var(--brown);font-size:1rem;margin-bottom:4px}}
.tip p{{color:var(--ink-2);font-size:.86rem}}
.join{{background:var(--coral);color:#fff;text-align:center;padding:52px 0}}
.join h2{{font-family:var(--title);font-weight:300;letter-spacing:.08em;text-transform:uppercase;font-size:clamp(1.4rem,3vw,2rem)}}
.join h2 span{{font-family:var(--script);text-transform:none;letter-spacing:0;font-size:1.3em}}
.join p{{opacity:.92;margin:8px auto 20px;max-width:58ch}}
footer{{background:var(--taupe);color:var(--brown);padding:28px 0;font-size:.85rem}}
footer .wrap{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center}}
footer img{{height:34px}}
.wa{{position:fixed;right:20px;bottom:20px;z-index:30;width:58px;height:58px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 14px 30px -8px rgba(37,211,102,.7)}}
@media (max-width:1000px){{.tgrid{{grid-template-columns:1fr 1fr}}}}
@media (max-width:900px){{.menu{{display:none}}.hero>img{{position:relative;width:100%;height:70vw;max-height:420px;-webkit-mask-image:none;mask-image:none}}.hero .wrap{{padding:24px 0 40px}}.hero .cp{{width:100%}}}}
@media (max-width:520px){{.gal{{grid-template-columns:1fr 1fr}}.gal img:last-child{{display:none}}.boleto{{min-width:0;width:100%}}.wrap{{width:calc(100% - 28px)}}.tgrid{{grid-template-columns:1fr}}.nav .logo img{{height:32px}}.bar .wrap{{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start}}.bar button{{white-space:nowrap}}}}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.06c-.24.68-1.42 1.3-1.95 1.35-.5.05-.97.23-3.27-.68-2.77-1.09-4.52-3.93-4.66-4.11-.13-.18-1.11-1.48-1.11-2.82 0-1.34.7-2 .95-2.27.25-.27.54-.34.72-.34h.52c.17 0 .39-.06.61.47.24.55.8 1.9.87 2.04.07.14.11.3.02.48-.09.18-.14.3-.27.46-.14.16-.29.36-.41.48-.14.14-.28.29-.12.56.16.27.71 1.17 1.52 1.89 1.05.93 1.93 1.22 2.2 1.36.27.14.43.11.59-.07.16-.18.68-.79.86-1.06.18-.27.36-.23.61-.14.25.09 1.59.75 1.86.89.27.14.45.2.52.32.07.11.07.66-.17 1.34Z"/></symbol></svg>

<div class="topbar"><div class="wrap">Medellín · Informes&nbsp;<a href="https://wa.me/{WA_TM}"><b>321 739 6623</b></a></div></div>
<header class="nav">
  <div class="wrap">
    <a href="/" class="logo"><img src="{LOGO}" alt="tu Matrimonio.com.co" width="242" height="40"></a>
    <nav class="menu" aria-label="Principal">
      <a href="/">Inicio</a>
      <a href="/directorio">Directorio</a>
      <a href="/bizcochos" class="on">Bizcochos</a>
      <a href="/fechas-cursillos">Fechas del cursillo</a>
    </nav>
    <a href="/#registro" class="btn btn-coral">Club de Novias</a>
  </div>
</header>

<section class="hero">
  <img src="{HERO}" alt="Bizcocho de bodas con flores" fetchpriority="high">
  <div class="wrap">
    <div class="cp">
      <div class="eyebrow">Directorio · Repostería de bodas</div>
      <h1>Bizcochos de boda <span>en Medellín</span></h1>
      <p>El bizcocho es el dulce protagonista de tu celebración. Conoce las reposterías que recomendamos, inspírate y cotiza directo por WhatsApp.</p>
      <div class="acts"><a href="#reposterias" class="btn btn-coral">Ver reposterías</a><a href="#cheque" class="btn btn-line">Mi cheque de $150.000</a></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2>Ideas que <em>enamoran</em></h2>
    <div class="gal">
{galeria}
    </div>
  </div>
</section>

<section class="sec cheq" id="cheque">
  <div class="wrap">
    <div class="boleto"><div class="tag">Cheque regalo · Repostería</div><div class="val"><small>$</small>150.000</div><h3>Alquiler del bizcocho de exhibición</h3></div>
    <div class="cp">
      <h2>Tu cheque <em>regalo</em></h2>
      <p>Por ser parte del Club de Novias de tu Matrimonio, recibes $150.000 para el alquiler del bizcocho de exhibición de tu boda.</p>
      <a class="btn btn-coral" href="{wa(WA_TM, 'Hola, quiero mi cheque regalo de $150.000 para el alquiler del bizcocho de exhibición.')}" target="_blank" rel="noopener">Quiero mi cheque</a>
    </div>
  </div>
</section>

<div class="bar"><div class="wrap">{chips}</div></div>

<section class="sec" id="reposterias">
  <div class="wrap">
    <h2>Reposterías <em>recomendadas</em></h2>
    <p class="cnt" id="cnt">{(str(n) + (' repostería' if n == 1 else ' reposterías')) if n else 'Muy pronto: estamos seleccionando las mejores reposterías de Medellín.'}</p>
    <div class="grid" id="grid">
{cards}
    </div>
  </div>
</section>

<section class="sec tips" id="consejos">
  <div class="wrap">
    <h2>Cómo elegir tu <em>bizcocho</em></h2>
    <div class="tgrid">
{tips}
    </div>
  </div>
</section>

<section class="join">
  <div class="wrap">
    <h2>¿Haces bizcochos de boda? <span>Únete</span></h2>
    <p>Aparece en tu Matrimonio, llega a las parejas que se casan en Medellín y participa en los Wedding Awards.</p>
    <a class="btn btn-white" href="{wa(WA_TM, 'Hola, tengo una repostería de bizcochos de boda y quiero aparecer en tu Matrimonio.')}" target="_blank" rel="noopener">Quiero aparecer</a>
  </div>
</section>

<footer>
  <div class="wrap">
    <a href="/"><img src="{LOGO}" alt="tu Matrimonio.com.co" loading="lazy"></a>
    <span>Medellín · <a href="tel:+573217396623">321 739 6623</a> · <a href="mailto:tumatrimonio@gmail.com">tumatrimonio@gmail.com</a></span>
    <a href="/directorio">← Volver al directorio</a>
  </div>
</footer>

<a class="wa" href="{wa(WA_TM, 'Hola, busco bizcocho para mi boda.')}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><svg style="width:30px;height:30px"><use href="#i-wa"/></svg></a>

<script>
(function(){{
  var bs=document.querySelectorAll('.bar button'),cnt=document.getElementById('cnt');
  bs.forEach(function(b){{b.addEventListener('click',function(){{
    bs.forEach(function(x){{x.classList.toggle('on',x===b)}});
    var f=b.dataset.f,n=0;
    document.querySelectorAll('.f:not(.libre)').forEach(function(c){{var ok=!f||c.dataset.est.split('|').indexOf(f)>-1;c.classList.toggle('hide',!ok);if(ok)n++}});
    cnt.textContent=n+(n===1?' repostería':' reposterías');
    document.getElementById('reposterias').scrollIntoView({{behavior:'smooth'}});
  }})}});
}})();
</script>
</body>
</html>
'''
open(sys.argv[1], 'w').write(page)
print(n, len(page))
