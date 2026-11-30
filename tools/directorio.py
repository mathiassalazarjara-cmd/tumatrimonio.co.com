import html, sys
OUT = sys.argv[1]
sys.path.insert(0, __import__('os').path.dirname(__file__))
from categorias import W, U, img, G
total = sum(len(g[2]) for g in G)
WA = 'https://wa.me/573217396623'
def card(c):
    cid, name, desc, src = c[:4]; link = c[4] if len(c) > 4 else None
    e = html.escape
    if link:
        return f'      <a class="c" id="{cid}" href="{link}"><span class="ph"><img src="{src}" alt="{e(name)}" loading="lazy"></span><b>{e(name)}</b><span class="d">{e(desc)}</span><span class="go">Ver más →</span></a>'
    return f'      <a class="c" id="{cid}" href="/empresas?c={cid}"><span class="ph"><img src="{src}" alt="{e(name)}" loading="lazy"></span><b>{e(name)}</b><span class="d">{e(desc)}</span><span class="go">Ver empresas →</span></a>'
chips = '\n'.join(f'      <a href="#g-{g[0]}">{html.escape(g[1])}</a>' for g in G)
groups = []
for gid, gname, cards in G:
    groups.append(f'  <section class="grp" id="g-{gid}">\n    <h2>{html.escape(gname)} <small>{len(cards)}</small></h2>\n    <div class="grid">\n' + '\n'.join(card(c) for c in cards) + '\n    </div>\n  </section>')
