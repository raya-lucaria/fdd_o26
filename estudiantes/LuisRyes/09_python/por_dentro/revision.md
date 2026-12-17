# Revisión de revisa_esto.py

Un error por sección. Cada uno sale de un síntoma de la salida de
`uv run revisa_esto.py`. En `Síntoma:` escribe el síntoma de la tabla de la
página «Python por dentro» (índice de la sección).

## Error 1

Síntoma: Una venta no aparece en el total, sin aviso
Línea: 43
Por qué pasa: En `ventas.csv`, el monto de Carla Ríos viene formateado con coma de miles (`"1,200.00"`), lo que lanza un `ValueError` al intentar convertirlo con `float(fila["monto"])` en la línea 37. Como las líneas 43 y 44 tienen un `except Exception: pass`, Python atrapa cualquier error y lo descarta en silencio sin avisar ni detener la ejecución, haciendo que esa venta desaparezca del reporte.
Qué le pedirías a la IA: Nunca uses `except Exception: pass` para silenciar errores; limpia explícitamente separadores de miles antes de convertir montos, captura únicamente excepciones específicas como `ValueError` y registra o reporta en `stderr` qué fila falló y por qué.

## Error 2

Síntoma: La segunda región lista clientes de la primera
Línea: 25
Por qué pasa: En Python, los argumentos por defecto se evalúan una sola vez cuando se define la función, no cada vez que se llama. Al escribir `def clientes(ventas, vistos=[]):`, todas las llamadas comparten la misma lista mutable en memoria, por lo que `norte` hereda los clientes que ya se habían agregado al procesar `centro`, y `sur` hereda los de ambas.
Qué le pedirías a la IA: Nunca uses una lista u otro objeto mutable como valor por defecto en la firma de una función; usa `vistos=None` y crea una lista nueva (`vistos = []`) dentro del cuerpo de la función cuando el parámetro sea `None`.

## Error 3

Síntoma: «Con hilos» tarda casi lo mismo que «sin hilos», aunque el comentario promete 4× más rápido
Línea: 59
Por qué pasa: La función `puntaje` ejecuta un ciclo puro de cálculo en Python (trabajo intensivo en CPU). En CPython, el GIL (Global Interpreter Lock) impide que más de un hilo ejecute bytecode de Python al mismo tiempo, así que usar `ThreadPoolExecutor` no acelera el cálculo y solo añade sobrecarga de coordinación entre hilos.
Qué le pedirías a la IA: Para cálculos intensivos en CPU en Python usa `ProcessPoolExecutor` en lugar de `ThreadPoolExecutor` para evitar la limitación del GIL, y verifica con mediciones reales antes de afirmar en un comentario que el código corre más rápido.

## Error 4

Síntoma: Un descuento de 0 se cobró como 5 %
Línea: 39
Por qué pasa: En Python, `0.0` se evalúa como falso (*falsy*) en una condición booleana. Al escribir `if not descuento:` para asignar el descuento por defecto cuando falta el dato, el código confunde un descuento válido de `0` (como el de Beto Peña en `norte`) con un valor ausente y le aplica indebidamente un 5 % (`0.05`).
Qué le pedirías a la IA: No uses `if not descuento:` para comprobar si un campo numérico está vacío cuando `0` es un valor válido; valida primero si la cadena cruda está vacía (`fila["descuento"].strip() == ""`) antes de convertirla a número o compara explícitamente con `is None`.

## Error 5

Síntoma: La contabilidad está en centavos; comparar el total sin redondear con `==` falla
Línea: 76
Por qué pasa: El cálculo usa `float`, que representa decimales en binario de forma aproximada (como `0.1 + 0.2 != 0.3`), acumulando imprecisiones al sumar montos con IVA; además, incluso con aritmética exacta el total sin redondear (`2722.270020`) tiene más de dos decimales y no coincide con `2722.27` al compararlo directamente con `==`.
Qué le pedirías a la IA: Usa `decimal.Decimal` en lugar de `float` para manejar dinero, redondea explícitamente a centavos con `quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)` antes de conciliar, y nunca compares cantidades monetarias en `float` con `==`.
