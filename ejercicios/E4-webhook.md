# E4 · Un webhook de prueba (15 minutos)

Con una API, tú preguntas. Con un **webhook**, el servicio te avisa cuando pasa algo: llega un formulario, entra un pago, se publica algo. Hoy ves llegar un aviso a una dirección tuya.

## Nivel A · Sigue

1. Abre https://webhook.site. Te da una **dirección única** (Your unique URL). Cópiala.
2. Pide a tu agente:

   > Envía a esta dirección [pega tu URL de webhook.site] un mensaje en formato JSON con tres campos: nombre (mi nombre de pila), curso ("COMUNIA") y mensaje ("hola desde mi agente"). Usa una petición POST. Enséñame la orden que usas.

3. Vuelve a webhook.site: verás llegar la petición con su JSON.

## Nivel B · Tu tarea

> Envía a mi dirección de webhook.site el resultado de E3 en JSON: fecha de referencia, regla aplicada, número de resultados y total.

Así es como, mañana, un flujo automático recibirá datos de otro sistema.

## Nivel C · Vuela

Un aviso de verdad salta **cuando algo cambia**. `scripts/vigilante.py` mira cada pocos segundos el último cambio de Wikipedia en español (se editan varias páginas por segundo) y avisa a tu webhook **solo si hay algo nuevo**.

> Lee scripts/vigilante.py y explícame en tres líneas qué hace. Después ejecútalo con mi dirección de webhook.site [pega tu URL], comprobando cada 10 segundos y 12 veces.

Mira webhook.site mientras funciona: irá llegando un aviso nuevo cada pocos segundos, con la página editada y la hora. Cuando no hay cambios, no se envía nada. Se para solo a los dos minutos. En Codex, acepta que el comando use internet.

Después piensa en tu trabajo: ¿qué cambio te gustaría que te avisara así? Un pago recibido, un formulario nuevo, una convocatoria publicada… Eso es lo que mañana convertiréis en disparador de un flujo.

## Evidencia

En `portfolio/`: captura de lo que llegó a webhook.site.

Aviso: webhook.site es público para quien tenga tu dirección. No envíes datos personales.
