"""Total vendido por tienda, a partir de ventas.csv.

La misma pregunta que ventas_ia.py (total por tienda, sin cantidades
inválidas, de mayor a menor) con el stack de la clase: Pydantic v2 en la
frontera y Polars para agregar.

Corre: python practica.py
"""

import csv
from collections import Counter
from collections.abc import Iterable, Mapping
from datetime import date
from pathlib import Path

import polars as pl
from pydantic import BaseModel, ConfigDict, Field, ValidationError

RUTA = Path(__file__).parent / "ventas.csv"


# 1. El contrato. Cada regla vive en la anotación del campo, no en una función.
class Venta(BaseModel):
    """Una fila de ventas.csv ya revisada y convertida."""

    model_config = ConfigDict(str_strip_whitespace=True)

    fecha: date
    tienda: str
    producto: str
    cantidad: int = Field(gt=0)  # una venta sin cantidad, o con 0, no es venta
    precio: float


# 2. La frontera. Aquí, y sólo aquí, se valida: una vez por fila del CSV.
def valida(
    filas: Iterable[Mapping[str, str]],
) -> tuple[list[Venta], Counter[str]]:
    """Separa las filas que cumplen el contrato y cuenta por qué falló el resto."""
    buenas: list[Venta] = []
    motivos: Counter[str] = Counter()
    for fila in filas:
        try:
            buenas.append(Venta.model_validate(fila))
        except ValidationError as error:
            for e in error.errors():
                motivos[f"{e['loc'][0]}: {e['type']}"] += 1
    return buenas, motivos


def lee_filas(ruta: Path) -> list[dict[str, str]]:
    with ruta.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# 3. La suma. De la frontera para adentro los datos ya son una tabla con tipos:
#    la multiplicación y la suma son una expresión sobre columnas enteras.
def total_por_tienda(ventas: list[Venta]) -> pl.DataFrame:
    tabla = pl.DataFrame(
        {
            "tienda": [v.tienda for v in ventas],
            "cantidad": [v.cantidad for v in ventas],
            "precio": [v.precio for v in ventas],
        },
        schema={"tienda": pl.String, "cantidad": pl.Int64, "precio": pl.Float64},
    )
    return (
        tabla.group_by("tienda")
        .agg((pl.col("cantidad") * pl.col("precio")).sum().alias("total"))
        .sort("total", "tienda", descending=[True, False])
    )


# 4. El main: lo mismo que imprime ventas_ia.py, más por qué se fue cada fila.
def main() -> None:
    filas = lee_filas(RUTA)
    buenas, motivos = valida(filas)
    print(f"{len(buenas)} de {len(filas)} filas válidas")
    for motivo, cuantas in sorted(motivos.items()):
        print(f"  descartada por {motivo} ({cuantas})")
    for tienda, total in total_por_tienda(buenas).iter_rows():
        print(f"{tienda:<10} {total:>10.2f}")


if __name__ == "__main__":
    main()
