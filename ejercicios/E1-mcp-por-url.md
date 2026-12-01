# E1 · Un MCP para todos (15 minutos)

En la sesión 2 viste que TickTick se conecta pegando una URL: es un servidor MCP **remoto**. Hoy haces lo mismo con datos públicos de España. No hace falta cuenta ni clave.

## Los servidores

| Para | Nombre | URL |
|---|---|---|
| Ayudas y subvenciones | subvenciones | https://reforma-digital.es/mcp/subvenciones |
| Contratos públicos | licitaciones | https://reforma-digital.es/mcp/contratacion |
| Leyes y normas vigentes | boe | https://reforma-digital.es/mcp/boe |
| Empresas (altas, cargos, concursos) | borme | https://reforma-digital.es/mcp/borme |
| Cuentas de cada ayuntamiento | ayuntamientos | https://reforma-digital.es/mcp/municipios |
| Estadísticas oficiales | ine | https://reforma-digital.es/mcp/ine |

**Elige el servidor según la pregunta.** Si preguntas por ayudas al servidor `boe`, no encontrará convocatorias: eso está en `subvenciones`.

> **Nota.** El servidor `ine` de esta carpeta es de un proyecto independiente. El INE tiene uno oficial (https://github.com/es-ine/mcp), más estricto: obliga al agente a seguir cinco pasos y da la fuente de cada dato. Hoy hay que instalarlo en tu ordenador (Python 3.11 o superior y la herramienta `uv`). Cuando el INE lo publique en internet, se conectará pegando una URL, como los de este ejercicio. Nivel C: si tu equipo lo permite, pide a tu agente que te guíe para instalarlo y compara las dos respuestas.

Hay más en el catálogo: https://reforma-digital.es/developers/mcp. Es un proyecto independiente y experimental: comprueba siempre la fuente que te devuelve.

## Nivel A · Sigue

1. **Elige uno** de la tabla.
2. **Añádelo:**
   - En esta carpeta (Claude Code, VS Code): ya están configurados; solo apruébalos.
   - En la web de Claude: Ajustes › Conectores › Añadir conector personalizado › pega la URL, sin autenticación.
   - En ChatGPT: hace falta activar el modo desarrollador.
   - En **Codex**: pídele «Registra el servidor MCP remoto [nombre] con la URL [URL]». Después **refresca Codex o abre una conversación nueva** y escribe `/mcp`: el servidor debe salir como «Habilitado» («Autenticación no admitida» es normal).
   - En otro agente: pídele «Añade el servidor MCP remoto [nombre] con la URL [URL]» y, si no lo ve enseguida, abre una conversación nueva.
   - **Si el agente se pone a usar la web o `curl`**, es que no tiene cargado el servidor: detenlo y vuelve al paso anterior.
3. **Pregunta** nombrando el servidor, para que el agente use su herramienta («Usa el servidor subvenciones…»). Por ejemplo:
   - Gestión: «Usa el servidor subvenciones: ¿qué ayudas para pymes de la Comunitat Valenciana están abiertas ahora? Dame plazo y enlace.»
   - Obra: «Usa el servidor licitaciones: ¿qué licitaciones de obra se han publicado hoy en la provincia de Alicante?»
   - RR. HH.: «Usa el servidor boe: ¿qué dice el texto vigente del Estatuto de los Trabajadores sobre el periodo de prueba? Cita el artículo.»
4. **Abre el enlace de la fuente** que te devuelve y comprueba que dice lo mismo.

Aviso: licitaciones solo lee lo publicado en las últimas horas. Si no sale nada, pide «revisa más páginas hacia atrás».

## Evidencia

En `portfolio/`: captura del servidor conectado, tu pregunta y la respuesta con su fuente.
