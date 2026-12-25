# Genera novias-shop.html (página /novias-shop): tienda de productos para novias.
# No hay pasarela de pago: la novia arma su pedido en el carrito y lo envía por WhatsApp al 321 739 6623.
# Para agregar o cambiar productos: edita la lista PRODUCTOS y ejecuta
#   python3 tools/shop.py novias-shop.html
# Campos: id (único, sin espacios), nombre, categoria (una de CATEGORIAS), precio (número en pesos, o 0 = "Consultar precio"),
#   descripcion, foto (URL, opcional: sin foto sale un ícono), nuevo (True/False, opcional)
import html, json, sys

def WX(i, w=600, h=600):
    return f'https://static.wixstatic.com/media/{i}/v1/fill/w_{w},h_{h},al_c,q_80,enc_auto/p.jpg'

CATEGORIAS = ['Accesorios de novia', 'Ceremonia', 'Brindis y fiesta', 'Recordatorios', 'Papelería']
PRODUCTOS = [
    {'id': 'tiara-murano', 'nombre': 'Tiara de cristal de Murano', 'categoria': 'Accesorios de novia', 'precio': 0,
     'descripcion': 'Tiara de cristales de Murano en hilo dorado.', 'nuevo': True},
    {'id': 'velo', 'nombre': 'Velo de novia', 'categoria': 'Accesorios de novia', 'precio': 0,
     'descripcion': 'Velo en tul con borde fino, largo a elección.'},
    {'id': 'liga', 'nombre': 'Liga de novia', 'categoria': 'Accesorios de novia', 'precio': 0,
     'descripcion': 'Liga en encaje con detalle en satín.'},
    {'id': 'ramo', 'nombre': 'Ramo de novia', 'categoria': 'Accesorios de novia', 'precio': 0,
     'descripcion': 'Ramo de flores naturales al gusto de la novia.', 'foto': WX('c27dd5_7d8bb918c6e44fc0a9342774b46e130c~mv2.jpg')},
    {'id': 'cojin-anillos', 'nombre': 'Cojín para los anillos', 'categoria': 'Ceremonia', 'precio': 0,
     'descripcion': 'Cojín en satín y encaje para llevar los anillos al altar.', 'foto': WX('c27dd5_4fda063cae1a4315815bd9af4793473c~mv2.jpg')},
    {'id': 'arras', 'nombre': 'Arras matrimoniales', 'categoria': 'Ceremonia', 'precio': 0,
     'descripcion': '13 monedas con su cofre, para la ceremonia en la iglesia.'},
    {'id': 'lazo', 'nombre': 'Lazo de ceremonia', 'categoria': 'Ceremonia', 'precio': 0,
     'descripcion': 'Lazo matrimonial para la bendición de los novios.'},
    {'id': 'mariposas', 'nombre': 'Mariposas para la salida', 'categoria': 'Ceremonia', 'precio': 0,
     'descripcion': 'Mariposas para la salida de la iglesia.'},
    {'id': 'copas', 'nombre': 'Copas de brindis', 'categoria': 'Brindis y fiesta', 'precio': 0,
     'descripcion': 'Par de copas para el brindis de los novios.', 'foto': WX('c27dd5_1517617e6a9a47d697eec98c5ff77b67~mv2.jpg')},
    {'id': 'velas', 'nombre': 'Velas decorativas', 'categoria': 'Brindis y fiesta', 'precio': 0,
     'descripcion': 'Velas para mesas y centros de mesa.', 'foto': WX('c27dd5_ed82606c0e5e4f848a3ba458a0580430~mv2.png')},
    {'id': 'recordatorios', 'nombre': 'Recordatorios para invitados', 'categoria': 'Recordatorios', 'precio': 0,
     'descripcion': 'Detalles personalizados con los nombres y la fecha.', 'foto': WX('nsplsh_08488aa831924a7ca0d60eb37cc0364f~mv2.jpg')},
    {'id': 'invitaciones', 'nombre': 'Invitaciones de boda', 'categoria': 'Papelería', 'precio': 0,
     'descripcion': 'Invitaciones impresas o digitales con tu diseño.', 'foto': WX('c27dd5_22dc5387ee8b441b8e9ffda7ba80a723~mv2.png')},
    {'id': 'libro-firmas', 'nombre': 'Libro de firmas', 'categoria': 'Papelería', 'precio': 0,
     'descripcion': 'Para que tus invitados te dejen sus mejores deseos.'},
]

