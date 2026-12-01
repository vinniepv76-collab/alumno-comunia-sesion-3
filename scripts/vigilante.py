"""Vigila una fuente que cambia cada pocos segundos y avisa a tu webhook cuando hay algo nuevo.

Uso:  python scripts/vigilante.py https://webhook.site/TU-DIRECCION
      python scripts/vigilante.py https://webhook.site/TU-DIRECCION --cada 5 --veces 20

Fuente: los cambios recientes de Wikipedia en español (se editan varias páginas por
segundo). Cada --cada segundos mira el último cambio; si es distinto del anterior,
envía un aviso en JSON a tu dirección. Se detiene tras --veces comprobaciones.
Solo usa la biblioteca estándar de Python: no necesita paquetes adicionales, pero sí Python.
"""

import argparse
import datetime as dt
import json
import time
import urllib.request

FUENTE = ("https://es.wikipedia.org/w/api.php?action=query&list=recentchanges"
          "&rcprop=title|timestamp|sizes|ids&rctype=edit|new&rcnamespace=0&rclimit=1&format=json")
CABECERAS = {"User-Agent": "COMUNIA-curso-UMH/1.0 (ejercicio de clase)"}


def ultimo_cambio():
    peticion = urllib.request.Request(FUENTE, headers=CABECERAS)
    with urllib.request.urlopen(peticion, timeout=20) as r:
        cambio = json.load(r)["query"]["recentchanges"][0]
    titulo = cambio["title"]
    return {
        "id": cambio["rcid"],
        "pagina": titulo,
        "tipo": "página nueva" if cambio["type"] == "new" else "edición",
        "momento": cambio["timestamp"],
        "bytes_cambiados": cambio.get("newlen", 0) - cambio.get("oldlen", 0),
        "enlace": "https://es.wikipedia.org/wiki/" + titulo.replace(" ", "_"),
    }


def avisar(webhook, datos):
    cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
    peticion = urllib.request.Request(webhook, data=cuerpo, method="POST",
                                      headers={**CABECERAS, "Content-Type": "application/json"})
    with urllib.request.urlopen(peticion, timeout=20) as r:
        return r.status


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("webhook", help="Tu dirección de webhook.site")
    p.add_argument("--cada", type=int, default=10, help="Segundos entre comprobaciones (mínimo 3)")
    p.add_argument("--veces", type=int, default=12, help="Número de comprobaciones antes de parar")
    a = p.parse_args()
    cada = max(3, a.cada)
    anterior, enviados = None, 0
    for vuelta in range(1, a.veces + 1):
        cambio = ultimo_cambio()
        hora = dt.datetime.now().strftime("%H:%M:%S")
        if cambio["id"] != anterior:
            enviados += 1
            estado = avisar(a.webhook, {"aviso": enviados, "fuente": "Wikipedia en español, cambios recientes",
                                        "detectado": hora, "cambio": cambio})
            print(f"{hora}  aviso {enviados} enviado ({estado}): {cambio['tipo']} en «{cambio['pagina']}»")
            anterior = cambio["id"]
        else:
            print(f"{hora}  sin cambios: no se envía nada")
        if vuelta < a.veces:
            time.sleep(cada)
    print(f"Terminado: {enviados} avisos en {a.veces} comprobaciones.")


if __name__ == "__main__":
    main()
