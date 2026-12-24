# Instrucciones para Claude

Esta es la web de **tu Matrimonio** (www.tumatrimonio.com.co).

Antes de hacer cualquier cambio, lee `PROYECTO.md`. Ahí está todo el contexto: marca, estructura, dónde está alojada, cómo publicar en Vercel, pendientes y bitácora.

Reglas:
- Respeta la identidad de marca: coral `#ff6161`, taupe `#d4cec5`, café `#533b16`, y el logo del corazón. El dueño rechaza colores ajenos a su marca.
- Toda la web vive en `index.html`, en un solo archivo. No la separes en varios archivos.
- Después de cada cambio: pruébala en escritorio y en celular, publícala en Vercel, verifica que quedó en vivo, haz commit y push, y agrega una línea a la bitácora de `PROYECTO.md`.
- Habla con el dueño en español, con tono cercano y directo.
- **Cómo le gusta trabajar al dueño:**
  - Nunca publiques directo en el dominio. Primero crea una **versión de prueba** (deploy de Vercel sin `target`, desde GitHub) y dale un **link compartible** que abra sin iniciar sesión (`get_access_to_vercel_url`). Solo pasa a producción (`target: "production"`) cuando él diga **"publica"**.
  - No le narres cada paso ni le muestres capturas o archivos: haz el trabajo y entrégale **solo el link** con una o dos líneas.
- **Si en tu sesión NO hay conector de Vercel de la cuenta NetVision Agency** (por ejemplo, el dueño trabaja desde otro computador con otra cuenta de Vercel): publica solo con GitHub. El proyecto de Vercel está conectado al repositorio, entonces:
  - Trabaja en la rama `pruebas` (créala desde `main` si no existe) y haz push. Vercel crea solo la versión de prueba. El link aparece en el estado del commit en GitHub (`gh api repos/mathiassalazarjara-cmd/tumatrimonio.co.com/commits/<sha>/status` o los deployments del repo). Para abrirlo, el dueño tiene que tener la sesión de Vercel abierta en el navegador.
  - Cuando el dueño diga **"publica"**, une `pruebas` en `main` y haz push. Vercel publica solo en www.tumatrimonio.com.co. Verifica con `curl` que el dominio muestre el cambio.
  - Nunca hagas push directo a `main` sin que él diga "publica": todo lo que llega a `main` sale en vivo.
- **Todos** los números de la web (teléfono, WhatsApp, formularios) son el **321 739 6623** (`573217396623`). El 300 442 74 28 ya no se usa.