WA_TM = '573217396623'
LOGO = 'https://static.wixstatic.com/media/c27dd5_adde11f06ec845d092e74f43e8acc02e~mv2.png/v1/crop/x_1700,y_1420,w_3050,h_505/fill/w_600,h_99,al_c,q_95,enc_auto/logo.png'
HERO = WX('c27dd5_747c2b30850c45fc8952a4f86298d3d6~mv2.png', 1000, 1100)
e = html.escape

def precio(p):
    return f'${p:,.0f}'.replace(',', '.') if p else 'Consultar precio'

ICONO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"><path d="M6 8h12l-1 12H7Z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/><path d="M12 16.5c-2-1.4-3-2.4-3-3.6 0-.9.7-1.6 1.5-1.6.6 0 1.2.4 1.5 1 .3-.6.9-1 1.5-1 .8 0 1.5.7 1.5 1.6 0 1.2-1 2.2-3 3.6Z"/></svg>'

def card(p):
    foto = f'<img src="{e(p["foto"])}" alt="{e(p["nombre"])}" loading="lazy">' if p.get('foto') else f'<div class="ph">{ICONO}</div>'
    nuevo = '<span class="new">Nuevo</span>' if p.get('nuevo') else ''
    return f'''      <article class="p" data-cat="{e(p['categoria'])}">
        <div class="cov">{foto}{nuevo}</div>
        <div class="bd">
          <span class="ct">{e(p['categoria'])}</span>
          <h3>{e(p['nombre'])}</h3>
          <p class="ds">{e(p.get('descripcion',''))}</p>
          <div class="ft"><b class="pr">{precio(p.get('precio',0))}</b><button class="btn btn-coral add" data-id="{e(p['id'])}">Agregar</button></div>
        </div>
      </article>'''

cards = '\n'.join(card(p) for p in PRODUCTOS)
chips = '<button class="on" data-f="">Todo</button>' + ''.join(f'<button data-f="{e(c)}">{e(c)}</button>' for c in CATEGORIAS)
datos = json.dumps({p['id']: {'n': p['nombre'], 'p': p.get('precio', 0)} for p in PRODUCTOS}, ensure_ascii=False)
n = len(PRODUCTOS)

