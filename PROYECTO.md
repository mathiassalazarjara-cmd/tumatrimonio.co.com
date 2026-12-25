# tu Matrimonio · Memoria del proyecto web

Este documento guarda todo el contexto de la web para retomarla desde cualquier chat.
Si eres Claude y te piden cambiar algo de esta web: lee esto primero, edita `index.html`, publica en Vercel y actualiza la bitácora al final.

## Qué es

- **Negocio:** tu Matrimonio (tumatrimonio.com.co), Medellín, Colombia. Portal para novios: inscripción al cursillo prematrimonial de la Arquidiócesis de Medellín, cheques regalo de empresas selectas, directorio de proveedores, Wedding Awards, Club de Novias e inspiración. Incluye la marca hermana **Noviademar.com** (bodas y aniversarios en Coveñas, cabañas frente al mar).
- **Dueño:** comprador de medios y manejo de redes. Agencia: NetVision Agency.
- **Contacto que usa la web:** WhatsApp/teléfono 300 442 74 28 (`573004427428`), tumatrimonio@gmail.com.

## Dónde vive

| Cosa | Dónde |
|---|---|
| Dominio | `www.tumatrimonio.com.co` (registrado en GoDaddy; DNS en GoDaddy) |
| Hosting | Vercel · equipo **NetVision Agency** (`team_cd3tn2uTbaa9HWkoQhPOwiu3`) · proyecto **tumatrimonio** (`prj_fbfHV3MAx8C8tshmd8cxXwTHHcAb`) |
| Respaldo URL | https://tumatrimonio.vercel.app |
| Copia en Drive | Carpeta "Web tu Matrimonio (respaldo)" en el Google Drive del dueño (zip + este documento) |
| Chat original | Sesión de Claude Code "Web tu Matrimonio (tumatrimonio.com.co)" |
| Código | GitHub privado: https://github.com/mathiassalazarjara-cmd/tumatrimonio.co.com (rama `main`) |
| Web anterior | Wix premium (sigue activa; las fotos aún se cargan desde `static.wixstatic.com`) |

**DNS en GoDaddy (no tocar MX/TXT):**
- `A  @   → 216.198.79.1`
- `CNAME  www → d5ec627c006c5138.vercel-dns-017.com`
- En Vercel, `tumatrimonio.com.co` redirige (308) a `www.tumatrimonio.com.co`.

## Archivos

