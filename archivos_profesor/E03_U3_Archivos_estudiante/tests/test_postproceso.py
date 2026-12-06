
"""Pruebas del postproceso sin utilizar ANSYS."""

import sys
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "src"))

from postproceso import (
    verificar_referencia,
    verificar_linealidad,
    verificar_carga_nodal
)

from referencia import referencia


p = json.loads(
    (ROOT / "datos/modelo.json").read_text()
)


def caso_prueba(q=8.0, Ec=30000.0):
    """Genera datos sinteticos para pruebas unitarias."""

    ref = referencia(p, q, Ec)

    return {
        "caso": f"PRUEBA_{q}",
        "malla": "M2",
        "q_N_mm": q,
        "Ec_MPa": Ec,
        "u_c_mm": -ref["flecha_mm"],
        "RAy_N": ref["RAy_N"],
        "RBy_N": ref["RBy_N"],
        "sx_m_MPa": ref["sx_m_MPa"],
        "sx_c_MPa": ref["sx_c_MPa"]
    }


def test_referencia_exacta():

    filas = verificar_referencia(
        [caso_prueba()], p
    )

    assert len(filas) == 5

    for fila in filas:
        assert fila["valor"] == pytest.approx(0)
        assert fila["cumple"] == "No aplica"


def test_referencia_con_diferencia():

    caso = caso_prueba()

    caso["u_c_mm"] *= 1.10

    filas = verificar_referencia([caso], p)

    assert filas[0]["valor"] == pytest.approx(10)


def test_linealidad_correcta():

    casos = [
        caso_prueba(6.4),
        caso_prueba(8.0),
        caso_prueba(9.6)
    ]

    filas = verificar_linealidad(casos)

    assert len(filas) == 10

    assert all(f["cumple"] for f in filas)


def test_linealidad_incorrecta():

    casos = [
        caso_prueba(8.0),
        caso_prueba(9.6)
    ]

    casos[1]["u_c_mm"] *= 1.10

    filas = verificar_linealidad(casos)

    assert any(
        f["cumple"] == False for f in filas
    )


def test_linealidad_sin_base():

    filas = verificar_linealidad(
        [caso_prueba(6.4)]
    )

    assert filas[0]["cumple"] == "No evaluado"


def test_resultante_nodal():

    filas = verificar_carga_nodal(p)

    assert len(filas) == 3

    for fila in filas:
        assert fila["valor"] == pytest.approx(-40000)
        assert fila["cumple"]


from postproceso import verificar_apdl_pymapdl


def datos_apdl_prueba():
    """Datos sinteticos para comprobar la comparacion."""

    return {
        "UMID": -3.829656862745098,
        "RAY": 20000.0,
        "RBY": 20000.0,
        "SXM": 1.4705882352941178,
        "SXC": -4.411764705882353
    }


def test_apdl_pymapdl_correcto():

    apdl = datos_apdl_prueba()

    caso = caso_prueba()
    caso["malla"] = "M1"

    filas = verificar_apdl_pymapdl(apdl, caso, p)

    assert len(filas) == 5

    assert all(
        f["cumple"] == True for f in filas
    )


def test_apdl_pymapdl_incorrecto():

    apdl = datos_apdl_prueba()

    caso = caso_prueba()
    caso["malla"] = "M1"

    caso["u_c_mm"] *= 1.05

    filas = verificar_apdl_pymapdl(apdl, caso, p)

    assert filas[0]["cumple"] == False

    assert filas[0]["valor"] == pytest.approx(5)


def test_apdl_pymapdl_malla_incorrecta():

    apdl = datos_apdl_prueba()

    caso = caso_prueba()
    caso["malla"] = "M3"

    with pytest.raises(ValueError):
        verificar_apdl_pymapdl(apdl, caso, p)
