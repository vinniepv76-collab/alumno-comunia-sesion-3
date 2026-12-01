# E3 · Tu propio MCP (10 + 45 minutos)

> **Vas a configurar tu propio servidor MCP a partir de una plantilla. Elegirás qué datos consulta, qué herramientas ofrece y qué reglas aplica. Después comprobarás que tu agente lo utiliza correctamente.**

## Parte 1 · La API, en tu navegador (10 minutos)

Abre esta dirección:

https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/65349?tv=3:283910&tv=18:454&tv=115:4&nult=4

Es la tasa de paro de la provincia de Alicante/Alacant en los últimos cuatro trimestres (INE). Cambia `nult=4` por `nult=8` y recarga. Después abre la tabla oficial (https://www.ine.es/jaxiT3/Tabla.htm?t=65349) y **comprueba tres valores**: ¿coinciden?

**Una API permite consultar un servicio. Un MCP ofrece herramientas a tu agente: por dentro pueden consultar una API, leer una tabla o buscar en documentos. Ahora vas a configurar uno que lee una tabla de trabajo.**

## Parte 2 · Tu propio MCP (45 minutos)

La plantilla está en `mcp-propio/`:

| Archivo | Qué es |
|---|---|
| `servidor.py` | El servidor. Ya sabe buscar, filtrar por fechas, sumar, agrupar y ordenar. No hace falta tocarlo. Sin paquetes adicionales; necesita Python. |
| `config.json` | Qué tabla lee, qué herramientas ofrece y qué reglas aplica. **Esto es lo que tú cambias.** |
| `datos/` | Tablas de ejemplo (ficticias): facturas, documentación de subcontratas, incorporaciones, seguimientos comerciales y piezas de comunicación. |

Este MCP **lo arranca tu agente en tu ordenador**: no se añade pegando una URL, como los de E1. Ya está configurado en `.mcp.json` (Claude Code) y `.vscode/mcp.json` (VS Code); solo tienes que aprobar `mi-mcp`.

**En Codex** hay que registrarlo una vez, porque Codex no lee esos archivos:

> Registra en Codex el servidor MCP local mi-mcp. Se arranca con el comando python3 y como argumento la ruta absoluta de mcp-propio/servidor.py de esta carpeta (usa codex mcp add). Enséñame el comando antes de ejecutarlo.

Después refresca Codex o abre una conversación nueva y comprueba con `/mcp` que `mi-mcp` sale como «Habilitado». El registro guarda la ruta completa de la carpeta: si después la mueves o le cambias el nombre, vuelve a registrarlo. Si el agente ejecuta el servidor a mano desde la terminal en lugar de usarlo como herramienta, es que aún no lo tiene cargado. Necesita Python: si no arranca, pide a tu agente «comprueba qué ejecutable de Python funciona en mi equipo y ajusta mi-mcp».

### Nivel A · Todos con el caso de finanzas

1. **Comprueba que está conectado:**

   > ¿Qué herramientas te da el servidor mi-mcp? Explícame cada una en una línea.

2. **Pregunta:**

   > Usa mi-mcp: ¿qué facturas pendientes vencen próximamente y cuál es su importe total? Separa cobros (emitidas) y pagos (recibidas). Dime también la fecha de referencia y la regla que ha aplicado.

   Apunta el resultado: cuántas facturas y el importe total. Ojo: ese total **suma cobros y pagos**; no es lo que te deben ni un saldo de tesorería.

3. **Cambia una regla.** Abre `mcp-propio/config.json`, busca `"horizonte_dias": 7` dentro de `proximos_vencimientos` y cámbialo por `30`. Guarda. (También puedes pedírselo a tu agente.)

4. **Repite exactamente la misma pregunta del paso 2.** No hace falta reiniciar nada: el servidor lee las reglas en cada consulta. Si tu agente responde de memoria sin volver a usar la herramienta, dile «vuelve a consultar mi-mcp».

5. **Comprueba contra la tabla.** Abre `mcp-propio/datos/facturas.csv` con Excel. ¿Salen las facturas que deben salir? ¿Por qué no aparece F-2026-106, si vence el 7 de diciembre?

**Evidencia:** el cambio en `config.json`, las dos respuestas (antes y después) y tu comprobación con el CSV.

### Nivel B · Tu ámbito

Elige el caso más cercano a tu trabajo:

| Caso | Tabla | Herramientas |
|---|---|---|
| `obra` | Documentación de subcontratas (CAE) | `documentos_caducados`, `caducan_pronto`, `pendientes_por_empresa` |
| `rrhh` | Incorporaciones | `altas_proximas`, `documentacion_pendiente` |
| `organizacion` | Seguimientos comerciales y tareas | `seguimientos_proximos`, `seguimientos_atrasados`, `pendientes_por_responsable` |
| `comunicacion` | Piezas publicadas y guía de marca | `buscar_piezas`, `interacciones_por_canal`, `guia_de_marca` |

> En mcp-propio/config.json cambia "caso" a "[obra]". Explícame qué herramientas tendré y qué regla aplica cada una. No cambies nada más.

Cambiar de caso cambia la lista de herramientas, así que **hay que reconectar `mi-mcp`** (en Claude Code: `/mcp`, elige mi-mcp y reconectar; en VS Code: lista de servidores MCP, reiniciar). Después haz una pregunta de tu trabajo y **comprueba tres registros** contra el CSV.

¿Te atreves con tu propia tabla? Mira `mcp-propio/LEEME.md`.

**Evidencia:** la pregunta, la respuesta y los tres registros comprobados.

### Nivel C · Tu MCP más uno público

Combina tu servidor con uno de E1 en un mismo encargo, por tema o territorio. **Antes de empezar**, cambia `"caso"` al que vayas a usar y reconecta `mi-mcp` (en Codex, refresca o abre una conversación nueva); comprueba con `/mcp` que salen sus herramientas. Por ejemplo:

> Usa mi-mcp (caso organizacion) para ver qué clientes tienen seguimientos esta semana y, con el servidor subvenciones, busca ayudas abiertas para su sector y su municipio (columnas sector y municipio). Prepara un informe de una página e indica, junto a cada dato, de qué fuente sale.

> Usa mi-mcp (caso comunicacion): lee la guía de marca y las piezas con más interacciones, y redacta un borrador de publicación para LinkedIn sobre ayudas a la eficiencia energética usando el servidor subvenciones. No lo publiques: lo reviso yo.

O combínalo con tu correo, conectado en la sesión 2 (antes, cambia `"caso"` a `"obra"` y reconecta):

> Usa mi-mcp con el caso obra: para cada subcontrata con documentación caducada o pendiente, prepara un correo con lo que le falta y la fecha, y déjalo en borrador en mi correo. No envíes nada: los reviso yo.

Los clientes de las tablas son **ficticios**: no busques sus nombres en BORME ni saques conclusiones de que no aparezcan.

**Evidencia:** el informe o borrador, con la fuente de cada dato.
