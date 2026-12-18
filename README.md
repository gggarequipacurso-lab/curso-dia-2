# Día 2 · APIs REST y estructuras de datos

Programa **Desarrollo de Agentes de IA y Automatización Inteligente** · Caja Arequipa

Hoy conectamos Python con un servicio externo (la API pública del BCRP), tratamos los fallos de red y convertimos el JSON que llega en objetos validados.

## Qué hay en este repositorio

| Archivo | Qué es |
|---|---|
| `cuaderno/codigo_sesion02.ipynb` | El código de las diapositivas, listo para ejecutar, y los laboratorios con celdas para resolverlos |
| `practica/tipo_cambio.py` | Solución del laboratorio 1: consulta del tipo de cambio con reintentos y control de errores |
| `practica/lab_s2_pydantic.py` | Solución del laboratorio 2: la respuesta del BCRP convertida en objetos de Pydantic |
| `datos/bcrp_PD04638PD_2026-11.json` | Respuesta real del BCRP de noviembre de 2026, por si no hay acceso a la API |
| `requirements_ejemplo.txt` | Todas las librerías usadas hasta hoy, con versiones fijadas |

> Este repositorio es de consulta. Tu trabajo lo haces en **tu propia carpeta**, la que creaste el día 1.

## Antes de empezar (Windows)

**1 · Descarga el material.** En esta página: **Code > Download ZIP**. Descomprímelo dentro de `C:\cursos\curso-agentes`.

**2 · Activa tu entorno** e instala lo nuevo
```
cd C:\cursos\curso-agentes
code .
.venv\Scripts\Activate.ps1
python -m pip install requests==2.34.2 pydantic==2.14.4
python -m pip freeze > requirements.txt
```

### Errores típicos
| Síntoma | Arreglo |
|---|---|
| `ConnectionError`, `ProxyError` o `SSLError` al llamar al BCRP | Es la red: usa el JSON de `datos/` y avisa al formador |
| `JSONDecodeError` con estado 200 | El código de serie no existe: el BCRP responde con una página HTML en lugar de un error HTTP |
| `ModuleNotFoundError: tipo_cambio` | Ejecuta el script desde la carpeta donde está `tipo_cambio.py` |
| `ModuleNotFoundError` de una librería | Kernel equivocado (*Select Kernel* > **Curso agentes (.venv)**) o instalada sin el `.venv` activado |
| VS Code pide instalar `ipykernel` en «Python 3.1x» (*Running cells with … requires the ipykernel package*) | No instales nada: está usando otro Python. Pulsa el nombre del kernel (arriba a la derecha) > *Select Another Kernel* > *Jupyter Kernel* > **Curso agentes (.venv)** (o *Python Environments* > `.venv`) |

## Laboratorio 1 (30 min): script de tipo de cambio con la API del BCRP
**Objetivo:** Un script que consume una API externa, procesa la respuesta y gestiona los fallos

1. Crea tipo_cambio.py con la función get_json con reintentos que acabamos de ver
2. Añade obtener_serie(codigo, desde, hasta): lista de (fecha, valor float) sin los días "n.d."
3. Calcula media, mínimo y máximo del tipo de cambio de los últimos 30 días
4. Añade convertir(monto_usd, tc) y muestra cuánto son US$ 1,500 en soles
5. Prueba un código de serie inventado: el script debe explicar el error, no romperse
6. Guarda el trabajo con git add y git commit, en local

**Entrega:** tipo_cambio.py funcionando, con un error probado y guardado con commit. Es el entregable del bloque 0.

**Pistas:**
- float(...) dentro de try/except ValueError descarta los "n.d."; en fin de semana y feriado no hay dato
- Sin red, usa ../datos/bcrp_PD04638PD_2026-11.json: la respuesta real de noviembre de 2026
- Reto: prueba también una URL sin red (http://127.0.0.1:9) y captura el RuntimeError de get_json

## Laboratorio 2 (20 min): de la respuesta JSON a objetos tipados
**Objetivo:** Convertir la respuesta del BCRP en una lista de objetos validados

1. Define un modelo Pydantic Observacion con fecha (str) y valor (float, mayor que 0)
2. Define SerieTC con nombre (str) y observaciones (list[Observacion])
3. Escribe parsear_serie(datos: dict) -> SerieTC, descartando los "n.d." antes de validar
4. Provoca un error con un valor negativo y muestra los mensajes de ValidationError

**Entrega:** Un cuaderno con los modelos y las pruebas, en tu carpeta y con commit local.

**Pistas:**
- valor=p["values"][0] y deja que Pydantic convierta el texto
- Field(gt=0) exige que el valor sea mayor que 0
- Reto: fecha como date, con el validador de la diapositiva, y la serie ordenada por fecha

## Ejecutar las soluciones
Con el `.venv` activado, desde la carpeta de este repositorio:
```
cd practica
python tipo_cambio.py
python lab_s2_pydantic.py
```

Los clientes y cuentas de los ejemplos son sintéticos. El tipo de cambio es un dato público del BCRP.
