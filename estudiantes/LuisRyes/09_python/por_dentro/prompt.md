# Mi prompt

## La tarea

Un script que lea `gasolina.csv` (columnas `estado`, `fecha`, `precio`; UTF-8;
algunas filas con el precio vacío o con coma de miles) y diga el precio
promedio por estado. No escribes el script: escribes el prompt que le darías a
una IA para que lo escriba bien a la primera.

## Mi prompt

Escribe un script de Python llamado `promedio_gasolina.py` usando únicamente la librería estándar de Python 3.12+ (sin dependencias externas) para poder ejecutarlo directamente con `uv run promedio_gasolina.py gasolina.csv` (o tomando `gasolina.csv` por defecto si no se pasa argumento).

**Entrada esperada:**
- Un archivo CSV en codificación UTF-8 (tolera BOM usando `encoding="utf-8-sig"`) con encabezado y al menos las columnas `estado`, `fecha` y `precio`.
- Los valores de `precio` representan dinero en pesos; algunos pueden venir formateados con coma de miles (por ejemplo `"1,234.50"`), espacios alrededor o vacíos.

**Salida esperada:**
- Imprime en salida estándar (`stdout`) una tabla clara ordenada alfabéticamente por `estado`, mostrando el nombre del estado (limpio de espacios al inicio y al final), el número de registros válidos considerados y el precio promedio redondeado a 2 decimales (centavos) usando `decimal.Decimal` y `ROUND_HALF_UP` (nunca `float` para dinero).
- Si hay filas omitidas o con error, imprime un resumen en `stderr` indicando el número de línea y el motivo (sin usar `except Exception: pass` ni silenciar errores).
- Devuelve código de salida `0` si el archivo se procesó correctamente y distinto de `0` si ocurre un error fatal.

**Casos borde que debes manejar explícitamente:**
1. **Archivo inexistente o vacío:** falla con un mensaje claro en `stderr` y código de salida `1`.
2. **Columnas faltantes:** verifica que `estado`, `fecha` y `precio` existan en `reader.fieldnames`; si falta alguna, termina con error descriptivo.
3. **Precio vacío o nulo:** omite la fila (no la trates como `0`), lleva el conteo de filas omitidas y repórtalo en `stderr`.
4. **Coma de miles y espacios:** limpia espacios y quita comas de miles (`,` -> `""`) antes de convertir con `Decimal`.
5. **Valores no numéricos o precios negativos:** captura `InvalidOperation` de forma específica, omite la fila e informa la línea exacta en `stderr`. Un precio de `0` solo debe omitirse si se indica explícitamente; no uses `if not precio:` para detectar vacíos.
6. **Estado vacío:** si `estado.strip()` está vacío, omite la fila y repórtalo en `stderr`.
7. **Ninguna fila válida:** imprime un aviso claro en lugar de dividir entre cero (`ZeroDivisionError`).
8. **Buenas prácticas:** no uses valores por defecto mutables en funciones (usa `None` y crea la estructura dentro).

**Cómo verificar que funciona:**
Incluye al final del archivo o en un bloque de instrucciones cómo probar el script con un archivo `gasolina.csv` de prueba que contenga: dos estados con varios precios, un precio con coma de miles (`"1,024.50"`), una fila con precio vacío, una fila con texto inválido (`"N/A"`) y comprobar con un comando `uv run promedio_gasolina.py prueba.csv` que los promedios coinciden con el cálculo manual a 2 decimales y que `stderr` reporta exactamente las filas omitidas.
