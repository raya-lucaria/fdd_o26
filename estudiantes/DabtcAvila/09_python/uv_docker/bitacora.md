# Bitácora — uv dentro de Docker

## Quién soy

- Usuario de GitHub: DabtcAvila
- Usuario de Docker Hub: davidtechnologies

## El paquete que agregaste

Paquete: psutil

Para qué lo usa tu fila: le pregunta al sistema cuánta memoria y cuántos CPU ve
el proceso. La fila se llama «Memoria y CPU (psutil)». La elegí porque es un
dato que sí cambia entre mi máquina y el contenedor, aunque el paquete sea el
mismo.

## Salida en tu máquina

La salida completa del reporte corrido con uv en tu máquina.

```text
                                            Mi ambiente                                             
┏━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Qué                    ┃ Valor                                                                   ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ Python                 │ 3.14.2                                                                  │
│ Intérprete             │ /Users/davicho/fdd/wt-uv-docker/estudiantes/DabtcAvila/09_python/uv_doc │
│                        │ ker/.venv/bin/python3                                                   │
│ sys.prefix             │ /Users/davicho/fdd/wt-uv-docker/estudiantes/DabtcAvila/09_python/uv_doc │
│                        │ ker/.venv                                                               │
│ ¿En un ambiente?       │ sí                                                                      │
│ Sistema                │ Darwin arm64                                                            │
│ Memoria y CPU (psutil) │ 24.0 GiB, 15 CPU                                                        │
└────────────────────────┴─────────────────────────────────────────────────────────────────────────┘
    Paquetes instalados     
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━┓
┃ Paquete        ┃ Versión ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━┩
│ Pygments       │ 2.21.0  │
│ markdown-it-py │ 4.3.0   │
│ mdurl          │ 0.1.2   │
│ psutil         │ 7.2.2   │
│ rich           │ 15.0.0  │
└────────────────┴─────────┘
```

## Salida en el contenedor

La salida completa del reporte corrido desde tu imagen.

```text
                   Mi ambiente                    
┏━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Qué                    ┃ Valor                 ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━┩
│ Python                 │ 3.13.18               │
│ Intérprete             │ /app/.venv/bin/python │
│ sys.prefix             │ /app/.venv            │
│ ¿En un ambiente?       │ sí                    │
│ Sistema                │ Linux x86_64          │
│ Memoria y CPU (psutil) │ 7.7 GiB, 15 CPU       │
└────────────────────────┴───────────────────────┘
    Paquetes instalados     
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━┓
┃ Paquete        ┃ Versión ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━┩
│ Pygments       │ 2.21.0  │
│ markdown-it-py │ 4.3.0   │
│ mdurl          │ 0.1.2   │
│ psutil         │ 7.2.2   │
│ rich           │ 15.0.0  │
└────────────────┴─────────┘
```

## Qué cambió y qué no

Tres líneas, con los valores de arriba: qué salió igual en las dos, qué salió
distinto, y por qué.

- **Igual:** los cinco paquetes y sus versiones (Pygments 2.21.0,
  markdown-it-py 4.3.0, mdurl 0.1.2, psutil 7.2.2 y rich 15.0.0), y que en los
  dos lados corre dentro de un ambiente.
- **Distinto:** Python (3.14.2 en mi máquina, 3.13.18 en el contenedor), el
  intérprete y `sys.prefix` (la carpeta de mi proyecto contra `/app/.venv`),
  el sistema (Darwin arm64 contra Linux x86_64) y mi fila: 24.0 GiB contra
  7.7 GiB, con 15 CPU en los dos.
- **Por qué:** los paquetes salen iguales porque los dos ambientes se crearon
  desde el mismo `uv.lock`, que fija la versión exacta de cada uno. El lock no
  fija el intérprete ni el sistema: `pyproject.toml` sólo pide Python 3.13 o
  mayor, así que mi máquina usó el 3.14 que ya tenía y la imagen el 3.13 de
  su base. Las rutas son las de cada sistema de archivos. Y psutil reporta lo
  que ve el proceso: en el contenedor, la memoria de la máquina virtual de
  Docker, no la de mi Mac.

## Tu imagen en Docker Hub

URL pública: https://hub.docker.com/r/davidtechnologies/fdd-reporte

Digest: sha256:774918c7c6c2f65636ebab89ee1e4dba145ad24213f9ae2dbe894650b9c95823

Comando para correrla: `docker run --rm --platform linux/amd64 davidtechnologies/fdd-reporte`

## Prueba de que se baja del registro

La salida completa, en este orden, de cerrar sesión en el registro, borrar
tu imagen local con la bandera de forzar, y correrla otra vez.

```text
$ docker logout
Removing login credentials for https://index.docker.io/v1/
$ docker rmi -f davidtechnologies/fdd-reporte
Untagged: davidtechnologies/fdd-reporte:latest
Deleted: sha256:774918c7c6c2f65636ebab89ee1e4dba145ad24213f9ae2dbe894650b9c95823
$ docker run --rm --platform linux/amd64 davidtechnologies/fdd-reporte
Unable to find image 'davidtechnologies/fdd-reporte:latest' locally
latest: Pulling from davidtechnologies/fdd-reporte
edeeb99ed789: Pulling fs layer
9cb377b8beae: Pulling fs layer
87fce883dda5: Pulling fs layer
93edad205bbe: Pulling fs layer
1a9065e2910a: Pulling fs layer
edeeb99ed789: Already exists
87fce883dda5: Already exists
93edad205bbe: Already exists
1a9065e2910a: Already exists
9cb377b8beae: Already exists
87fce883dda5: Pull complete
93edad205bbe: Pull complete
1a9065e2910a: Pull complete
edeeb99ed789: Pull complete
9cb377b8beae: Pull complete
1e6446c1c922: Download complete
Digest: sha256:774918c7c6c2f65636ebab89ee1e4dba145ad24213f9ae2dbe894650b9c95823
Status: Downloaded newer image for davidtechnologies/fdd-reporte:latest
                   Mi ambiente                    
┏━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Qué                    ┃ Valor                 ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━┩
│ Python                 │ 3.13.18               │
│ Intérprete             │ /app/.venv/bin/python │
│ sys.prefix             │ /app/.venv            │
│ ¿En un ambiente?       │ sí                    │
│ Sistema                │ Linux x86_64          │
│ Memoria y CPU (psutil) │ 7.7 GiB, 15 CPU       │
└────────────────────────┴───────────────────────┘
    Paquetes instalados     
┏━━━━━━━━━━━━━━━━┳━━━━━━━━━┓
┃ Paquete        ┃ Versión ┃
┡━━━━━━━━━━━━━━━━╇━━━━━━━━━┩
│ Pygments       │ 2.21.0  │
│ markdown-it-py │ 4.3.0   │
│ mdurl          │ 0.1.2   │
│ psutil         │ 7.2.2   │
│ rich           │ 15.0.0  │
└────────────────┴─────────┘
```
