# Decisiones: de ventas_ia.py a practica.py

## Qué cambié, por qué y qué patrón

Al menos tres filas. El patrón es uno de los ocho de la página «Patrones y
el stack escrito».

| Qué cambié | Por qué | Qué patrón |
| --- | --- | --- |
| `pd.Series` de Pandas por `pl.DataFrame` de Polars | Polars utiliza el formato columnar de Apache Arrow, lo cual permite compartir datos con otras herramientas compatibles sin copiarlos cuando es posible. | Compartir vs copiar |
| `df.apply(..., axis=1)` por `pl.col("cantidad") * pl.col("precio")` | Con `apply`, Python ejecuta una función por cada fila. En Polars se define una expresión que ejecuta su motor en Rust, aprovechando la vectorización y el paralelismo. | Fuera del intérprete es rápido |
| `Venta(**fila).dict()` por `Venta.model_validate(fila).model_dump()` y un contrato que exige una cantidad entera positiva. | Valido explícitamente cada diccionario con Pydantic v2 antes de realizar las agregaciones. Esto permite rechazar cantidades nulas, negativas o iguales a cero y trabajar únicamente con ventas válidas. | Más garantías, más costo |

## Salida de pytest

Pega la salida completa de `pytest -v --no-header test_practica.py`,
corrido en `stack/`. `--no-header` quita las líneas con la ruta de tu máquina.

$ pytest -v --no-header test_practica.py
============================================================== test session starts ==============================================================
collected 3 items                                                                                                                               

test_practica.py::test_fila_buena_se_convierte PASSED                                                                                     [ 33%]
test_practica.py::test_fila_sucia_error PASSED                                                                                            [ 66%]
test_practica.py::test_cantidad_vacia_error PASSED                                                                                        [100%]

=============================================================== 3 passed in 0.28s ===============================================================

## Salida de ruff

Pega la salida de `ruff check practica.py test_practica.py`.

$ ruff check practica.py test_practica.py
All checks passed!

## Salida de mypy

Pega la salida de `mypy practica.py`.

$ mypy practica.py
Success: no issues found in 1 source file