LOGO = "https://static.wixstatic.com/media/c27dd5_adde11f06ec845d092e74f43e8acc02e~mv2.png/v1/crop/x_1700,y_1420,w_3050,h_505/fill/w_600,h_99,al_c,q_95,enc_auto/logo.png"
page = f'''<!doctype html>
<html lang="es-CO">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Directorio de empresas para bodas en Medellín · tu Matrimonio</title>
<meta name="description" content="Directorio de empresas recomendadas para bodas en Medellín: salones de recepción, decoración, centros de mesa, vestidos de novia, fotografía, música, bizcocho, invitaciones y {total} categorías más.">
<meta name="theme-color" content="#ff6161">
<link rel="canonical" href="https://www.tumatrimonio.com.co/directorio">
<meta property="og:title" content="Directorio de empresas para bodas en Medellín · tu Matrimonio">
<meta property="og:description" content="Todas las empresas que participan en una boda, recomendadas por tu Matrimonio.">
<meta property="og:image" content="{W(img['reception'],1200,630)}">
<meta property="og:locale" content="es_CO">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M50 86C22 64 8 46 16 27 24 10 44 12 50 30 56 12 76 10 84 27 92 46 78 64 50 86Z' fill='none' stroke='%23ff6161' stroke-width='7' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://static.wixstatic.com">
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Jost:wght@300;400;500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--coral:#ff6161;--coral-d:#ec4b4d;--coral-l:#ffe4e2;--blush:#fff6f4;--taupe:#d4cec5;--taupe-l:#ece8e2;--sand:#f7f4ef;--brown:#533b16;--ink:#3a2a10;--ink-2:#6e5f4c;--muted:#9a8f84;--line:#e8e2d9;--title:'Jost',system-ui,sans-serif;--sans:'Poppins',system-ui,sans-serif;--script:'Dancing Script',cursive;--shadow:0 24px 60px -24px rgba(83,59,22,.28)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth;scroll-padding-top:150px}}
body{{font-family:var(--sans);color:var(--ink);background:var(--sand);line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
img{{display:block;max-width:100%}}
a{{color:inherit;text-decoration:none}}
input{{font:inherit}}
.wrap{{width:min(1200px,100% - 40px);margin-inline:auto}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:10px;padding:14px 26px;border-radius:999px;font-weight:500;font-size:.92rem;transition:transform .3s,background .3s}}
.btn:hover{{transform:translateY(-2px)}}
.btn-coral{{background:var(--coral);color:#fff;box-shadow:0 14px 30px -10px rgba(255,97,97,.75)}}
.btn-coral:hover{{background:var(--coral-d)}}
.btn-white{{background:#fff;color:var(--coral)}}
.topbar{{background:var(--taupe);color:var(--brown);font-size:.78rem}}
.topbar .wrap{{display:flex;justify-content:center;align-items:center;height:36px}}
.nav{{background:#fff;border-bottom:1px solid var(--line)}}
.nav .wrap{{display:flex;justify-content:space-between;align-items:center;height:74px;gap:16px}}
.nav .logo img{{height:40px;width:auto}}
.nav-cta{{padding:11px 18px;font-size:.82rem;white-space:nowrap}}
.menu{{display:flex;gap:24px;font-family:var(--title);font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;font-weight:500;color:var(--brown)}}
.menu a:hover,.menu a.on{{color:var(--coral)}}
.head{{background:linear-gradient(90deg,#e9e6e2,#f6f4f1 55%,#fbfaf8);padding:46px 0 34px;text-align:center}}
.eyebrow{{font-family:var(--title);font-size:.74rem;letter-spacing:.28em;text-transform:uppercase;color:var(--coral)}}
.head h1{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.05em;color:var(--brown);font-size:clamp(1.7rem,3.6vw,2.8rem);line-height:1.12;margin-top:10px}}
.head h1 span{{display:block;font-family:var(--script);text-transform:none;letter-spacing:0;color:var(--coral);font-size:1.3em;line-height:1.05}}
.head p{{color:var(--ink-2);max-width:60ch;margin:12px auto 0}}
.tools{{position:sticky;top:0;z-index:20;background:rgba(247,244,239,.95);backdrop-filter:blur(10px);border-bottom:1px solid var(--line);padding:14px 0}}
.search{{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 6px 6px 20px;max-width:620px;margin:0 auto;box-shadow:0 12px 30px -20px rgba(83,59,22,.4)}}
.search input{{flex:1;border:0;outline:none;background:transparent;font-size:.98rem;color:var(--ink);min-width:0}}
.search span{{font-size:.78rem;color:var(--muted);white-space:nowrap;padding-right:10px}}
.chips{{display:flex;gap:8px;overflow-x:auto;padding:12px 2px 2px;scrollbar-width:none;justify-content:center;flex-wrap:wrap}}
.chips a{{border:1px solid var(--line);background:#fff;border-radius:999px;padding:7px 14px;font-size:.8rem;color:var(--ink-2);white-space:nowrap;transition:.25s}}
.chips a:hover{{border-color:var(--coral);color:var(--coral)}}
.grp{{padding:40px 0 10px}}
.grp h2{{font-family:var(--title);font-weight:300;text-transform:uppercase;letter-spacing:.12em;color:var(--brown);font-size:1.45rem;display:flex;align-items:center;gap:12px;margin-bottom:18px}}
.grp h2::after{{content:"";flex:1;height:1px;background:var(--line)}}
.grp h2 small{{font-family:var(--sans);font-size:.72rem;letter-spacing:0;background:var(--coral);color:#fff;border-radius:999px;padding:2px 9px;order:2}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(205px,1fr));gap:18px}}
.c{{background:#fff;border-radius:18px;overflow:hidden;border:1px solid var(--line);display:flex;flex-direction:column;transition:transform .35s,box-shadow .35s,border-color .35s}}
.c:hover{{transform:translateY(-5px);box-shadow:var(--shadow);border-color:var(--coral-l)}}
.c .ph{{aspect-ratio:4/3;overflow:hidden;background:var(--taupe-l)}}
.c .ph img{{width:100%;height:100%;object-fit:cover;transition:transform 1s}}
.c:hover .ph img{{transform:scale(1.07)}}
.c b{{font-family:var(--title);font-weight:500;color:var(--brown);font-size:1.05rem;letter-spacing:.02em;padding:14px 16px 2px}}
.c .d{{color:var(--ink-2);font-size:.85rem;padding:0 16px;flex:1}}
.c .go{{color:var(--coral);font-weight:500;font-size:.83rem;padding:12px 16px 16px}}
.c:target{{border-color:var(--coral);box-shadow:0 0 0 4px rgba(255,97,97,.25)}}
.c.hide,.grp.hide{{display:none}}
.empty{{display:none;text-align:center;padding:50px 0;color:var(--ink-2)}}
.join{{margin:56px 0 0;background:var(--coral);color:#fff;text-align:center;padding:56px 0}}
.join h2{{font-family:var(--title);font-weight:300;letter-spacing:.08em;text-transform:uppercase;font-size:clamp(1.4rem,3vw,2.1rem)}}
.join h2 span{{font-family:var(--script);text-transform:none;letter-spacing:0;font-size:1.3em}}
.join p{{opacity:.92;margin:8px auto 22px;max-width:56ch}}
footer{{background:var(--taupe);color:var(--brown);padding:28px 0;font-size:.85rem}}
footer .wrap{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:center}}
footer img{{height:34px}}
.wa{{position:fixed;right:20px;bottom:20px;z-index:30;width:58px;height:58px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 14px 30px -8px rgba(37,211,102,.7)}}
@media (max-width:900px){{.menu{{display:none}}}}
@media (max-width:520px){{.wrap{{width:calc(100% - 28px)}}.grid{{grid-template-columns:1fr 1fr;gap:12px}}.c b{{font-size:.92rem;padding:10px 10px 2px}}.c .d{{display:none}}.c .go{{padding:6px 10px 12px;font-size:.75rem}}.nav .logo img{{height:32px}}.chips{{flex-wrap:nowrap;justify-content:flex-start}}.search span{{display:none}}.nav-cta .lg{{display:none}}.nav-cta{{padding:10px 16px}}}}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.06c-.24.68-1.42 1.3-1.95 1.35-.5.05-.97.23-3.27-.68-2.77-1.09-4.52-3.93-4.66-4.11-.13-.18-1.11-1.48-1.11-2.82 0-1.34.7-2 .95-2.27.25-.27.54-.34.72-.34h.52c.17 0 .39-.06.61.47.24.55.8 1.9.87 2.04.07.14.11.3.02.48-.09.18-.14.3-.27.46-.14.16-.29.36-.41.48-.14.14-.28.29-.12.56.16.27.71 1.17 1.52 1.89 1.05.93 1.93 1.22 2.2 1.36.27.14.43.11.59-.07.16-.18.68-.79.86-1.06.18-.27.36-.23.61-.14.25.09 1.59.75 1.86.89.27.14.45.2.52.32.07.11.07.66-.17 1.34Z"/></symbol></svg>

<div class="topbar"><div class="wrap">Medellín · Informes&nbsp;<a href="{WA}"><b>321 739 6623</b></a></div></div>
<header class="nav">
  <div class="wrap">
    <a href="/" class="logo"><img src="{LOGO}" alt="tu Matrimonio.com.co" width="242" height="40"></a>
    <nav class="menu" aria-label="Principal">
      <a href="/">Inicio</a>
      <a href="/cursillo-prematrimonial-medellin">Cursillo</a>
      <a href="/directorio" class="on">Directorio</a>
      <a href="/#awards">Wedding Awards</a>
      <a href="/#covenas">Coveñas</a>
    </nav>
    <a href="#inscribir" class="btn btn-coral nav-cta">Inscribe <span class="lg">tu empresa</span></a>
  </div>
</header>

<div class="head">
  <div class="wrap">
    <div class="eyebrow">Directorio de empresas · Medellín</div>
    <h1>Empresas recomendadas <span>para tu boda</span></h1>
    <p>Todo lo que necesitas para tu matrimonio en un solo lugar. Elige una categoría y te enviamos por WhatsApp las empresas que recomendamos.</p>
  </div>
</div>

<div class="tools">
  <div class="wrap">
    <label class="search"><input id="q" type="search" placeholder="¿Qué buscas? Ej: fotógrafo, flores, DJ…" aria-label="Buscar categoría"><span id="cnt">{total} categorías</span></label>
    <nav class="chips" aria-label="Grupos">
{chips}
    </nav>
  </div>
</div>

<main class="wrap">
{chr(10).join(groups)}
  <p class="empty" id="empty">No encontramos esa categoría. <a href="{WA}?text=Hola%2C%20busco%20un%20proveedor%20para%20mi%20boda" style="color:var(--coral);font-weight:500">Escríbenos y te ayudamos</a>.</p>
</main>

<section class="join" id="inscribir">
  <div class="wrap">
    <h2>¿Tienes una empresa de bodas? <span>Únete al directorio</span></h2>
    <p>Llega a las parejas que se están casando en Medellín, participa en los Wedding Awards y entrega cheques regalo al Club de Novias.</p>
    <a class="btn btn-white" target="_blank" rel="noopener" href="{WA}?text=Hola%2C%20quiero%20inscribir%20mi%20empresa%20en%20el%20directorio%20de%20tu%20Matrimonio">Inscribir mi empresa</a>
  </div>
</section>

<footer>
  <div class="wrap">
    <a href="/"><img src="{LOGO}" alt="tu Matrimonio.com.co" loading="lazy"></a>
    <span>Medellín · <a href="tel:+573217396623">321 739 6623</a> · <a href="mailto:tumatrimonio@gmail.com">tumatrimonio@gmail.com</a></span>
    <a href="/">← Volver al inicio</a>
  </div>
</footer>

<a class="wa" href="{WA}?text=Hola%2C%20busco%20proveedores%20para%20mi%20boda" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp"><svg style="width:30px;height:30px"><use href="#i-wa"/></svg></a>

<script>
(function(){{
  var WA='573217396623';
  var q=document.getElementById('q'),cnt=document.getElementById('cnt'),empty=document.getElementById('empty');
  var norm=function(s){{return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')}};
  q.addEventListener('input',function(){{
    var t=norm(q.value.trim()),n=0;
    document.querySelectorAll('.grp').forEach(function(g){{
      var vis=0;
      g.querySelectorAll('.c').forEach(function(c){{var ok=!t||norm(c.textContent).indexOf(t)>-1;c.classList.toggle('hide',!ok);if(ok)vis++}});
      g.classList.toggle('hide',vis===0);n+=vis;
    }});
    cnt.textContent=n+(n===1?' categoría':' categorías');empty.style.display=n?'none':'block';
  }});
}})();
</script>
</body>
</html>
'''
open(OUT, 'w').write(page)
print(total, len(page))
