"""Tu propio servidor MCP: herramientas de consulta sobre una tabla CSV.

Lo arranca tu agente (Claude Code, Codex, VS Code...) a partir de .mcp.json o
.vscode/mcp.json. No hay que ejecutarlo a mano. Solo usa la biblioteca estándar
de Python: no necesita paquetes adicionales, pero sí tener Python.

Qué tabla lee y qué herramientas ofrece se decide en config.json. Las reglas
(plazos, estados que se excluyen, fecha de referencia) se leen en CADA consulta:
si las cambias, la siguiente pregunta ya las aplica, sin reiniciar nada.
Si cambias nombres, descripciones o creas herramientas nuevas, hay que
reconectar el servidor desde tu agente.
"""

import csv
import datetime as dt
import json
import sys
from collections import defaultdict
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
CONFIG = CARPETA / "config.json"
VERSIONES = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]


# ---------------------------------------------------------------- datos

def leer_config():
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def caso_activo(config):
    nombre = config["caso"]
    return nombre, config["casos"][nombre]


def leer_tabla(caso):
    ruta = CARPETA / caso["tabla"]
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def fecha_referencia(config):
    valor = config.get("fecha_referencia")
    return dt.date.fromisoformat(valor) if valor else dt.date.today()


def a_fecha(texto):
    try:
        return dt.date.fromisoformat(texto.strip())
    except (ValueError, AttributeError):
        return None


def a_numero(texto):
    try:
        return float(str(texto).replace(",", "."))
    except ValueError:
        return 0.0


def aplicar_filtros(filas, herramienta):
    """excluir: {"estado": ["pagada"]}; solo: {"tipo": ["emitida"]}"""
    for col, valores in herramienta.get("excluir", {}).items():
        filas = [f for f in filas if f.get(col, "").strip().lower() not in [v.lower() for v in valores]]
    for col, valores in herramienta.get("solo", {}).items():
        filas = [f for f in filas if f.get(col, "").strip().lower() in [v.lower() for v in valores]]
    return filas


# ---------------------------------------------------------- operaciones

def op_buscar(h, filas, args, ref):
    texto = str(args.get("texto", "")).strip().lower()
    columnas = h["columnas"]
    res = [f for f in filas if texto and any(texto in f.get(c, "").lower() for c in columnas)]
    return res, f"contiene «{texto}» en {', '.join(columnas)}"


def op_proximos(h, filas, args, ref):
    col, dias = h["columna_fecha"], int(h["horizonte_dias"])
    limite = ref + dt.timedelta(days=dias)
    res = [f for f in filas if (d := a_fecha(f.get(col, ""))) and ref <= d <= limite]
    res.sort(key=lambda f: f[col])
    return res, f"{col} entre {ref.isoformat()} y {limite.isoformat()} ({dias} días)"


def op_vencidos(h, filas, args, ref):
    col = h["columna_fecha"]
    res = [f for f in filas if (d := a_fecha(f.get(col, ""))) and d < ref]
    res.sort(key=lambda f: f[col])
    return res, f"{col} anterior a {ref.isoformat()}"


def op_agrupar(h, filas, args, ref):
    """Suma una columna (o cuenta filas) por grupo, de mayor a menor."""
    grupo, suma = h["agrupar_por"], h.get("sumar")
    totales = defaultdict(float)
    for f in filas:
        totales[f.get(grupo, "")] += a_numero(f.get(suma, 0)) if suma else 1
    res = [{grupo: k, (suma or "registros"): round(v, 2)} for k, v in
           sorted(totales.items(), key=lambda kv: kv[1], reverse=True)]
    que = f"suma de {suma}" if suma else "número de registros"
    return res, f"{que} por {grupo}"


def op_listar(h, filas, args, ref):
    return filas, "todas las filas que cumplen los filtros"


def op_documento(h, filas, args, ref):
    texto = (CARPETA / h["archivo"]).read_text(encoding="utf-8")
    return [{"documento": h["archivo"], "texto": texto}], f"contenido de {h['archivo']}"


