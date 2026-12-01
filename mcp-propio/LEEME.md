# mi-mcp: cómo se configura

Todo se decide en `config.json`. El servidor (`servidor.py`) no hace falta tocarlo.

## Estructura

```json
{
  "caso": "finanzas",                 // qué caso está activo
  "fecha_referencia": "2026-12-01",   // fecha «de hoy» para los cálculos; null = la fecha real
  "casos": {
    "finanzas": {
      "tabla": "datos/facturas.csv",  // tabla CSV con encabezados en la primera fila
      "herramientas": [ ... ]
    }
  }
}
```

## Cada herramienta

| Campo | Qué hace | Se aplica |
|---|---|---|
| `nombre` | Cómo la llama el agente (sin espacios ni tildes). | Al reconectar |
| `descripcion` | Cuándo y para qué usarla. **Es un prompt**: el agente decide con esto si la usa. | Al reconectar |
| `operacion` | Qué hace: `buscar`, `proximos`, `vencidos`, `agrupar`, `listar` o `documento`. | Al reconectar |
| `columna_fecha` | Columna con la fecha (formato AAAA-MM-DD) para `proximos` y `vencidos`. | En la siguiente consulta |
| `horizonte_dias` | Plazo de `proximos`. | En la siguiente consulta |
| `excluir` / `solo` | Filtros por columna: `{"estado": ["pagada"]}`. | En la siguiente consulta |
| `agrupar_por`, `sumar` | Para `agrupar`: por qué columna y qué suma (sin `sumar`, cuenta registros). | En la siguiente consulta |
| `total_de` | Columna numérica que se suma al final del resultado. | En la siguiente consulta |
| `nota_total` | Explica qué significa ese total (por ejemplo, si mezcla cobros y pagos). | En la siguiente consulta |
| `columnas` | Para `buscar`: en qué columnas busca el texto. | En la siguiente consulta |
| `archivo` | Para `documento`: el texto que devuelve (una guía, un procedimiento). | En la siguiente consulta |

«Al reconectar»: la lista de herramientas la guarda tu agente al conectarse; si cambias esto, reconecta `mi-mcp`.

## Con tu propia tabla

1. Exporta tu tabla a CSV (en Excel: Guardar como › CSV UTF-8). **Solo datos ficticios o anonimizados.**
2. Pide a tu agente:

   > Copia mi tabla [ruta] a mcp-propio/datos/ y adáptala: fechas en formato AAAA-MM-DD e importes con punto decimal. Después añade a config.json un caso nuevo llamado "mio" con dos herramientas que respondan a estas preguntas: [tus preguntas]. Usa solo las operaciones que existen. Enséñame el cambio antes de guardarlo.

3. Cambia `"caso"` a `"mio"`, reconecta `mi-mcp` y comprueba tres registros contra tu CSV.
