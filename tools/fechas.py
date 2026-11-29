# Genera fechas-cursillos.html (página /fechas-cursillos).
# Para actualizar fechas o parroquias: edita la lista PARROQUIAS y ejecuta
#   python3 tools/fechas.py fechas-cursillos.html
import html, sys

MES = 'Noviembre 2026'   # título de la programación que se muestra
PARROQUIAS = [
    # (nombre, sector, foto Wix, [días], horario)
    ('Parroquia Santa Gertrudis', 'Envigado', 'c27dd5_3c50549c7e21422aad3dc07b359c17b8~mv2.png', ['Sábado 28 de noviembre', 'Domingo 29 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia Nuestra Señora de Belén', 'Belén', 'c27dd5_3a2af4a10fcd41b1b34bff16055e5702~mv2.jpg', ['Sábado 14 de noviembre', 'Domingo 15 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia Nuestra Señora de Prado', 'Prado', 'c27dd5_38aa3de080c94e4294fc7456188401fb~mv2.png', ['Sábado 14 de noviembre', 'Sábado 21 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia Nuestra Señora del Carmen', 'San Javier', 'c27dd5_cab809db529f4940b264369bc9c1aba5~mv2.jpg', ['Sábado 21 de noviembre', 'Domingo 22 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia Nuestra Señora de los Dolores', 'Robledo', 'c27dd5_89ec765714ed4891867ae188dcf0ceaf~mv2.jpg', ['Domingo 22 de noviembre', 'Domingo 29 de noviembre'], '7:30 a. m. a 6:00 p. m.'),
    ('Parroquia Nuestra Señora del Sagrado Corazón', 'Buenos Aires', 'c27dd5_825266dbf73442078fd6f3eb43d5b84e~mv2.jpg', ['Domingo 22 de noviembre', 'Domingo 29 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia Divino Maestro', 'Santa Mónica', 'c27dd5_62f96a54751844be877b9aff58e2edd6~mv2.jpg', ['Sábado 28 de noviembre', 'Domingo 29 de noviembre'], '7:30 a. m. a 6:00 p. m.'),
    ('Parroquia Cristo Rey', 'Guayabal', 'c27dd5_ce65f4dae4b8456f90342d69e0daf4c4~mv2.png', ['Sábado 28 de noviembre', 'Domingo 29 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia San Judas Tadeo', 'Castilla', 'c27dd5_b5d888b680aa4be4b4f4c5701e6c8156~mv2.png', ['Sábado 28 de noviembre', 'Domingo 29 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia San Agustín', 'Castilla', 'c27dd5_ca0397ae6b90472fac553efdeb0405df~mv2.png', ['Sábado 28 de noviembre', 'Domingo 29 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia Nuestra Señora del Rosario', 'Bello', 'c27dd5_00ece37e4e6e4f7cb6b874c32326655c~mv2.png', ['Sábado 28 de noviembre', 'Domingo 29 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
    ('Parroquia Santa María de los Dolores', 'El Poblado', 'c27dd5_ef8b0cb1602940abb37fd15e99d6d497~mv2.png', ['Sábado 28 de noviembre', 'Domingo 29 de noviembre'], '7:45 a. m. a 6:00 p. m.'),
]
DOCUMENTOS = [
    'Partidas de bautismo originales de los contrayentes, con una expedición no mayor a tres meses. Si la partida es de otra diócesis, debe estar autenticada por la diócesis respectiva.',
    'Partida de confirmación de los contrayentes, con una expedición no mayor a tres meses (a no ser que en la partida de bautismo aparezca la nota marginal de la confirmación).',
    'Certificado oficial de la catequesis de preparación para el sacramento del matrimonio (en la Arquidiócesis de Medellín este certificado lo expide la Delegación para la Pastoral Familiar al final del curso).',
    'Certificado de soltería del contrayente que no resida en el lugar donde se realiza el expediente matrimonial.',
    'Fotocopia de la cédula o documento de identidad de los contrayentes.',
    'Una foto de cada uno de los contrayentes para el expediente. Si se requiere Nihil Obstat para celebrar el sacramento en otra parroquia, se necesita una foto adicional de cada contrayente.',
]
ESPECIALES = [
    ('Viudez', 'Si uno de los dos contrayentes es viudo, además de lo anterior se debe anexar la partida eclesiástica de defunción del cónyuge anterior. Si no la hay, la partida civil de defunción.'),
    ('Hijos habidos antes del matrimonio', 'Si la pareja tiene hijos habidos entre los dos, se debe presentar la partida de bautismo de los hijos.'),
    ('Nulidad de matrimonio anterior', 'Si hubo declaración de nulidad de matrimonio anterior o dispensa de matrimonio rato no consumado, se debe presentar la constancia del Tribunal Eclesiástico en que se tramitaron dichos procesos.'),
]
WA = 'https://wa.me/573004427428'
LOGO = 'https://static.wixstatic.com/media/c27dd5_adde11f06ec845d092e74f43e8acc02e~mv2.png/v1/crop/x_1700,y_1420,w_3050,h_505/fill/w_600,h_99,al_c,q_95,enc_auto/logo.png'
e = html.escape

def foto(i):
    return f'https://static.wixstatic.com/media/{i}/v1/fill/w_640,h_480,al_c,q_80,enc_auto/parroquia.jpg'

def card(p):
    nombre, sector, img, dias, hora = p
    li = ''.join(f'<li>{e(d)}</li>' for d in dias)
    return f'''      <article class="p" data-n="{e(nombre)} ({e(sector)})">
        <div class="ph"><img src="{foto(img)}" alt="{e(nombre)}, {e(sector)}" loading="lazy"><span class="sec">{e(sector)}</span></div>
        <div class="bd">
          <h3>{e(nombre)}</h3>
          <ul class="dias">{li}</ul>
          <p class="hr">Horario: {e(hora)}</p>
          <p class="md">Modalidad presencial · Es obligatorio asistir los dos días.</p>
          <a class="btn btn-coral ins" href="{WA}" target="_blank" rel="noopener">Quiero inscribirme aquí</a>
        </div>
      </article>'''

cards = '\n'.join(card(p) for p in PARROQUIAS)
docs = '\n'.join(f'        <li>{e(d)}</li>' for d in DOCUMENTOS)
esp = '\n'.join(f'        <li><b>{e(t)}:</b> {e(d)}</li>' for t, d in ESPECIALES)

page = f'''<!doctype html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Fechas del cursillo prematrimonial y parroquias autorizadas en Medellín · tu Matrimonio</title>
<meta name="description" content="Programación del cursillo prematrimonial en Medellín: parroquias autorizadas, fechas, horarios y documentos requeridos para casarte por la Iglesia.">
<meta name="theme-color" content="#ff6161">
<meta name="robots" content="noindex">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M50 86C22 64 8 46 16 27 24 10 44 12 50 30 56 12 76 10 84 27 92 46 78 64 50 86Z' fill='none' stroke='%23ff6161' stroke-width='7' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://static.wixstatic.com">
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Jost:wght@300;400;500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--coral:#ff6161;--coral-d:#ec4b4d;--coral-l:#ffe4e2;--blush:#fff6f4;--taupe:#d4cec5;--taupe-l:#ece8e2;--sand:#f7f4ef;--brown:#533b16;--ink:#3a2a10;--ink-2:#6e5f4c;--muted:#9a8f84;--line:#e8e2d9;--title:'Jost',system-ui,sans-serif;--sans:'Poppins',system-ui,sans-serif;--script:'Dancing Script',cursive;--shadow:0 24px 60px -24px rgba(83,59,22,.28)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{font-family:var(--sans);color:var(--ink);background:var(--sand);line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
img{{display:block;max-width:100%}}
a{{color:inherit;text-decoration:none}}
.wrap{{width:min(1160px,100% - 40px);margin-inline:auto}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:13px 24px;border-radius:999px;font-weight:500;font-size:.9rem;transition:transform .3s,background .3s}}
.btn:hover{{transform:translateY(-2px)}}
.btn-coral{{background:var(--coral);color:#fff;box-shadow:0 14px 30px -10px rgba(255,97,97,.75)}}
.btn-coral:hover{{background:var(--coral-d)}}
.btn-white{{background:#fff;color:var(--coral)}}
.eyebrow{{font-family:var(--title);font-size:.74rem;letter-spacing:.28em;text-transform:uppercase;color:var(--coral)}}
.topbar{{background:var(--taupe);color:var(--brown);font-size:.78rem}}
.topbar .wrap{{display:flex;justify-content:center;align-items:center;height:36px}}
.nav{{background:#fff;border-bottom:1px solid var(--line)}}
.nav .wrap{{display:flex;justify-content:space-between;align-items:center;height:74px;gap:16px}}
.nav .logo img{{height:40px;width:auto}}
.menu{{display:flex;gap:24px;font-family:var(--title);font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;font-weight:500;color:var(--brown)}}
.menu a:hover,.menu a.on{{color:var(--coral)}}
.ok{{display:none;background:var(--coral);color:#fff;text-align:center;padding:14px 20px;font-size:.95rem}}
.ok b{{font-family:var(--script);font-size:1.4rem;font-weight:700;margin-right:6px}}
.ok.show{{display:block}}
.head{{background:linear-gradient(90deg,#e9e6e2,#f6f4f1 55%,#fbfaf8);padding:48px 0 40px;text-align:center}}
.head h1{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.05em;color:var(--brown);font-size:clamp(1.6rem,3.4vw,2.6rem);line-height:1.15;margin-top:10px}}
.head h1 span{{display:block;font-family:var(--script);text-transform:none;letter-spacing:0;color:var(--coral);font-size:1.3em;line-height:1.05}}
.head p{{color:var(--ink-2);max-width:62ch;margin:14px auto 0}}
.head .quote{{font-family:var(--script);color:var(--brown);font-size:1.35rem;margin-top:14px}}
.tag{{display:inline-block;margin-top:18px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:8px 18px;font-size:.82rem;color:var(--ink-2)}}
.tag b{{color:var(--coral)}}
.sec{{padding:44px 0}}
.sec h2{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.1em;color:var(--brown);font-size:1.6rem;text-align:center}}
.sec h2 em{{font-family:var(--script);font-style:normal;text-transform:none;letter-spacing:0;color:var(--coral);font-size:1.25em}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px;margin-top:28px}}
.p{{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;transition:transform .35s,box-shadow .35s}}
.p:hover{{transform:translateY(-5px);box-shadow:var(--shadow)}}
.p .ph{{position:relative;aspect-ratio:4/3;overflow:hidden;background:var(--taupe-l)}}
.p .ph img{{width:100%;height:100%;object-fit:cover}}
.p .sec{{position:absolute;left:12px;top:12px;padding:5px 12px;background:rgba(255,255,255,.92);border-radius:999px;font-family:var(--title);font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;color:var(--brown)}}
.p .bd{{padding:18px 18px 20px;display:flex;flex-direction:column;flex:1}}
.p h3{{font-family:var(--title);font-weight:500;color:var(--brown);font-size:1.08rem;line-height:1.3}}
.dias{{list-style:none;margin:12px 0 8px;display:grid;gap:6px}}
.dias li{{background:var(--blush);border:1px solid #f6dcd8;border-radius:10px;padding:7px 12px;font-size:.88rem;color:var(--ink);font-weight:500}}
.dias li::before{{content:"♡ ";color:var(--coral)}}
.hr{{font-size:.85rem;color:var(--ink-2)}}
.md{{font-size:.78rem;color:var(--muted);margin:2px 0 14px;flex:1}}
.ins{{width:100%}}
.docs{{background:#fff}}
.docs .box{{max-width:860px;margin:26px auto 0}}
.docs ol{{display:grid;gap:10px;padding-left:22px}}
.docs ol li{{padding-left:6px;color:var(--ink);font-size:.95rem}}
.docs ol li::marker{{color:var(--coral);font-weight:600}}
.docs h3{{font-family:var(--title);font-weight:500;color:var(--brown);letter-spacing:.06em;text-transform:uppercase;font-size:1rem;margin:28px 0 12px}}
.docs ul{{list-style:none;display:grid;gap:10px}}
.docs ul li{{background:var(--sand);border:1px solid var(--line);border-radius:12px;padding:12px 16px;font-size:.92rem;color:var(--ink-2)}}
.docs ul li b{{color:var(--brown)}}
.cta{{background:var(--coral);color:#fff;text-align:center;padding:50px 0}}
.cta h2{{font-family:var(--title);font-weight:300;letter-spacing:.08em;text-transform:uppercase;font-size:clamp(1.4rem,3vw,2rem)}}
.cta h2 span{{font-family:var(--script);text-transform:none;letter-spacing:0;font-size:1.3em}}
.cta p{{opacity:.92;margin:8px auto 20px;max-width:56ch}}
footer{{background:var(--taupe);color:var(--brown);padding:28px 0;font-size:.85rem}}
footer .wrap{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center}}
footer img{{height:34px}}
.wa{{position:fixed;right:20px;bottom:20px;z-index:30;width:58px;height:58px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 14px 30px -8px rgba(37,211,102,.7)}}
@media (max-width:900px){{.menu{{display:none}}}}
@media (max-width:520px){{.wrap{{width:calc(100% - 28px)}}.nav .logo img{{height:32px}}}}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.06c-.24.68-1.42 1.3-1.95 1.35-.5.05-.97.23-3.27-.68-2.77-1.09-4.52-3.93-4.66-4.11-.13-.18-1.11-1.48-1.11-2.82 0-1.34.7-2 .95-2.27.25-.27.54-.34.72-.34h.52c.17 0 .39-.06.61.47.24.55.8 1.9.87 2.04.07.14.11.3.02.48-.09.18-.14.3-.27.46-.14.16-.29.36-.41.48-.14.14-.28.29-.12.56.16.27.71 1.17 1.52 1.89 1.05.93 1.93 1.22 2.2 1.36.27.14.43.11.59-.07.16-.18.68-.79.86-1.06.18-.27.36-.23.61-.14.25.09 1.59.75 1.86.89.27.14.45.2.52.32.07.11.07.66-.17 1.34Z"/></symbol></svg>

<div class="topbar"><div class="wrap">Medellín · Informes&nbsp;<a href="{WA}"><b>300 442 74 28</b></a></div></div>
<header class="nav">
  <div class="wrap">
    <a href="/" class="logo"><img src="{LOGO}" alt="tu Matrimonio.com.co" width="242" height="40"></a>
    <nav class="menu" aria-label="Principal">
      <a href="/">Inicio</a>
      <a href="/fechas-cursillos" class="on">Fechas del cursillo</a>
      <a href="/directorio">Directorio</a>
      <a href="/#awards">Wedding Awards</a>
    </nav>
    <a href="/#registro" class="btn btn-coral">Club de Novias</a>
  </div>
</header>

<div class="ok" id="ok"><b>¡Bienvenida al Club de Novias!</b> Ya recibimos tus datos. Aquí tienes las fechas y parroquias autorizadas.</div>

<div class="head">
  <div class="wrap">
    <div class="eyebrow">Cursillo prematrimonial · Medellín y Antioquia</div>
    <h1>Fechas y parroquias <span>autorizadas</span></h1>
    <p>Novia, queremos acompañarte en este camino hacia el altar. Elige la parroquia que prefieras y te enviamos el enlace de inscripción en línea.</p>
    <p class="quote">Una boda se prepara para un día, pero un matrimonio se construye para toda la vida.</p>
    <span class="tag">Programación: <b>{e(MES)}</b> · {len(PARROQUIAS)} parroquias</span>
  </div>
</div>

<section class="sec">
  <div class="wrap">
    <h2>Elige tu <em>parroquia</em></h2>
    <div class="grid">
{cards}
    </div>
  </div>
</section>

<section class="sec docs" id="documentos">
  <div class="wrap">
    <h2>Documentos <em>requeridos</em></h2>
    <div class="box">
      <p style="text-align:center;color:var(--ink-2);margin-bottom:20px">Esta es la documentación que deberás presentar en tu parroquia.</p>
      <ol>
{docs}
      </ol>
      <h3>En casos especiales</h3>
      <ul>
{esp}
      </ul>
    </div>
  </div>
</section>

<section class="cta">
  <div class="wrap">
    <h2>¿Tienes dudas? <span>Te ayudamos</span></h2>
    <p>Escríbenos por WhatsApp y te acompañamos con la inscripción, las fechas y los documentos.</p>
    <a class="btn btn-white" href="{WA}?text=Hola%2C%20tengo%20una%20pregunta%20sobre%20el%20cursillo%20prematrimonial" target="_blank" rel="noopener">Escribir por WhatsApp</a>
  </div>
</section>

<footer>
  <div class="wrap">
    <a href="/"><img src="{LOGO}" alt="tu Matrimonio.com.co" loading="lazy"></a>
    <span>Medellín · <a href="tel:+573004427428">300 442 74 28</a> · <a href="mailto:tumatrimonio@gmail.com">tumatrimonio@gmail.com</a></span>
    <a href="/directorio">Ver directorio de empresas →</a>
  </div>
</footer>

<a class="wa" href="{WA}?text=Hola%2C%20quiero%20informaci%C3%B3n%20del%20cursillo%20prematrimonial" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><svg style="width:30px;height:30px"><use href="#i-wa"/></svg></a>

<script>
(function(){{
  var WA='573004427428';
  if(/registro=ok/.test(location.search))document.getElementById('ok').classList.add('show');
  document.querySelectorAll('.p').forEach(function(c){{
    c.querySelector('.ins').href='https://wa.me/573217396623?text='+encodeURIComponent('Hola, quiero inscribirme al cursillo prematrimonial en la '+c.dataset.n+'. ¿Me envían el enlace de inscripción?');
  }});
}})();
</script>
</body>
</html>
'''
open(sys.argv[1], 'w').write(page)
print(len(PARROQUIAS), len(page))
