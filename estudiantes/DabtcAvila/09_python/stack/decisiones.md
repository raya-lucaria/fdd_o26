# Decisiones: de ventas_ia.py a practica.py

## Qué cambié, por qué y qué patrón

Al menos tres filas. El patrón es uno de los ocho de la página «Patrones y
el stack escrito».

| Qué cambié | Por qué | Qué patrón |
|---|---|---|
| `df.apply(lambda fila: ...)` de pandas → la expresión `(pl.col("cantidad") * pl.col("precio")).sum()` dentro de `group_by("tienda").agg(...)` | `apply` llama la lambda de Python una vez por fila; la expresión hace la cuenta en Rust sobre la columna entera. Lo medí con 200 000 filas inventadas: 0.31 s con `apply` y 1.3 ms con Polars, unas 245 veces. | Fuera del intérprete es rápido |
| `@validator("cantidad")`, una función de Python → `cantidad: int = Field(gt=0)`, y `class Config` → `model_config = ConfigDict(...)` | La regla queda declarada en el campo y la revisa el núcleo de Pydantic, no una función mía llamada fila por fila. En velocidad casi no cambia (104 ms contra 85 ms en 200 000 filas); lo que gano es dejar la sintaxis v1, que está obsoleta y que las pruebas de este proyecto tratan como error. | Fuera del intérprete es rápido |
| `Venta(**fila).dict()` y una lista de diccionarios → `Venta.model_validate(fila)` una sola vez, en `valida()`, y de ahí directo a la tabla | Se valida donde entra el dato y ya. `total_por_tienda` recibe ventas revisadas: no vuelve a convertir ni a revisar nada, arma la tabla y suma. | Más garantías, más costo |
| `cantidad: Optional[int]` → `cantidad: int` | Con `Optional`, un `None` pasaba el contrato, y en pandas un `None` vuelve `float64` una columna de enteros (lo probé). En mi tabla `cantidad` es `Int64` y lo digo en el `schema`. | El tipo decide la memoria |

Dos cambios más que no pongo en la tabla porque no salen de ninguno de los
ocho patrones: `os.path` → `pathlib`, y el `except ValidationError: pass` →
contar cada fila descartada con su campo y su motivo. El original sólo decía
«16 de 20»: se iba la quinta parte del archivo sin decir por qué.

Los totales por tienda de `python practica.py` salen iguales a los de
`python ventas_ia.py`: Santa Fe 3307.14, Polanco 2041.74, Centro 1316.00,
Sur 961.35, Coyoacán 355.30, Norte 212.35, Oriente 176.80 y Poniente 63.00.

## Salida de pytest

Pega la salida completa de `pytest -v --no-header test_practica.py`,
corrido en `stack/`. `--no-header` quita las líneas con la ruta de tu máquina.

```text
============================= test session starts ==============================
collecting ... collected 7 items

test_practica.py::test_fila_buena_se_convierte PASSED                    [ 14%]
test_practica.py::test_fila_sucia_se_rechaza PASSED                      [ 28%]
test_practica.py::test_cantidad_que_no_es_venta_se_rechaza[] PASSED      [ 42%]
test_practica.py::test_cantidad_que_no_es_venta_se_rechaza[0] PASSED     [ 57%]
test_practica.py::test_cantidad_que_no_es_venta_se_rechaza[-2] PASSED    [ 71%]
test_practica.py::test_fecha_que_no_existe_se_rechaza PASSED             [ 85%]
test_practica.py::test_espacios_en_la_tienda_no_parten_el_total PASSED   [100%]

============================== 7 passed in 0.18s ===============================
```

## Salida de ruff

Pega la salida de `ruff check practica.py test_practica.py`.

```text
All checks passed!
```

## Salida de mypy

Pega la salida de `mypy practica.py`.

```text
Success: no issues found in 1 source file
```
