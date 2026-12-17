"""Solución del laboratorio 1 de la sesión 2: tipo de cambio con la API del BCRP."""
import json
import sys
import time
from datetime import date, timedelta
from pathlib import Path
from statistics import mean

import requests

URL = "https://estadisticas.bcrp.gob.pe/estadisticas/series/api"
REINTENTABLES = {429, 500, 502, 503, 504}
EJEMPLO = Path(__file__).resolve().parents[1] / "datos" / "bcrp_PD04638PD_2026-11.json"


def get_json(url: str, intentos: int = 3, timeout: float = 10):
    for n in range(1, intentos + 1):
        try:
            r = requests.get(url, timeout=timeout)
            if r.status_code not in REINTENTABLES:
                r.raise_for_status()   # 4xx: falla a la primera
                return r.json()
            error = f"HTTP {r.status_code}"
        except (requests.Timeout, requests.ConnectionError) as e:
            error = e
        if n == intentos:
            raise RuntimeError(f"{n} intentos fallidos: {error}")
        espera = 2 ** (n - 1)
        print(f"Intento {n} fallido ({error}); espero {espera} s")
        time.sleep(espera)


def serie_desde_json(datos: dict) -> list[tuple[str, float]]:
    out = []
    for p in datos.get("periods", []):
        try:
            out.append((p["name"], float(p["values"][0])))
        except (ValueError, IndexError):
            continue        # "n.d." u otros periodos sin dato
    return out


def obtener_serie(codigo: str, desde: str, hasta: str, base: str = URL) -> list[tuple[str, float]]:
    return serie_desde_json(get_json(f"{base}/{codigo}/json/{desde}/{hasta}"))


def convertir(monto_usd: float, tc: float) -> float:
    return round(monto_usd * tc, 2)


if __name__ == "__main__":
    hoy = date.today()
    try:
        serie = obtener_serie("PD04638PD", str(hoy - timedelta(days=30)), str(hoy))
    except Exception as e:   # sin red: archivo de ejemplo (noviembre de 2026)
        print("Sin acceso al BCRP, uso el ejemplo:", type(e).__name__)
        serie = serie_desde_json(json.loads(EJEMPLO.read_text(encoding="utf-8")))
    vals = [v for _, v in serie]
    print(f"{len(vals)} días; media {mean(vals):.4f} min {min(vals):.4f} max {max(vals):.4f}")
    print("US$ 1,500 =", convertir(1500, vals[-1]), "soles")
    for prueba, args in [("serie inventada", ("XX999999", "2026-11-01", "2026-11-06")),
                         ("sin red", ("PD04638PD", "2026-11-01", "2026-11-06", "http://127.0.0.1:9"))]:
        try:
            r = obtener_serie(*args)
            print(prueba, "->", r)
        except Exception as e:
            print(f"{prueba}: error controlado -> {type(e).__name__}: {str(e)[:90]}", file=sys.stderr)