- `index.html` — toda la web en UN solo archivo (HTML + `<style>` + `<script>`). Se dejó así a propósito: durante la propagación DNS, archivos separados (`app.js`) llegaban a veces desde Wix con 404 y la pantalla de entrada se quedaba trabada.
- `cursillo-prematrimonial-medellin.html` — página de aterrizaje para Google Ads y SEO (`/cursillo-prematrimonial-medellin`). Formulario visible apenas abre, 3 pasos, cheques regalo, documentos para casarse por la Iglesia, preguntas frecuentes (con datos estructurados FAQPage) y cierre en coral. También es un solo archivo, con su CSS y JS adentro. Tiene `track()` listo: envía eventos a dataLayer, gtag y fbq cuando se instalen (`registro_cursillo`, `whatsapp_topbar`, `whatsapp_flotante`).
- `directorio.html` — página `/directorio` con el directorio de empresas: 35 categorías de todo lo que participa en una boda, en 8 grupos (celebración, decoración, ceremonia, novia y novio, música y fiesta, foto y video, detalles, planeación y viaje). Tiene buscador, accesos rápidos por grupo y tarjetas con foto. Cada tarjeta abre WhatsApp pidiendo las empresas recomendadas de esa categoría, y cada categoría tiene un ancla (`/directorio#centros-de-mesa`). Al final, una invitación a las empresas para inscribirse. Se genera con `tools/directorio.py` (para agregar o editar categorías: editar la lista `G` y ejecutar `python3 tools/directorio.py directorio.html`).
- `fechas-cursillos.html` — página `/fechas-cursillos` (sin indexar en Google). Muestra las 12 parroquias autorizadas con su foto, fechas, horario y modalidad, más los documentos requeridos; la información viene de la página original de Wix. Aquí llega la novia después de registrarse en el formulario (`?registro=ok` muestra la bienvenida). Se genera con `tools/fechas.py`: para cambiar fechas, editar `MES` y `PARROQUIAS` y ejecutar `python3 tools/fechas.py fechas-cursillos.html`.
- `fotografos.html` — página `/fotografos`, la primera página de proveedores (enlazada desde la tarjeta "Fotografía de bodas" del directorio). Tiene filtros por estilo, tarjetas de fotógrafo (portada, zona, estilos, precio desde, 3 fotos, Instagram y botón Cotizar por WhatsApp; con `destacado: True` sale primero con sello Wedding Awards), espacios "Tu estudio aquí", consejos para elegir fotógrafo e invitación a fotógrafos. Se genera con `tools/fotografos.py` (lista `FOTOGRAFOS`, vacía al inicio).
- `bizcochos.html` — página `/bizcochos` (enlazada desde la tarjeta "Bizcocho" de la portada y del directorio). Portada con foto de bizcocho, galería "Ideas que enamoran" con fotos de la marca, cheque regalo de $150.000 en el alquiler del bizcocho de exhibición, filtros por estilo, tarjetas de reposterías (igual que fotógrafos), tips para elegir el bizcocho e invitación a reposterías. Se genera con `tools/bizcochos.py` (lista `REPOSTERIAS`, vacía al inicio).
- `carros-antiguos.html` — página `/carros-antiguos` (enlazada desde la tarjeta "Transporte y carros" del directorio). Portada, "Qué incluye" (decoración, chofer, recorrido, fotos), filtros por estilo, tarjetas de empresas (lista `EMPRESAS_CARROS`, vacía al inicio), tips e invitación a empresas. Se genera con `tools/carros.py`. La foto de portada es de Unsplash: cambiarla por la del carro antiguo que enviará el dueño (`HERO`).
- `novias-shop.html` — página `/novias-shop`, tienda de productos para novias (enlazada en el menú de la portada). Filtros por categoría, tarjetas de producto con "Agregar", carrito que se guarda en el navegador y botón "Enviar pedido por WhatsApp" al 321 739 6623 con la lista del pedido (no hay pago en línea). Se genera con `tools/shop.py` (listas `CATEGORIAS` y `PRODUCTOS`; `precio: 0` muestra "Consultar precio"). Productos reales con fotos del dueño en `img/shop/` (ligas, arras, mariposas, varitas, campanitas, abanicos, muñequitos para el bizcocho, columpio); si un producto tiene `foto2`, se ve al pasar el mouse. Sin precios a propósito: el dueño quiere que las novias pregunten ("Consultar precio").
- `sitemap.xml` — inicio, cursillo, directorio, fotógrafos, bizcochos, carros antiguos, Novias Shop y lugares.
- `.vercelignore` — impide que se publiquen `*.md` y `tools/`.
- `vercel.json` — `cleanUrls` y cabeceras de seguridad.
- `robots.txt` — incluye la ruta del sitemap.
- Sitio 100 % estático, sin build. Framework en Vercel: ninguno.

## Cómo publicar un cambio

1. Editar `index.html`.
2. Probar local: `python3 -m http.server 8765` y revisar en escritorio (1440×900) y celular (390×844).
3. Hacer commit y push a GitHub (`main`). Luego publicar **desde GitHub** con `create_deployment` (teamId `team_cd3tn2uTbaa9HWkoQhPOwiu3`, `project: "tumatrimonio"`, `target: "production"`, `gitSource: {type: "github", org: "mathiassalazarjara-cmd", repo: "tumatrimonio.co.com", ref: "main", sha: <commit>}`). Así no hay que pegar los archivos y la web siempre coincide con el repo.
4. Verificar: `curl https://tumatrimonio.vercel.app/` y comparar sha1 con el archivo local.
5. Hacer commit y push a GitHub, y anotar el cambio en la bitácora de abajo.

Si GitHub no está disponible, Vercel guarda el código de cada despliegue: se puede recuperar con `list_deployment_files` / `get_deployment_file_contents` del último despliegue de producción.

## Identidad de marca (tomada de la web original de Wix)

- **Colores:** coral `#ff6161` (principal), taupe/beige `#d4cec5`, taupe claro `#ece8e2`, arena `#f7f4ef`, rubor `#fff6f4`, café texto `#533b16`, gris de franja `#dedede`, azul cielo Noviademar `#b3daf5`.
- **Tipografías:** Jost (títulos en mayúscula fina, estilo Futura), Dancing Script (acentos manuscritos en coral, como "tu Matrimonio"), Poppins (texto).
- **Logo:** el corazón rojo de trazo + "tuMatrimonio.com.co" (PNG de Wix recortado):
  `https://static.wixstatic.com/media/c27dd5_adde11f06ec845d092e74f43e8acc02e~mv2.png/v1/crop/x_1700,y_1420,w_3050,h_505/fill/w_600,h_99,al_c,q_95,enc_auto/logo.png`
