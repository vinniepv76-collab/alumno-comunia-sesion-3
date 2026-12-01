# Ayuda · Conectar GitHub a tu agente en VS Code

Para que tu agente cree repositorios, cambie archivos y lance acciones en GitHub por ti. **No hace falta instalar Git**: el servidor MCP de GitHub trabaja directamente con tu cuenta, a través de internet.

Los nombres de los menús pueden variar un poco según tu versión de VS Code.

## 1. Cuenta de GitHub

Si no tienes, créala gratis en https://github.com/signup. Confirma tu correo.

## 2. Inicia sesión con GitHub en VS Code

1. Abajo a la izquierda, pulsa el icono de la **persona** (Cuentas).
2. Elige **Iniciar sesión con GitHub** (o «Sign in to use Copilot»).
3. Se abre el navegador: inicia sesión en GitHub y pulsa **Authorize / Autorizar**.
4. Vuelve a VS Code. Si te pregunta, acepta abrir el enlace.

Con esto tienes también **GitHub Copilot**. El plan gratuito sirve para el curso.

## 3. Comprueba que el servidor de GitHub está activo

1. Abre el chat de Copilot (icono del chat arriba o `Ctrl+Alt+I` / `Cmd+Ctrl+I` en Mac) y elige el modo **Agent**.
2. Pulsa el icono de **herramientas** (llave inglesa) junto al cuadro del chat.
3. Busca **github** (puede aparecer como `github-mcp-server`) y comprueba que está marcado.

**Si no aparece:**

1. Abre la paleta de comandos: `Ctrl+Shift+P` (`Cmd+Shift+P` en Mac).
2. Escribe **MCP: Add Server** y elige **HTTP**.
3. Pega la dirección `https://api.githubcopilot.com/mcp/` y ponle de nombre `github`.
4. Cuando te lo pida, autoriza con tu cuenta de GitHub en el navegador.

## 4. Prueba

> Usa el servidor MCP de GitHub: ¿con qué usuario estoy conectado? Lista mis cinco repositorios más recientes.

VS Code te pedirá permiso antes de usar la herramienta: elige **permitir solo esta vez** mientras aprendes.

## Cuidado

- El servidor actúa **con tu cuenta**: puede crear, modificar y borrar. Pide al agente que te confirme cada paso antes de hacerlo.
- Repositorio público = datos públicos. Nada personal ni de tu empresa.
