# 00 · Preparación (5 minutos)

Antes de empezar, comprueba que tu agente ve la carpeta y sus servidores.

## Pasos

1. Abre la carpeta `comunia-sesion3` entera en tu agente (mira la tabla del README).
2. Pega este prompt:

   > Lee AGENTS.md y README.md. Explícame en cinco líneas qué hay en esta carpeta y qué vamos a hacer hoy. No cambies nada.

3. Comprueba los servidores MCP:

   > ¿Qué servidores MCP tienes disponibles ahora mismo? Para cada uno, dime en una línea para qué sirve. Si no ves ninguno, explícame cómo añadirlos en tu aplicación usando AGENTS.md. Comprueba en especial que mi-mcp arranca.

   - En **Claude Code** y en **VS Code**, al abrir la carpeta aparece un aviso para aprobar los servidores de `.mcp.json` o `.vscode/mcp.json`: acéptalo.
   - En **Codex**, pide al agente que los registre (los de datos públicos por URL; `mi-mcp`, con el prompt de E3); después refresca Codex o abre una conversación nueva y comprueba con `/mcp` que salen como «Habilitado».
   - En **otros agentes**, deja que el agente te guíe para añadirlos por URL.
   - Si el agente intenta usar la web o `curl` en lugar del servidor, es que aún no lo tiene cargado.

4. **En VS Code con Copilot** puede aparecer una ventana «Keep your customizations working» que propone migrar los servidores MCP: pulsa **Ignore**. Ya están configurados.
5. Si algo no funciona, trabaja con tu pareja en la pantalla que sí funcione.

## Evidencia

Una captura de la respuesta del paso 3, guardada en `portfolio/`.