- **Logo Noviademar:** `c27dd5_8d1bb89045e3485985a11a05f1b04db2~mv2.png` con crop `x_2160,y_1040,w_2000,h_860`.
- Lo que el dueño rechazó: el turquesa y los colores que no eran suyos. Siempre respetar la paleta de arriba.

## Estructura de la página (en orden)

1. **Pantalla de entrada:** solo el logo. Su corazón (SVG propio, al lado del texto del logo recortado de Wix) se dibuja y luego late, alternando entre relleno coral y solo contorno, mientras el texto aparece como escrito. Dura unos 4,3 s, se salta con un clic y tiene un respaldo CSS que la oculta a los 6,5 s.
2. Barra superior taupe (Privilegios · Obsequios · Descuentos · Invitaciones + WhatsApp) y menú blanco con el logo.
**Orden actual (pedido del dueño, 2026-11-29):** portada con la novia → franja con la frase → **Paso 1: fechas de los cursillos** (formulario corto nombre + celular → WhatsApp 321 739 6623 → `/fechas-cursillos`) → galería de decoración "Ideas que enamoran" → franja "Directorio de empresas" → empresas recomendadas (tarjetas que llevan a `/directorio#categoria` y botón "Ver el directorio completo") → Tu vestido → cursillo y registro → cheques → planeador → Club de Novias → Wedding Awards (más abajo) → inspiración → Coveñas → pie.

3. **Portada (hero), todo visible sin bajar:** la novia original de la web de Wix, más pequeña, a la izquierda y difuminada hacia el velo. Las fotos de fondo cambian cada 5,5 s, empezando por esa novia (luego `91c6…`, `80846…`, `1e149…`). A la derecha, sobre el velo: titular "UNA BODA SE PREPARA PARA UN DÍA, *tu Matrimonio* SE CONSTRUYE PARA TODA LA VIDA", subtítulo, botones "Inscríbete al Club de Novias" y "Ver mis cheques regalo", y el buscador de proveedores (qué y dónde). En celular la foto va arriba y el texto en una tarjeta blanca debajo.
4. Franja taupe en movimiento con la frase de marca.
5. Cursillo y registro: 5 beneficios a la izquierda y el formulario a la derecha. El formulario abre WhatsApp con los datos (no hay backend).
6. Cheques regalo en forma de boleto: $100.000 Tiara Cristales Murano, $150.000 alquiler del bizcocho de exhibición, $100.000 mariposas para la salida de la iglesia, y "+ más".
7. Franja coral "Directorio de empresas", luego Wedding Awards con foto y sello.
8. Franja coral "Empresas recomendadas" y la cuadrícula de categorías: Recepción, Ceremonia, Bizcocho, Etiqueta, Belleza, Centros de mesa, Iluminación, Recordatorios, Mesa dulce. Cada una abre WhatsApp con la consulta.
9. Franja coral "Tu vestido": Novia, Novio (foto de Unsplash, la única que no es de la marca) y Pajes.
10. Planeador: fecha de la boda, cuenta regresiva y checklist por etapa (se guarda en el navegador).
11. Club de Novias, luego Inspiración (5 artículos que por ahora solo son tarjetas que enlazan dentro de la página).
12. Noviademar · Coveñas: foto de playa, logo, botón para cotizar por WhatsApp, galería y franja azul cielo "Directorio de empresas Coveñas".
13. Pie de página taupe y botón flotante de WhatsApp.

## Estado de publicación

- **En el dominio (producción):** la versión del 2026-11-23 (portada con la novia a la izquierda, todo en un solo archivo).
- **En `main`, pendiente de que el dueño diga "publica":** galería de decoración, `/directorio`, Wedding Awards más abajo, entrada con el corazón del logo animado, `/fechas-cursillos`, botón "Inscríbete al Club de Novias", registro al 321 739 6623 y `/fotografos`.
- **Fotos pendientes que enviará el dueño** para el directorio: iglesia, mariposas, traje de novio sin cara, tiara de cristal de Murano en hilo dorado (no corona), DJ, orquesta, hora loca, fotografía, video, cabina de fotos, carro antiguo y novios en un hotel frente al mar. No generarlas con IA: él las manda.
- **Fechas del cursillo:** las de `/fechas-cursillos` son de noviembre 2026; él enviará las nuevas.

