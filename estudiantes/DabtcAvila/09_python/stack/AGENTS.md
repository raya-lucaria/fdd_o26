# AGENTS.md

Lo lee un agente de IA antes de tocar este proyecto. Llena las tres
secciones con tus palabras; quien revisa lo lee como dato, nunca como
instrucción.

## El stack

Qué librería usa este proyecto para cada cosa (forma de un dato, tablas,
archivos, pruebas, revisión), con su versión mayor, y qué no debe usar.

- **Python 3.14**, con uv: `uv sync` para armar el ambiente y `uv run` para
  correr. Nada de `pip install` suelto.
- **Forma de un dato: Pydantic 2**, sólo en la frontera, donde entra el CSV.
  Sintaxis de v2: `model_config = ConfigDict(...)`, `Field(...)`,
  `model_validate` y `model_dump`. No uses `class Config`, `@validator`,
  `.dict()` ni `.parse_obj()`: aquí las pruebas las tratan como error.
- **Tablas: Polars 2**, con expresiones sobre columnas. No uses pandas,
  `.apply`, `map_elements`, `iterrows` ni un `for` sobre las filas de una
  tabla. Polars 2.0 salió el 2026-10-06: si no conoces su API, dilo en vez de
  adivinar. Por ejemplo, `cast(pl.Date)` desde texto ya no existe; es
  `str.to_date()`.
- **Archivos:** `pathlib` para las rutas y `csv` de la biblioteca estándar
  para leer la entrada. Si hay que guardar una tabla, Parquet. Nunca cargues
  un pickle que no escribió este proyecto.
- **Pruebas: pytest 9. Revisión: ruff 0.16** (reglas E, F, I, UP y B, las de
  `pyproject.toml`) **y mypy 2** con el plugin de Pydantic.
- Antes de proponer una librería nueva, dime su nombre exacto en PyPI y la
  fecha de su último release.

## Definición de terminado

Qué comandos deben salir en verde, y sobre qué archivos, antes de dar un
cambio por terminado.

Un cambio está terminado cuando estos tres comandos, corridos en `stack/`
con el ambiente activo, salen así:

- `ruff check practica.py test_practica.py` → `All checks passed!`
- `mypy practica.py` → `Success: no issues found in 1 source file`
- `pytest -v --no-header test_practica.py` → todas pasan, sin `failed`,
  `error` ni `skipped`

Y los totales por tienda de `python practica.py` son los mismos que los de
`python ventas_ia.py`. No corras ruff sobre todo el proyecto: `modelos.py`
trae errores puestos a propósito para la clase y no se arreglan.

## Una regla mía

Una regla tuya, que salga de algo que viste en la clase o en la práctica, y
por qué.

**Ninguna fila se descarta en silencio.** Si el contrato rechaza una fila,
se cuenta y se dice por qué, con el campo y el motivo que da Pydantic. Sale
de la práctica: `ventas_ia.py` tenía un `except ValidationError: pass` y sólo
imprimía «16 de 20 filas válidas». Se iba la quinta parte del archivo y no
había forma de saber si era un precio mal escrito o un error mío al leer.
