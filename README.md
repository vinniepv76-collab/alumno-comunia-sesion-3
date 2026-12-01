# Prácticas de la sesión 3: conecta tus herramientas

Curso **COMUNIA: Agentes y automatizaciones con IA** (UMH) · Sesión 3 · MCP, APIs y nube

Esta carpeta es tu espacio de trabajo para la tarde. No hace falta saber programar: **tu agente hace el trabajo técnico** y tú decides, revisas y guardas las evidencias para el portfolio.

## 1. Descárgala

**Opción sencilla (sin instalar nada):**

1. En la página del repositorio en GitHub, pulsa el botón verde **Code** y después **Download ZIP**.
2. Descomprime el ZIP. Si hiciste el ejercicio E0 de la sesión 2, muévelo dentro de tu carpeta `AI-Workspace`.

**Desde VS Code (necesita Git):** así podrás recibir las correcciones que se hagan durante el curso.

1. Abre la paleta de comandos: `Cmd+Shift+P` (Mac) o `Ctrl+Shift+P` (Windows).
2. Escribe **Git: Clone** y pega la dirección del repositorio: `https://github.com/miguelcarvajal/comunia-sesion3`.
3. Elige dónde guardarlo (por ejemplo, tu carpeta `AI-Workspace`) y pulsa **Abrir** cuando te lo pregunte.
4. Para recibir cambios más adelante: icono de **control de código fuente** (barra lateral) › **Sincronizar cambios**, o la paleta de comandos › **Git: Pull**.

Si VS Code avisa de que falta Git: en Mac te propondrá instalar las herramientas de línea de comandos; en Windows, instala [Git para Windows](https://git-scm.com/download/win). Si prefieres no instalar nada, usa el ZIP.

**Si ya usas Git en la terminal:** `git clone https://github.com/miguelcarvajal/comunia-sesion3`.

**Para el nivel B de E5** necesitarás tu propia copia en GitHub: botón **Use this template › Create a new repository** (cuenta gratuita de GitHub).

## 2. Ábrela en tu agente

Abre la carpeta entera, no un archivo suelto:

| Agente | Cómo |
|---|---|
| Claude (app de escritorio, pestaña Code) o Claude Code en VS Code | Abre la carpeta. Lee `CLAUDE.md`, que remite a `AGENTS.md`. |
| Codex (app de ChatGPT o extensión de VS Code) | Abre la carpeta como proyecto. Lee `AGENTS.md`. |
| VS Code con Copilot en modo agente | Archivo › Abrir carpeta. Lee `AGENTS.md`. |
| Antigravity u OpenCode | Abre la carpeta. Leen `AGENTS.md`. |

**Permisos:** empieza en el modo de «preguntar antes de actuar», como en la sesión 2. El agente te pedirá permiso antes de crear archivos, ejecutar comandos o conectarse a un servidor.

**Primera frase para tu agente:**

> Lee AGENTS.md y README.md y explícame en cinco líneas qué hay en esta carpeta y qué vamos a hacer.

## 3. Los ejercicios

Cada ejercicio tiene tres niveles. **Nadie tiene que pasar del A**, y el A ya deja evidencia para el portfolio.

- **A · Sigue:** mismo prompt y mismos datos que la demo.
- **B · Tu tarea:** lo aplicas a la tarea que elegiste al principio del curso.
- **C · Vuela:** para quien va rápido.

| Ejercicio | Qué haces | Evidencia |
|---|---|---|
| [00 · Preparación](ejercicios/00-preparacion.md) | Compruebas que tu agente lee la carpeta y ve los servidores MCP. | Captura |
| [E1 · Un MCP para todos](ejercicios/E1-mcp-por-url.md) | Conectas un servidor de datos públicos por URL y le preguntas algo de tu trabajo. | Captura y respuesta con fuente |
| [E2 · Combina tus herramientas](ejercicios/E2-combina-herramientas.md) | Un briefing que cruza dos fuentes. | Prompt, resultado y permisos |
| [E3 · Tu propio MCP](ejercicios/E3-tu-propio-mcp.md) | Miras una API en el navegador y configuras un servidor MCP que consulta una tabla de trabajo: facturas, subcontratas, incorporaciones, seguimientos o piezas de comunicación. | Configuración cambiada, consulta y comprobación con el CSV |
| [E4 · Un webhook de prueba](ejercicios/E4-webhook.md) | Ves llegar un aviso a una dirección tuya. | Captura de lo recibido |
| [E5 · Datos fuera de tu equipo](ejercicios/E5-datos-fuera.md) | Una tabla y una página que se actualizan solas. | Tabla y enlace a la página |
| [E6 · Tu harness por escrito](ejercicios/E6-tu-harness.md) | Amplías tu `AGENTS.md` con lo de hoy. | Tu `AGENTS.md` |

Todos los prompts están juntos en la [chuleta](chuleta.md).

## 4. Las claves de las sesiones 1 y 2, que siguen valiendo

- **Un prompt claro tiene cinco partes:** rol y objetivo, salida, restricciones, contexto y validación. Plantilla en [plantillas/prompt.md](plantillas/prompt.md).
- **AGENTS.md es la memoria de tu carpeta.** Cualquier agente lo lee al empezar. Hoy lo ampliarás en E6.
- **Una skill es un procedimiento que se activa solo.** Esta carpeta trae una, `comprobar-cifras`, en `.agents/skills/` (y una copia en `.claude/skills/` para Claude Code).
- **Cinco reglas para delegar:** empieza pequeño, da los permisos justos, nada de datos sensibles, revisa lo que entrega y registra en tu portfolio.

## 5. Qué es cada cosa

| Palabra | En una frase |
|---|---|
| **MCP** | El enchufe común que deja a tu agente usar otras aplicaciones y fuentes de datos. |
| **Conector / servidor MCP** | Lo que hay al otro lado del enchufe: Outlook, el BOE, el INE… o tu propia tabla de trabajo (E3). |
| **API** | La puerta de un servicio: una dirección web a la que se piden datos con unas reglas fijas. |
| **JSON** | El formato en que responden las API: campos y valores que una máquina entiende. |
| **CSV** | Una tabla en texto que se abre con Excel. |
| **Webhook** | La API al revés: el servicio te avisa cuando pasa algo. |
| **GitHub Actions** | Un ordenador de GitHub que ejecuta tu proceso a la hora que digas, aunque el tuyo esté apagado. |
| **Harness** | Todo lo que rodea al modelo: instrucciones, herramientas, permisos y datos. |

## 6. Cuidado con

- **Claves:** nunca en el chat. Van en un archivo `.env` (mira `.env.example`), que no se sube a GitHub.
- **Datos:** usa datos públicos o de prueba. Si conectas tu correo, empieza en solo lectura.
- **Repositorio público = datos públicos.** No subas nada personal ni de tu empresa.
- **Comprueba siempre** al menos tres cifras contra la fuente.

Los servidores MCP de datos públicos los ofrece [reforma-digital.es](https://reforma-digital.es/developers/mcp), un proyecto independiente y experimental. Los datos del panel vienen de la [API del INE](https://www.ine.es/dyngs/DAB/index.htm?cid=1099).