## Google Ads (en curso)

- Plan: campaña de Búsqueda desde la cuenta de Google Ads de Paula Andrea Jaramillo. Los anuncios llegan a la página principal (decisión del dueño). Ubicación: Medellín y Valle de Aburrá. Idioma: español. Concordancia de frase y exacta. Palabras negativas: gratis pdf, trabajo, empleo, Bogotá, Cali, virtual (por definir). Se crea PAUSADA para que el dueño la revise antes de activarla.
- Detalle completo (palabras clave, anuncios, negativas, configuración): `GOOGLE-ADS.md`.
- Herramienta: Supermetrics (`ds_id` AW) puede leer volúmenes y crear y editar campañas. Falta que el dueño inicie sesión con su cuenta de Google Ads en Supermetrics.
- Seguimiento: falta el ID de la etiqueta de Google (AW-…) y la etiqueta de conversión para `registro_cursillo`, más GA4 y el Pixel de Meta si se usan.

## Pendientes

- Pasar las fotos de Wix a Vercel antes de cancelar Wix premium.
- Links reales de Instagram y Facebook (los iconos del pie de página tienen `href="#"`).
- Nombres reales de las empresas destacadas para los Wedding Awards y el directorio.
- Foto propia para "Novio" y fotos reales de las cabañas de Coveñas.
- Opcional: páginas internas para los artículos de Inspiración y un formulario con base de datos en lugar de WhatsApp.

## Bitácora

