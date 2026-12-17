# Mi prompt

## La tarea

Un script que lea `gasolina.csv` (columnas `estado`, `fecha`, `precio`; UTF-8;
algunas filas con el precio vacío o con coma de miles) y diga el precio
promedio por estado. No escribes el script: escribes el prompt que le darías a
una IA para que lo escriba bien a la primera.

## Mi prompt

Escribe un script de Python 3.13 en un solo archivo, `promedio_gasolina.py`,
sólo con la biblioteca estándar. Se corre así:
`uv run promedio_gasolina.py gasolina.csv`.

**Qué entra.** Un CSV en UTF-8, con encabezado y tres columnas: `estado`
(texto), `fecha` (AAAA-MM-DD) y `precio` (pesos por litro, como texto).

**Qué sale.** En la salida estándar, una línea por estado, en orden
alfabético, con la forma `estado,promedio,filas_usadas`, y el promedio
redondeado a dos decimales. Al final, en la salida de error, tres números:
filas leídas, filas usadas y filas descartadas.

**Casos borde.**

- Precio vacío o sólo espacios: la fila no entra al promedio y cuenta como
  descartada. No la trates como cero.
- Precio con coma de miles (`"1,234.50"`): quita la coma y úsalo.
- Precio que ni así es un número, o que es cero o negativo: descarta la fila y
  repórtala con su número de línea.
- Espacios alrededor del nombre del estado: quítalos. No cambies mayúsculas
  ni acentos.
- Un estado sin ninguna fila válida: que salga con `sin datos`, no con 0.
- Si el archivo no existe o le falta alguna de las tres columnas: un mensaje
  claro y código de salida 1.

**Reglas.**

- El dinero va en `decimal.Decimal` creado desde el texto, no en `float`.
- Para saber si falta el precio compara contra la cadena vacía; no uses
  `if not precio`.
- Nada de `except Exception` ni de `pass`: atrapa sólo el error que esperas.
- Ningún valor por defecto mutable. Funciones con anotaciones de tipo.

**Antes del código** dame las firmas de las funciones y dime qué estás
suponiendo que yo no dije.

**Cómo voy a verificar.** Incluye `test_promedio_gasolina.py`, con pytest,
que arme un CSV chico en un archivo temporal con dos filas normales del mismo
estado, una con precio vacío, una con coma de miles y una con texto en el
precio. Los promedios esperados van escritos a mano en la prueba. Voy a correr
`uv run --with pytest pytest -v` y, aparte, el script contra ese mismo CSV
para comparar su salida con la cuenta hecha a mano.
