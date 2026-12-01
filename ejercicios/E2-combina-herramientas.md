# E2 · Combina tus herramientas (30 minutos)

En la sesión 2 conectaste tu correo y programaste una tarea. Ahora el agente **cruza dos fuentes** en un mismo encargo.

Hay dos caminos. Elige el que te funcione:

- **En la web o la app** (Claude, ChatGPT, Copilot): con los conectores de correo y calendario que ya activaste.
- **En esta carpeta**: con dos servidores MCP de datos públicos. No necesitas conectar nada personal.

## Nivel A · Sigue

**Camino web** (prompt `briefing` de la presentación):

> **Fuentes:** mi calendario de hoy y el correo de las últimas 24 horas.
> **Tarea:** prepara mi briefing: reuniones, pendientes y urgencias.
> **Formato:** tres bloques, diez líneas como máximo, con enlace a cada correo.
> **Límite:** no respondas ni muevas nada: solo lee y resume.

**Camino carpeta:**

> Usa los servidores MCP subvenciones y boe. Prepara un briefing en `briefing.md` con dos bloques: (1) las cinco convocatorias de ayudas abiertas más recientes relacionadas con [eficiencia energética], con plazo y enlace; (2) las tres disposiciones del BOE de hoy que más pueden interesar a una pyme, con enlace. Diez líneas por bloque como máximo. No inventes nada: si un dato no aparece, escribe [FALTA].

## Nivel B · Tu tarea

Cambia las fuentes y el tema por los de la tarea que elegiste en la sesión 1. Después **fija el permiso de cada herramienta** que use:

| Acción | Permiso |
|---|---|
| Leer (buscar correos, consultar la agenda, consultar datos) | Permitir siempre |
| Escribir o enviar (borradores, eventos, mensajes) | Con aprobación |
| Borrar | Bloqueado |

En Claude: Ajustes › Conectores › cada herramienta. En VS Code o Claude Code, el agente te pide permiso la primera vez: elige según la tabla.

## Nivel C · Vuela

Suma a tu briefing un servidor de datos públicos de E1 (por ejemplo, «ayudas nuevas de mi sector» junto al correo y la agenda) y comprueba que cada dato lleva su fuente.

Si quieres que se repita cada mañana, puedes programarlo en tu app como en la sesión 2. Es opcional: lo de que funcione sin ti lo vemos en E5.

## Evidencia

En `portfolio/`: el prompt, el resultado y qué permiso diste a cada herramienta y por qué.
