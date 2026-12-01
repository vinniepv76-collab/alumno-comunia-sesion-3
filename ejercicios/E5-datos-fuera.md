# E5 · Datos fuera de tu equipo (30 minutos)

Las tareas de tu ordenador se paran cuando lo apagas. En la nube, un proceso descarga los datos cada mañana, guarda el historial y publica una página. Esta carpeta ya trae ese proceso: `config.json` dice qué datos; `scripts/actualizar.py` los descarga y genera `web/index.html`; `.github/workflows/actualizar.yml` lo ejecuta cada día en GitHub.

## ¿Quién actualiza tu página?

| | En tu equipo | Netlify Drop (nivel A) | GitHub + Netlify (nivel B) |
|---|---|---|---|
| **Quién la actualiza** | Tú, con el script | Tú, arrastrando la carpeta | GitHub Actions |
| **Cuándo** | Cuando ejecutas el script | Cada vez que la subes | Cada mañana, sola |
| **Quién la ve** | Solo tú | Cualquiera con el enlace | Cualquiera, con historial |

Netlify Drop publica una **foto fija**: para actualizarla hay que volver a subirla. En el nivel B hay dos piezas: **GitHub Actions** ejecuta el script cada mañana y guarda el cambio con su historial, y **Netlify** solo publica cuando el repositorio cambia. Solo esa forma funciona sin ti.

## Nivel A · Sin GitHub

1. Ve la página tal como viene: abre `web/index.html` con tu navegador (doble clic).
2. Pide a tu agente:

   > Lee config.json y scripts/actualizar.py y explícame en cinco líneas qué hacen. Después cambia config.json para que el panel muestre [una tabla del INE de mi interés; usa el servidor MCP ine para encontrarla], ejecuta el script y abre web/index.html. Si no hay Python en mi equipo, dímelo antes de hacer nada.

   Los datos del panel los descarga el script directamente de la API oficial del INE; el servidor MCP solo sirve para encontrar la tabla y sus filtros. Para comprobarlos, abre la tabla en la web del INE (`https://www.ine.es/jaxiT3/Tabla.htm?t=<número>`) y compara un valor.

> **Nota.** El servidor `ine` de esta carpeta es de un proyecto independiente. El INE tiene uno oficial (https://github.com/es-ine/mcp), más estricto: obliga al agente a seguir cinco pasos y da la fuente de cada dato. Hoy hay que instalarlo en tu ordenador (Python 3.11 o superior y la herramienta `uv`). Cuando el INE lo publique en internet, se conectará pegando una URL, como los de E1. Nivel C: si tu equipo lo permite, pide a tu agente que te guíe para instalarlo y compara las dos respuestas.

3. **Publicar (opcional):** en https://app.netlify.com/drop arrastra la carpeta `web`. Te da una dirección que puedes abrir desde el móvil.

## Nivel B · Con GitHub, desde el navegador

1. En el repositorio del curso, pulsa **Use this template › Create a new repository**. Ponle nombre y déjalo **público**.
2. En tu copia, abre `config.json`, pulsa el lápiz (Edit), cambia `titulo` y, si quieres, la fuente. Pulsa **Commit changes**.
3. Ve a la pestaña **Actions › Actualizar datos › Run workflow**. En un minuto verás un nuevo cambio en `datos/` con los datos de hoy.
4. A partir de mañana se ejecutará solo cada día a las 8:00 (hora peninsular en invierno). En la pestaña **Commits** verás el historial: cada cambio en los datos queda guardado.
5. **Publicar (opcional):** en Netlify, «Add new site › Import an existing project» y elige tu repositorio. El archivo `netlify.toml` ya le dice que publique la carpeta `web`.

### Nivel B, con tu agente en lugar de la web

Si usas VS Code con Copilot (o un agente con el servidor MCP de GitHub conectado), deja que el agente haga los pasos 1 a 3 y tú solo los apruebas. ¿No lo tienes conectado? Sigue la [ayuda para conectar GitHub](ayuda-github-mcp.md).

> Usa el servidor MCP de GitHub. Crea en mi cuenta un repositorio público llamado mi-panel a partir de la plantilla miguelcarvajal/comunia-sesion3. Después cambia el título en config.json por «[mi título]», lanza la acción «Actualizar datos» y dime si ha terminado bien. Pídeme confirmación antes de cada paso que cree o modifique algo.

Si el agente no puede crear un repositorio desde una plantilla, te propondrá otro camino (una copia o subir los archivos): revísalo antes de aceptar.

## Nivel C · Vuela

> **Objetivo:** cada día a las 8:00, descarga [datos] y añádelos al panel.
> **Repositorio:** adapta config.json y scripts/actualizar.py; no cambies el workflow salvo el horario.
> **Web:** añade a la página [un gráfico de líneas / una tabla comparativa].
> **Publica:** explícame paso a paso cómo conectarlo con Netlify. No subas nada sin mi permiso.

## Evidencia

En `portfolio/`: la tabla (`datos/*.csv`) y el enlace a tu página o a tu repositorio.

Recuerda: repositorio público = datos públicos.
