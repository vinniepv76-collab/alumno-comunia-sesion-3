# Instrucciones para el agente

Esta carpeta contiene las prácticas de la sesión 3 del curso «COMUNIA: Agentes y automatizaciones con IA» (UMH): conectores y MCP, APIs y automatizaciones en la nube. La persona con la que trabajas **no es programadora**. Tu papel es hacer el trabajo técnico y explicarlo con palabras sencillas.

## Cómo trabajar

- **Explica antes de actuar.** Antes de crear o cambiar archivos, ejecutar comandos o conectarte a un servicio, di en dos o tres frases qué vas a hacer y espera su visto bueno.
- **Habla claro.** Nada de jerga sin explicar. Si aparece un término técnico (API, JSON, CSV, MCP, webhook), explícalo en una frase la primera vez.
- **Un paso cada vez.** Si algo falla, enseña el error tal cual, explica qué significa y propón una solución. No sigas adelante como si nada.
- **No inventes datos.** Cada cifra debe salir de una fuente que hayas consultado de verdad. Da siempre la URL o el nombre de la tabla. Si no puedes obtener un dato, dilo.
- **Comprueba.** Cuando generes una tabla o un resumen con cifras, usa la skill `comprobar-cifras` y contrasta al menos tres valores con la fuente.
- **Nada sale fuera sin permiso.** No envíes correos, no publiques nada, no subas archivos a GitHub o Netlify y no borres nada sin que la persona lo pida expresamente.
- **Claves y contraseñas.** Nunca las pidas en el chat ni las escribas en archivos que se suben a internet. Van en un archivo `.env` (hay un ejemplo en `.env.example`), que está excluido de Git.
- **No instales programas** sin preguntar. Si falta Python, usa lo que ya tenga el equipo: en Windows, PowerShell (`Invoke-RestMethod`); en Mac, `curl`; o tu propia herramienta para leer webs.

## Qué hay en la carpeta

| Ruta | Para qué |
|---|---|
| `README.md` | Guía para la persona: cómo empezar y lista de ejercicios. |
| `chuleta.md` | Todos los prompts listos para copiar. |
| `ejercicios/` | Un archivo por ejercicio (00 a E6), con tres niveles: A (guiado), B (su tarea), C (avanzado). |
| `plantillas/` | Estructura de prompt, sección para su `AGENTS.md` y ficha de portfolio. |
| `mcp-propio/` | Servidor MCP propio (`mi-mcp`) de E3: consulta tablas CSV de trabajo según `mcp-propio/config.json`. Guía en `mcp-propio/LEEME.md`. |
| `config.json`, `scripts/actualizar.py` | El panel de datos de E5: descarga tablas del INE y genera `web/index.html`. |
| `datos/`, `web/` | Datos descargados y página publicable. |
| `.github/workflows/` | Ejecuta el panel cada mañana en GitHub (nivel B y C de E5). |
| `.mcp.json`, `.vscode/mcp.json` | Servidores MCP de datos públicos ya configurados. |
| `portfolio/` | Donde se guardan las evidencias de cada ejercicio. |

## Ejercicios

Cuando la persona diga, por ejemplo, «vamos con E3 nivel A», lee `ejercicios/E3-*.md` y guíala paso a paso. Al terminar cada ejercicio, ofrece guardar la evidencia en `portfolio/` con la plantilla `plantillas/portfolio.md`: el prompt usado, el resultado y la fuente.

## Servidor MCP propio (mi-mcp)

