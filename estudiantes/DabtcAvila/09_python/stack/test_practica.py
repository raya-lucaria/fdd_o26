"""Las pruebas de practica.py. Corre: pytest -v --no-header test_practica.py

Trae una prueba de ejemplo; copia su forma para escribir las tuyas.
Mientras practica.py no defina Venta, pytest salta este archivo y lo dice.
"""

import pytest
from pydantic import ValidationError

try:
    from practica import Venta, total_por_tienda, valida
except ImportError:
    pytest.skip("practica.py todavía no define Venta", allow_module_level=True)

# Una fila buena de ventas.csv, tal como llega del CSV: todo es texto.
BUENA = {
    "fecha": "2025-01-03",
    "tienda": "Centro",
    "producto": "P001",
    "cantidad": "3",
    "precio": "120.50",
}


def test_fila_buena_se_convierte() -> None:
    venta = Venta.model_validate(BUENA)
    assert venta.cantidad == 3
    assert venta.precio == 120.5


def test_fila_sucia_se_rechaza() -> None:
    # La fila de Sur del 2025-01-08: el precio llegó como "abc".
    with pytest.raises(ValidationError) as error:
        Venta.model_validate({**BUENA, "precio": "abc"})
    assert error.value.errors()[0]["loc"] == ("precio",)
    assert error.value.errors()[0]["type"] == "float_parsing"


@pytest.mark.parametrize("cantidad", ["", "0", "-2"])
def test_cantidad_que_no_es_venta_se_rechaza(cantidad: str) -> None:
    with pytest.raises(ValidationError):
        Venta.model_validate({**BUENA, "cantidad": cantidad})


def test_fecha_que_no_existe_se_rechaza() -> None:
    # Mi caso borde: el 30 de febrero trae forma de fecha, pero no existe.
    with pytest.raises(ValidationError) as error:
        Venta.model_validate({**BUENA, "fecha": "2025-02-30"})
    assert error.value.errors()[0]["loc"] == ("fecha",)


def test_espacios_en_la_tienda_no_parten_el_total() -> None:
    # Mi otro caso borde: " Centro" y "Centro " son la misma tienda.
    filas = [
        {**BUENA, "tienda": " Centro", "cantidad": "1", "precio": "10"},
        {**BUENA, "tienda": "Centro ", "cantidad": "2", "precio": "10"},
        {**BUENA, "tienda": "Norte", "cantidad": "1", "precio": "5"},
        {**BUENA, "tienda": "Norte", "cantidad": "-1", "precio": "999"},
    ]
    buenas, motivos = valida(filas)
    assert len(buenas) == 3
    assert motivos == {"cantidad: greater_than": 1}
    assert total_por_tienda(buenas).rows() == [("Centro", 30.0), ("Norte", 5.0)]