OPERACIONES = {
    "buscar": (op_buscar, {"texto": {"type": "string", "description": "Palabra o parte de un nombre que buscar."}}, ["texto"]),
    "proximos": (op_proximos, {}, []),
    "vencidos": (op_vencidos, {}, []),
    "agrupar": (op_agrupar, {}, []),
    "listar": (op_listar, {}, []),
    "documento": (op_documento, {}, []),
}


def catalogo():
    config = leer_config()
    _, caso = caso_activo(config)
    herramientas = []
    for h in caso["herramientas"]:
        _, props, req = OPERACIONES[h["operacion"]]
        herramientas.append({
            "name": h["nombre"],
            "description": h["descripcion"],
            "inputSchema": {"type": "object", "properties": props, "required": req},
            "annotations": {"readOnlyHint": True},
        })
    return herramientas


def ejecutar(nombre, args):
    config = leer_config()  # se relee en cada consulta: las reglas nuevas se aplican al momento
    nombre_caso, caso = caso_activo(config)
    h = next((x for x in caso["herramientas"] if x["nombre"] == nombre), None)
    if h is None:
        raise ValueError(f"La herramienta {nombre} no existe en el caso «{nombre_caso}». Reconecta el servidor.")
    ref = fecha_referencia(config)
    filas = [] if h["operacion"] == "documento" else aplicar_filtros(leer_tabla(caso), h)
    res, regla = OPERACIONES[h["operacion"]][0](h, filas, args, ref)
    salida = {
        "caso": nombre_caso,
        "fecha_referencia": ref.isoformat(),
        "regla_aplicada": regla,
        "excluye": h.get("excluir", {}),
        "fuente": caso.get("tabla") if h["operacion"] != "documento" else h["archivo"],
        "resultados": len(res),
        "filas": res,
    }
    if h.get("total_de") and res:
        salida["total"] = round(sum(a_numero(f.get(h["total_de"], 0)) for f in res), 2)
        if h.get("nota_total"):
            salida["que_es_el_total"] = h["nota_total"]
    return salida


# ---------------------------------------------------- protocolo MCP (stdio)

def responder(id_, resultado=None, error=None):
    msg = {"jsonrpc": "2.0", "id": id_}
    if error:
        msg["error"] = error
    else:
        msg["result"] = resultado
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def atender(msg):
    metodo, id_ = msg.get("method"), msg.get("id")
    if id_ is None:
        return  # notificaciones (initialized, cancelled...): no llevan respuesta
    if metodo == "initialize":
        pedida = msg.get("params", {}).get("protocolVersion")
        responder(id_, {
            "protocolVersion": pedida if pedida in VERSIONES else VERSIONES[0],
            "capabilities": {"tools": {"listChanged": False}},
            "serverInfo": {"name": "mi-mcp", "version": "1.0.0"},
            "instructions": "Herramientas de consulta sobre una tabla de trabajo. Cada resultado indica la fecha de referencia y la regla aplicada: cítalas en tu respuesta.",
        })
    elif metodo == "ping":
        responder(id_, {})
    elif metodo == "tools/list":
        responder(id_, {"tools": catalogo()})
    elif metodo == "tools/call":
        p = msg.get("params", {})
        try:
            salida = ejecutar(p.get("name"), p.get("arguments") or {})
            responder(id_, {"content": [{"type": "text", "text": json.dumps(salida, ensure_ascii=False, indent=1)}],
                            "isError": False})
        except Exception as e:  # el error se devuelve al agente para que lo explique
            responder(id_, {"content": [{"type": "text", "text": f"Error: {e}"}], "isError": True})
    else:
        responder(id_, error={"code": -32601, "message": f"Método no disponible: {metodo}"})


def main():
    for flujo in (sys.stdin, sys.stdout):
        flujo.reconfigure(encoding="utf-8")  # acentos correctos también en Windows
    for linea in sys.stdin:
        if linea.strip():
            try:
                atender(json.loads(linea))
            except json.JSONDecodeError:
                print("Mensaje no válido", file=sys.stderr)


if __name__ == "__main__":
    main()
