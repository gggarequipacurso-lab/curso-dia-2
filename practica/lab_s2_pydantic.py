"""Solución del laboratorio 2 de la sesión 2: de la respuesta JSON a objetos tipados."""
import json

from pydantic import BaseModel, Field, ValidationError

from tipo_cambio import EJEMPLO, URL, get_json


class Observacion(BaseModel):
    fecha: str
    valor: float = Field(gt=0)


class SerieTC(BaseModel):
    nombre: str
    observaciones: list[Observacion]


def parsear_serie(datos: dict) -> SerieTC:
    obs = [{"fecha": p["name"], "valor": p["values"][0]}
           for p in datos["periods"] if p["values"][0] != "n.d."]
    return SerieTC(nombre=datos["config"]["series"][0]["name"], observaciones=obs)


if __name__ == "__main__":
    try:
        datos = get_json(f"{URL}/PD04638PD/json/2026-11-02/2026-11-30")
    except Exception as e:   # sin red: archivo de ejemplo (noviembre de 2026)
        print("Sin acceso al BCRP, uso el ejemplo:", type(e).__name__)
        datos = json.loads(EJEMPLO.read_text(encoding="utf-8"))
    s = parsear_serie(datos)
    print(s.nombre, "·", len(s.observaciones), "días · último:", s.observaciones[-1])
    try:
        Observacion(fecha="x", valor="-3.4")
    except ValidationError as e:
        for err in e.errors():
            print(err["loc"], err["msg"])