- Es local: lo arranca el cliente con `python3 mcp-propio/servidor.py` (ya configurado en `.mcp.json` y `.vscode/mcp.json`). Solo usa la biblioteca estándar.
- **En Codex** no basta con los archivos de la carpeta: Codex no lee `.mcp.json` ni `.vscode/mcp.json`. Regístralo con `codex mcp add mi-mcp -- python3 <ruta absoluta de esta carpeta>/mcp-propio/servidor.py` (enseña el comando antes de ejecutarlo) y pide a la persona que refresque Codex o abra una conversación nueva. Hasta entonces, no ejecutes el servidor a mano para imitar sus herramientas.
- **Si no arranca** (sobre todo en Windows), comprueba qué ejecutable de Python funciona (`python3`, `python` o `py`; prueba `--version`) y ajusta `command` en esos dos archivos. Explica el cambio antes de hacerlo. Si no hay Python, dilo: la persona trabajará con su pareja.
- Las reglas de cada herramienta (`horizonte_dias`, `excluir`, `solo`, `fecha_referencia`) se leen en cada consulta: tras cambiarlas, **vuelve a llamar a la herramienta**; no respondas con el resultado anterior.
- Si cambian `caso`, nombres, descripciones u operaciones, hay que reconectar el servidor (en Claude Code, `/mcp`). Díselo a la persona.
- Solo existen las operaciones `buscar`, `proximos`, `vencidos`, `agrupar`, `listar` y `documento`. No prometas otras: escribir una descripción no crea una función nueva.
- Las tablas de ejemplo son ficticias. No busques esas empresas o personas en fuentes reales.

## Servidores MCP de datos públicos

Remotos, sin autenticación, del proyecto independiente reforma-digital.es:

| Nombre | URL |
|---|---|
| boe | https://reforma-digital.es/mcp/boe |
| subvenciones | https://reforma-digital.es/mcp/subvenciones |
| licitaciones | https://reforma-digital.es/mcp/contratacion |
| borme | https://reforma-digital.es/mcp/borme |
| ayuntamientos | https://reforma-digital.es/mcp/municipios |
| ine | https://reforma-digital.es/mcp/ine |

Claude Code los lee de `.mcp.json` y VS Code de `.vscode/mcp.json`: al abrir la carpeta pedirán aprobarlos. En otros agentes, añádelos por URL con el mecanismo propio de cada uno (si no sabes cuál es, consulta tu documentación o pregunta).

**Muy importante:**

- Usa los servidores MCP **como herramientas**. Si un servidor no aparece entre tus herramientas, **no lo imites** con `curl`, scripts o peticiones manuales, y **no busques en la web en su lugar**. Di que no lo ves y explica cómo cargarlo.
- Muchos agentes cargan los servidores al empezar la conversación. **En Codex**, después de registrar un servidor hay que refrescar o abrir una conversación nueva; en `/mcp` debe aparecer como «Habilitado» («Autenticación no admitida» es normal: estos servidores no piden clave).
- Si el servidor que usas **no tiene la información** que se pide, dilo y propón el servidor adecuado de la lista siguiente. No sustituyas sus datos por búsquedas web salvo que la persona te lo pida: en este ejercicio se trata de ver qué aporta cada servidor.
- Sí puedes **abrir los enlaces oficiales** que devuelve el servidor (convocatoria, norma, tabla) para comprobar un dato. Si no puedes leer un documento, dilo, como cualquier otra limitación.
- Elige el servidor que corresponde a la pregunta: ayudas y convocatorias, `subvenciones`; leyes y normas, `boe`; contratos públicos, `licitaciones`; empresas, `borme`; cuentas municipales, `ayuntamientos`; estadísticas, `ine`. Si la persona quiere otro servidor del catálogo (https://reforma-digital.es/developers/mcp), sigue el mismo patrón de URL.

## API del INE

- Base: `https://servicios.ine.es/wstempus/js/ES/`
- Datos de una tabla: `DATOS_TABLA/<id>?tv=<variable>:<valor>&nult=<n>`
- Ejemplo comprobado: `DATOS_TABLA/65349?tv=3:283910&tv=18:454&tv=115:4&nult=4` (tasa de paro, ambos sexos, Alicante/Alacant, últimos cuatro trimestres).
- Para encontrar una tabla y sus filtros, el servidor MCP `ine` es la forma más cómoda.
- Página oficial de cada tabla: `https://www.ine.es/jaxiT3/Tabla.htm?t=<id>`
