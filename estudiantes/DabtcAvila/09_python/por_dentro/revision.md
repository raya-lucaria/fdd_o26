# Revisión de revisa_esto.py

Un error por sección. Cada uno sale de un síntoma de la salida de
`uv run revisa_esto.py`. En `Síntoma:` escribe el síntoma de la tabla de la
página «Python por dentro» (índice de la sección).

## Error 1

Síntoma: Una venta no aparece en el total, sin aviso: Carla Ríos no sale en `norte` y no hay ningún mensaje de error.
Línea: 43
Por qué pasa: El monto de Carla viene como `"1,200.00"`. `float()` no acepta la coma de miles y lanza `ValueError` en la línea 37; el `except Exception: pass` de las líneas 43 y 44 lo atrapa y no hace nada, así que la fila se pierde y el programa sigue como si nada. Es la idea de la página 1: un `except` que no hace nada esconde el error. Lo comprobé quitando la coma antes de convertir: Carla aparece y `norte` sube.
Qué le pedirías a la IA: Que no use `except Exception` ni `pass`. Que atrape sólo `ValueError` al convertir, que quite la coma de miles antes, y que si una fila de verdad no se puede leer la reporte con su número de fila y diga al final cuántas descartó.

## Error 2

Síntoma: La segunda región lista clientes de la primera: `norte` lista a Fátima López y Gael Muñoz, que sólo compran en `centro`.
Línea: 25
Por qué pasa: `vistos=[]` se crea una sola vez, cuando Python ejecuta el `def`, no en cada llamada. La lista es mutable y la función le hace `append`, así que las tres llamadas (una por región) escriben sobre el mismo objeto y cada región arrastra los clientes de las anteriores. Página 2: un nombre apunta a un objeto, y si el objeto es mutable el cambio lo ven todos.
Qué le pedirías a la IA: Que ninguna función tenga un valor por defecto mutable (`[]`, `{}`, `set()`). Aquí ni siquiera hace falta el parámetro: que la función arme su lista adentro y regrese una nueva cada vez.

## Error 3

Síntoma: «Con hilos» tarda casi lo mismo que «sin hilos», aunque el comentario promete 4× más rápido. En mi corrida: 0.39 s con hilos y 0.38 s sin hilos.
Línea: 59
Por qué pasa: `puntaje()` es puro cálculo en Python, un ciclo de tres millones de vueltas, y con el GIL sólo un hilo a la vez ejecuta código Python dentro del intérprete. Los hilos del `ThreadPoolExecutor` se turnan, no corren al mismo tiempo. El «4× más rápido» del comentario nadie lo midió. Página 3: si el programa calcula, procesos; si espera, hilos. Con `ProcessPoolExecutor` sí bajó: 0.21 s contra 0.49 s.
Qué le pedirías a la IA: Que para trabajo de CPU use procesos y no hilos, y que no prometa velocidad en un comentario: que mida los dos tiempos, los imprima y deje que el número lo diga.

## Error 4

Síntoma: Un descuento de 0 se cobró como 5 %: `norte` da 325.12 y la cuenta a mano, sin Carla, da 336.73.
Línea: 39
Por qué pasa: `if not descuento` es verdadero cuando el descuento vale `0.0`, porque para Python el cero cuenta como «falso», igual que `None` o `""`. El código quería decir «si no viene descuento» y terminó diciendo «si el descuento es cero», y a Beto Peña le puso el 5 % por defecto. Página 4: `if not x` trata el 0 como vacío.
Qué le pedirías a la IA: Que separe «falta el dato» de «vale cero»: que revise si el texto de la columna viene vacío antes de convertirlo, y que no use `if not x` sobre un número. Y que no invente un descuento por defecto que nadie le pidió: que pregunte.

## Error 5

Síntoma: La contabilidad está en centavos; comparar el total sin redondear con `==` falla: la última línea dice `La contabilidad NO cuadra`, y lo seguiría diciendo aunque los montos fueran los correctos.
Línea: 76
Por qué pasa: `total` es un `float` que sale de multiplicar y sumar, y trae más de dos decimales: con los otros errores ya corregidos me dio `2722.27002`, que no es igual a `2722.27`. Contabilidad está en centavos y el `==` compara el número crudo, sin redondear. Página 4: el dinero no va en `float`, y `0.1 + 0.2 == 0.3` da `False` por la misma razón.
Qué le pedirías a la IA: Que maneje el dinero con `Decimal` creado desde el texto, que redondee a centavos con una regla dicha antes de comparar, y que compare centavos contra centavos, nunca un `float` crudo contra una constante.
