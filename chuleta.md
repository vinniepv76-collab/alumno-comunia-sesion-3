# Chuleta: todo lo que vas a pegar

Copia, cambia lo que va entre [corchetes] y pega en tu agente.

## Para empezar

> Lee AGENTS.md y README.md y explícame en cinco líneas qué hay en esta carpeta y qué vamos a hacer hoy. No cambies nada.

> ¿Qué servidores MCP tienes disponibles ahora mismo? Para cada uno, dime en una línea para qué sirve.

> Vamos con [E3] nivel [A]. Lee el ejercicio y guíame paso a paso.

## Direcciones

| Qué | Dirección |
|---|---|
| API del INE (paro, Alicante) | https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/65349?tv=3:283910&tv=18:454&tv=115:4&nult=4 |
| Tabla en la web del INE | https://www.ine.es/jaxiT3/Tabla.htm?t=65349 |
| Catálogo de MCP de datos públicos | https://reforma-digital.es/developers/mcp |
| Subvenciones | https://reforma-digital.es/mcp/subvenciones |
| Licitaciones | https://reforma-digital.es/mcp/contratacion |
| BOE | https://reforma-digital.es/mcp/boe |
| BORME | https://reforma-digital.es/mcp/borme |
| Ayuntamientos | https://reforma-digital.es/mcp/municipios |
| INE (por MCP) | https://reforma-digital.es/mcp/ine |
| Webhook de prueba | https://webhook.site |
| Publicar una carpeta | https://app.netlify.com/drop |

## E1 · Preguntas por perfil

Nombra siempre el servidor. Si tu agente usa la web o `curl` en su lugar, no lo tiene cargado: en Codex, refresca o abre una conversación nueva y comprueba con `/mcp`.

> Usa el servidor subvenciones: ¿qué ayudas para pymes de la Comunitat Valenciana están abiertas ahora? Dame plazo y enlace.

> Usa el servidor licitaciones: ¿qué licitaciones de obra se han publicado hoy en la provincia de Alicante? Si no hay, revisa más páginas hacia atrás.

> Usa el servidor boe: ¿qué dice el texto vigente del Estatuto de los Trabajadores sobre el periodo de prueba? Cita el artículo y el enlace.

> Usa el servidor ayuntamientos: ¿cuál es la deuda viva del Ayuntamiento de [Elche] y cuánto tarda en pagar a sus proveedores?

## E2 · Briefing (camino web)

> **Fuentes:** mi calendario de hoy y el correo de las últimas 24 horas.
> **Tarea:** prepara mi briefing: reuniones, pendientes y urgencias.
> **Formato:** tres bloques, diez líneas como máximo, con enlace a cada correo.
> **Límite:** no respondas ni muevas nada: solo lee y resume.

## E2 · Briefing (camino carpeta)

> Usa los servidores MCP subvenciones y boe. Prepara un briefing en `briefing.md` con dos bloques: (1) las cinco convocatorias de ayudas abiertas más recientes relacionadas con [eficiencia energética], con plazo y enlace; (2) las tres disposiciones del BOE de hoy que más pueden interesar a una pyme, con enlace. Diez líneas por bloque como máximo. Si un dato no aparece, escribe [FALTA].

## E3 · Tu propio MCP

Parte 1, en el navegador: la URL del INE de la tabla de direcciones. Cambia `nult=4` por `nult=8` y comprueba tres valores en la tabla oficial.

> ¿Qué herramientas te da el servidor mi-mcp? Explícame cada una en una línea.

> Usa mi-mcp: ¿qué facturas pendientes vencen próximamente y cuál es su importe total? Separa cobros (emitidas) y pagos (recibidas). Dime también la fecha de referencia y la regla que ha aplicado.

Ahora cambia `"horizonte_dias": 7` por `30` en `mcp-propio/config.json`, guarda y repite **la misma** pregunta. Si responde de memoria: «vuelve a consultar mi-mcp».

> En mcp-propio/config.json cambia "caso" a "[obra / rrhh / organizacion / comunicacion]". Explícame qué herramientas tendré y qué regla aplica cada una. No cambies nada más.

(Después, reconecta mi-mcp.)

> Usa mi-mcp (caso organizacion) para ver qué clientes tienen seguimientos esta semana y, con el servidor subvenciones, busca ayudas abiertas para su sector y su municipio (columnas sector y municipio). Prepara un informe de una página e indica, junto a cada dato, de qué fuente sale.

> Usa mi-mcp (caso comunicacion): lee la guía de marca y las piezas con más interacciones, y redacta un borrador de publicación para LinkedIn sobre ayudas a la eficiencia energética usando el servidor subvenciones. No lo publiques: lo reviso yo.

> Registra en Codex el servidor MCP local mi-mcp. Se arranca con el comando python3 y como argumento la ruta absoluta de mcp-propio/servidor.py de esta carpeta (usa codex mcp add). Enséñame el comando antes de ejecutarlo.

(Solo en Codex. Después, refresca y comprueba con `/mcp`.)

> Usa mi-mcp con el caso obra: para cada subcontrata con documentación caducada o pendiente, prepara un correo con lo que le falta y la fecha, y déjalo en borrador en mi correo. No envíes nada: los reviso yo.

(Antes, cambia `"caso"` a `"obra"` en `mcp-propio/config.json` y reconecta mi-mcp.)

> Si mi-mcp no arranca: comprueba qué ejecutable de Python funciona en mi equipo y ajusta mi-mcp en .mcp.json y .vscode/mcp.json. Explícame el cambio antes de hacerlo.

## E4 · Webhook

> Envía a esta dirección [tu URL de webhook.site] un mensaje en formato JSON con tres campos: nombre, curso ("COMUNIA") y mensaje ("hola desde mi agente"). Usa una petición POST. Enséñame la orden que usas.

## E4 · Vigilante (nivel C)

> Lee scripts/vigilante.py y explícame en tres líneas qué hace. Después ejecútalo con mi dirección de webhook.site [pega tu URL], comprobando cada 10 segundos y 12 veces.

## E5 · Panel

> Lee config.json y scripts/actualizar.py y explícame en cinco líneas qué hacen. Después cambia config.json para que el panel muestre [una tabla del INE de mi interés; usa el servidor MCP ine para encontrarla], ejecuta el script y abre web/index.html. Si no hay Python en mi equipo, dímelo antes de hacer nada.

## E5 · Con el MCP de GitHub

> Usa el servidor MCP de GitHub. Crea en mi cuenta un repositorio público llamado mi-panel a partir de la plantilla miguelcarvajal/comunia-sesion3. Después cambia el título en config.json por «[mi título]», lanza la acción «Actualizar datos» y dime si ha terminado bien. Pídeme confirmación antes de cada paso que cree o modifique algo.

¿No tienes GitHub conectado? `ejercicios/ayuda-github-mcp.md`.

## E6 · Tu harness

> Lee plantillas/seccion-agents.md. Con lo que hemos hecho hoy, propón una sección nueva para mi AGENTS.md: qué conectores y servidores MCP uso, qué permiso tiene cada uno, qué fuentes de datos consulto y cómo compruebo las cifras. Enséñamela antes de guardarla.

## Comprobar y guardar

> Comprueba tres cifras de lo que me has dado contra la fuente original y enséñame la tabla de comprobación.

> Guarda la evidencia de este ejercicio en portfolio/ con la plantilla plantillas/portfolio.md.