page = f'''<!doctype html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Novias Shop · Todo para tu boda en Medellín · tu Matrimonio</title>
<meta name="description" content="Novias Shop de tu Matrimonio: tiaras, velos, ligas, arras, cojín de anillos, copas de brindis, recordatorios e invitaciones. Haz tu pedido por WhatsApp en Medellín.">
<meta name="theme-color" content="#ff6161">
<link rel="canonical" href="https://www.tumatrimonio.com.co/novias-shop">
<meta property="og:title" content="Novias Shop · tu Matrimonio">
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
.grid{{grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}}
.p{{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column;transition:transform .35s,box-shadow .35s}}
.p:hover{{transform:translateY(-5px);box-shadow:var(--shadow)}}
.p .cov{{position:relative;aspect-ratio:1;background:var(--taupe-l);overflow:hidden}}
.p .cov img{{width:100%;height:100%;object-fit:cover}}
.p .cov .ph{{width:100%;height:100%;display:grid;place-items:center;color:var(--coral);background:linear-gradient(135deg,#fff6f4,#ece8e2)}}
.p .cov .ph svg{{width:64px;height:64px;opacity:.8}}
.p .new{{position:absolute;left:12px;top:12px;background:var(--coral);color:#fff;font-family:var(--title);font-size:.66rem;letter-spacing:.16em;text-transform:uppercase;padding:5px 12px;border-radius:999px}}
.p .bd{{padding:16px 18px 18px;display:flex;flex-direction:column;flex:1}}
.p .ct{{font-family:var(--title);font-size:.68rem;letter-spacing:.18em;text-transform:uppercase;color:var(--muted)}}
.p h3{{font-family:var(--title);font-weight:500;color:var(--brown);font-size:1.08rem;margin:2px 0 4px}}
.p .ds{{color:var(--ink-2);font-size:.86rem;flex:1}}
.p .ft{{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:14px}}
.p .pr{{color:var(--coral);font-weight:600;font-size:.92rem}}
.p .add{{padding:9px 16px}}
.p .add.ok{{background:var(--brown);box-shadow:none}}
.p.hide{{display:none}}
.how{{background:#fff}}
.hgrid{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px}}
.cartbtn{{position:fixed;right:20px;bottom:92px;z-index:30;height:54px;padding:0 20px 0 16px;border-radius:999px;background:var(--coral);color:#fff;border:0;display:flex;align-items:center;gap:10px;font-weight:500;box-shadow:0 14px 30px -10px rgba(255,97,97,.8)}}
.cartbtn svg{{width:24px;height:24px}}
.cartbtn .c{{background:#fff;color:var(--coral);border-radius:999px;min-width:24px;height:24px;display:grid;place-items:center;font-size:.8rem;font-weight:600;padding:0 6px}}
.cartbtn.bump{{animation:bump .4s}}
@keyframes bump{{50%{{transform:scale(1.12)}}}}
.ov{{position:fixed;inset:0;background:rgba(58,42,16,.4);z-index:40;opacity:0;pointer-events:none;transition:opacity .3s}}
.drawer{{position:fixed;top:0;right:0;bottom:0;width:min(420px,100%);background:#fff;z-index:41;transform:translateX(100%);transition:transform .35s;display:flex;flex-direction:column}}
.open .ov{{opacity:1;pointer-events:auto}}
.open .drawer{{transform:none}}
.drawer header{{display:flex;justify-content:space-between;align-items:center;padding:20px 22px;border-bottom:1px solid var(--line)}}
.drawer h2{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.1em;color:var(--brown);font-size:1.2rem}}
.drawer .x{{border:0;background:none;font-size:1.8rem;line-height:1;color:var(--brown)}}
.items{{flex:1;overflow:auto;padding:10px 22px}}
.it{{display:flex;align-items:center;gap:12px;padding:14px 0;border-bottom:1px solid var(--line)}}
.it .nm{{flex:1;font-size:.9rem;color:var(--ink)}}
.it .nm small{{display:block;color:var(--muted)}}
.qty{{display:flex;align-items:center;border:1px solid var(--line);border-radius:999px}}
.qty button{{border:0;background:none;width:30px;height:30px;color:var(--coral);font-size:1.1rem}}
.qty span{{min-width:22px;text-align:center;font-size:.9rem}}
.empty{{text-align:center;color:var(--muted);padding:40px 0}}
.drawer footer{{padding:18px 22px 22px;border-top:1px solid var(--line);background:var(--sand)}}
.drawer footer .tot{{display:flex;justify-content:space-between;margin-bottom:6px;color:var(--brown)}}
.drawer footer .tot b{{color:var(--coral)}}
.drawer footer small{{display:block;color:var(--muted);margin-bottom:12px;font-size:.78rem}}
.drawer footer .btn{{width:100%}}
.drawer footer .btn[disabled]{{opacity:.5;pointer-events:none}}
@media (max-width:800px){{.hgrid{{grid-template-columns:1fr}}}}
@media (max-width:520px){{.grid{{grid-template-columns:1fr 1fr;gap:12px}}.p .bd{{padding:12px}}.p .ft{{flex-direction:column;align-items:stretch}}.p h3{{font-size:.95rem}}.p .ds{{font-size:.8rem}}.cartbtn .t{{display:none}}.cartbtn{{padding:0 14px}}}}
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
      <a href="/novias-shop" class="on">Novias Shop</a>
      <a href="/fechas-cursillos">Fechas del cursillo</a>
    </nav>
    <a href="/#registro" class="btn btn-coral">Club de Novias</a>
  </div>
</header>

<section class="hero">
  <img src="{HERO}" alt="Novia con su vestido" fetchpriority="high">
  <div class="wrap">
    <div class="cp">
      <div class="eyebrow">Tienda · tu Matrimonio</div>
      <h1>Novias <span>Shop</span></h1>
      <p>Todo lo que necesitas para tu gran día en un solo lugar: accesorios de novia, detalles para la ceremonia, el brindis, recordatorios e invitaciones. Arma tu pedido y envíalo por WhatsApp.</p>
      <div class="acts"><a href="#productos" class="btn btn-coral">Ver productos</a><a href="#como" class="btn btn-line">Cómo comprar</a></div>
    </div>
  </div>
</section>

<div class="bar"><div class="wrap">{chips}</div></div>

<section class="sec" id="productos">
  <div class="wrap">
    <h2>Nuestros <em>productos</em></h2>
    <p class="cnt" id="cnt">{n} productos</p>
    <div class="grid" id="grid">
{cards}
    </div>
  </div>
</section>

<section class="sec how" id="como">
  <div class="wrap">
    <h2>Cómo <em>comprar</em></h2>
    <div class="hgrid">
      <div class="tip"><b>1</b><h3>Elige tus productos</h3><p>Toca "Agregar" en lo que te guste. Puedes cambiar las cantidades en tu pedido.</p></div>
      <div class="tip"><b>2</b><h3>Envía tu pedido</h3><p>Abre tu pedido y envíalo por WhatsApp. Te llega la lista completa, sin escribir nada.</p></div>
      <div class="tip"><b>3</b><h3>Te confirmamos</h3><p>Te respondemos con precios, disponibilidad, forma de pago y entrega en Medellín.</p></div>
    </div>
  </div>
</section>

<section class="join">
  <div class="wrap">
    <h2>¿Buscas algo especial? <span>Escríbenos</span></h2>
    <p>Si no ves lo que buscas, cuéntanos y te ayudamos a conseguirlo para tu boda.</p>
    <a class="btn btn-white" href="https://wa.me/{WA_TM}?text=Hola%2C%20busco%20un%20producto%20para%20mi%20boda%20en%20Novias%20Shop." target="_blank" rel="noopener">Escribir por WhatsApp</a>
  </div>
</section>

<footer>
  <div class="wrap">
    <a href="/"><img src="{LOGO}" alt="tu Matrimonio.com.co" loading="lazy"></a>
    <span>Medellín · <a href="tel:+573217396623">321 739 6623</a> · <a href="mailto:tumatrimonio@gmail.com">tumatrimonio@gmail.com</a></span>
    <a href="/">← Volver al inicio</a>
  </div>
</footer>

<button class="cartbtn" id="cartbtn" aria-label="Ver mi pedido"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M6 8h12l-1 12H7Z"/><path d="M9 8V6.5a3 3 0 0 1 6 0V8"/></svg><span class="t">Mi pedido</span><span class="c" id="count">0</span></button>
<div class="ov" id="ov"></div>
<aside class="drawer" aria-label="Mi pedido">
  <header><h2>Mi pedido</h2><button class="x" id="close" aria-label="Cerrar">×</button></header>
  <div class="items" id="items"></div>
  <footer>
    <div class="tot"><span>Total</span><b id="total">$0</b></div>
    <small id="note"></small>
    <a class="btn btn-coral" id="send" href="#" target="_blank" rel="noopener">Enviar pedido por WhatsApp</a>
  </footer>
</aside>

<a class="wa" href="https://wa.me/{WA_TM}?text=Hola%2C%20tengo%20una%20pregunta%20sobre%20Novias%20Shop." target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><svg style="width:30px;height:30px"><use href="#i-wa"/></svg></a>

<script>
(function(){{
  var P={datos},K='tm_shop',cart={{}};
  try{{cart=JSON.parse(localStorage.getItem(K))||{{}}}}catch(_){{}}
  Object.keys(cart).forEach(function(k){{if(!P[k])delete cart[k]}});
  function $(id){{return document.getElementById(id)}}
  function money(n){{return '$'+n.toLocaleString('es-CO')}}
  function save(){{try{{localStorage.setItem(K,JSON.stringify(cart))}}catch(_){{}}}}
  function render(){{
    var ids=Object.keys(cart),n=0,t=0,sinPrecio=0,h='',lines=[];
    ids.forEach(function(k){{var q=cart[k],p=P[k];n+=q;if(p.p)t+=p.p*q;else sinPrecio++;
      h+='<div class="it"><div class="nm">'+p.n+'<small>'+(p.p?money(p.p*q):'Consultar precio')+'</small></div><div class="qty"><button data-k="'+k+'" data-d="-1" aria-label="Quitar uno">−</button><span>'+q+'</span><button data-k="'+k+'" data-d="1" aria-label="Agregar uno">+</button></div></div>';
      lines.push('• '+q+' x '+p.n+(p.p?' ('+money(p.p*q)+')':''));}});
    $('items').innerHTML=h||'<p class="empty">Tu pedido está vacío.<br>Agrega productos para empezar.</p>';
    $('count').textContent=n;
    $('total').textContent=t?money(t):(n?'Por confirmar':'$0');
    $('note').textContent=sinPrecio?'Te confirmamos los precios por WhatsApp.':'';
    var msg='Hola, quiero hacer este pedido en Novias Shop de tu Matrimonio:\\n'+lines.join('\\n')+(t?'\\nTotal: '+money(t)+(sinPrecio?' + productos por cotizar':''):'')+'\\n¿Me confirman disponibilidad y precios?';
    var s=$('send');s.href='https://wa.me/{WA_TM}?text='+encodeURIComponent(msg);
    if(n)s.removeAttribute('disabled');else s.setAttribute('disabled','');
    document.querySelectorAll('.add').forEach(function(b){{var q=cart[b.dataset.id];b.classList.toggle('ok',!!q);b.textContent=q?'Agregado ('+q+')':'Agregar'}});
  }}
  function toggle(o){{document.body.classList.toggle('open',o)}}
  document.querySelectorAll('.add').forEach(function(b){{b.addEventListener('click',function(){{
    cart[b.dataset.id]=(cart[b.dataset.id]||0)+1;save();render();
    var c=$('cartbtn');c.classList.remove('bump');void c.offsetWidth;c.classList.add('bump');
  }})}});
  $('items').addEventListener('click',function(ev){{var b=ev.target.closest('button');if(!b)return;
    var k=b.dataset.k,q=(cart[k]||0)+(+b.dataset.d);if(q>0)cart[k]=q;else delete cart[k];save();render();}});
  $('cartbtn').onclick=function(){{toggle(true)}};$('close').onclick=$('ov').onclick=function(){{toggle(false)}};
  document.addEventListener('keydown',function(ev){{if(ev.key==='Escape')toggle(false)}});
  var bs=document.querySelectorAll('.bar button'),cnt=$('cnt');
  bs.forEach(function(b){{b.addEventListener('click',function(){{
    bs.forEach(function(x){{x.classList.toggle('on',x===b)}});
    var f=b.dataset.f,n=0;
    document.querySelectorAll('.p').forEach(function(c){{var ok=!f||c.dataset.cat===f;c.classList.toggle('hide',!ok);if(ok)n++}});
    cnt.textContent=n+(n===1?' producto':' productos');
    $('productos').scrollIntoView({{behavior:'smooth'}});
  }})}});
  render();
}})();
</script>
</body>
</html>
'''
open(sys.argv[1], 'w').write(page)
print(n, len(page))