- **2026-11-23:** primera versión (turquesa) publicada en Vercel. El dueño pidió respetar su identidad.
- **2026-11-23:** rediseño con la identidad original: coral, taupe, logo y fotos propias de Wix, y pantalla de entrada animada.
- **2026-11-23:** se añadió la novia original arriba; el dueño pidió que todo quedara visible sin bajar. La portada pasó a ser la novia pequeña a la izquierda con las fotos rotando en el fondo y el contenido sobre el velo a la derecha. Se quitó la "ventanita" en arco.
- **2026-11-23:** dominio conectado (DNS en GoDaddy hacia Vercel). CSS y JS se volvieron a meter dentro de `index.html`, con respaldo para la pantalla de entrada.
- **2026-11-23:** proyecto guardado en GitHub (repo privado `tumatrimonio.co.com`) y respaldo en Google Drive. Se agregaron `PROYECTO.md` y `CLAUDE.md`.
- **2026-11-23:** nueva página `/cursillo-prematrimonial-medellin` para pautar en Google Ads, más `sitemap.xml` y `robots.txt` con sitemap. Se inició la preparación de Google Ads.
- **2026-11-24:** Google Ads se maneja con la cuenta de Paula Andrea Jaramillo y todos los anuncios llegan a la página principal, no a la página del cursillo.
- **2026-11-29:** galería de decoración después de la portada, directorio de empresas justo después, y los Wedding Awards más abajo. Nueva página `/directorio` con 35 categorías. El menú tiene "Directorio". Desde ahora se publica directo desde GitHub.
- **2026-11-29:** el botón principal de la portada dice "Inscríbete al Club de Novias" (antes "Inscribirme al cursillo").
- **2026-11-29:** entrada sin el corazón grande; ahora anima el corazón del logo (relleno y contorno) y dura más. El subtítulo de la portada empieza con "¿Quieres conocer las fechas de los cursillos y sus parroquias autorizadas?". Nueva página `/fechas-cursillos` con parroquias y fechas de Wix; al registrarse, la novia llega ahí.
- **2026-11-29:** los formularios de registro (portada, página del cursillo y botones de parroquias) envían el WhatsApp al **321 739 6623** (`573217396623`). Los demás botones siguen con el 300 442 74 28. Nueva página `/fotografos`.
- **2026-11-30:** se quitó el buscador ("¿Qué buscas? / ¿Dónde?") de la portada. Nueva sección "Paso 1 · Conoce las fechas de los cursillos prematrimoniales" antes de la galería, con formulario corto y fotos de parroquias; lleva a `/fechas-cursillos`. El menú dice "Fechas del cursillo".
- **2026-11-30:** todos los números de la web pasan a 321 739 6623 (573217396623). Portada: sección "Tu boda paso a paso" con dos tarjetas: Paso 1 Cursillo prematrimonial (iglesia blanca → `/fechas-cursillos`) y Paso 2 Elige el lugar (→ `/lugares`). Nueva página `lugares.html` (generador `tools/lugares.py`): primero tips para elegir el lugar y debajo el directorio de lugares recomendados. La pregunta del hero y "Ver fechas y parroquias" llevan a `/fechas-cursillos`. Recepción y fincas del directorio llevan a `/lugares`.
- **2026-11-30:** el hero queda solo con la frase "Una boda se prepara...". La pregunta de fechas/parroquias, el texto del Club y los botones (Club de Novias, cheques) pasaron a la sección Paso a paso, encima de la iglesia. En el menú, "Coveñas" cambió a "Tu boda en la playa".
- **2026-11-30:** las tarjetas del directorio y de la portada ya NO abren WhatsApp: cada categoría lleva a `/empresas?c=<id>` (página `empresas.html`, generador `tools/empresas.py`), que muestra tips para elegir y debajo las empresas recomendadas de esa categoría (lista EMPRESAS en el generador, con el WhatsApp de cada empresa). Las categorías y sus fotos viven en `tools/categorias.py` (las usan directorio.py y empresas.py). Publicado en producción por pedido del dueño.
- **2026-11-30:** cursillos: se quitaron las fechas de noviembre. Programación Febrero 2027: Santa María de los Dolores (El Poblado) sábado 27 y domingo 28 de febrero (va primero); las demás parroquias dicen "Fechas por definir".
- **2026-12-24:** el dueño trabaja desde otro computador con otra cuenta de Vercel. Plan: conectar el proyecto de Vercel al repositorio de GitHub (Settings → Git) para publicar con push: rama `pruebas` = versión de prueba, `main` = producción. Ver CLAUDE.md. Pendiente: las fechas de febrero del cursillo están en `main` pero no se han publicado en el dominio.
- **2026-12-24:** nueva página `/bizcochos` (generador `tools/bizcochos.py`) con galería, cheque regalo de $150.000, filtros, reposterías recomendadas (vacía por ahora), tips e invitación a reposterías. La tarjeta Bizcocho de la portada y del directorio lleva ahí. Subida a la rama `pruebas` (versión de prueba); pasa a `main` cuando el dueño diga "publica".
- **2026-12-24:** nueva página `/carros-antiguos` (generador `tools/carros.py`); la tarjeta Transporte y carros del directorio lleva ahí. En la rama `pruebas`.
- **2026-12-24:** portada: arriba del título dice "Medellín · Bodas en la playa Coveñas" (Coveñas lleva a la sección de playa). El título de la pestaña también menciona Coveñas. En la rama `pruebas`.
- **2026-12-24:** publicado en www.tumatrimonio.com.co por pedido del dueño (`pruebas` unida a `main`): /bizcochos, /carros-antiguos, portada con "Medellín · Bodas en la playa Coveñas" y las fechas de febrero 2027 del cursillo. Verificado con sha1.
- **2026-12-25:** portada: se quitó "Bodas en la playa Coveñas"; arriba del título queda solo "Medellín", más grande. El título de la pestaña vuelve al anterior. En la rama `pruebas`.
- **2026-12-25:** publicado en el dominio por pedido del dueño: portada solo con "Medellín". Verificado con sha1.
- **2026-12-25:** nueva página `/novias-shop` (generador `tools/shop.py`) con carrito y pedido por WhatsApp; "Novias Shop" en el menú de la portada (menú un poco más compacto en pantallas medianas). En la rama `pruebas`.
- **2026-12-25:** Novias Shop con los 8 productos reales y las fotos que envió el dueño (en `img/shop/`, reducidas a 900 px); se quitaron los productos de ejemplo. Sin precios todavía. En la rama `pruebas`.
- **2026-12-25:** portada: nueva sección destacada "Novias Shop" (tienda propia) justo después de la franja, con 4 fotos de productos y botón "Comprar en Novias Shop"; "Novias Shop" en coral en el menú. En la rama `pruebas`.
- **2026-12-25:** publicado en el dominio por pedido del dueño: Novias Shop (página, productos y fotos) y la sección destacada en la portada. Verificado con sha1 y fotos en línea.
