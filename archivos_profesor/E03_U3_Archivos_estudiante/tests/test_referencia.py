
"""Pruebas de la referencia analitica de la viga bicapa."""

import json
from pathlib import Path

import pytest

from src.referencia import seccion, referencia


# Cargamos los datos originales del modelo
ruta = Path(__file__).resolve().parents[1]
p = json.loads((ruta / "datos" / "modelo.json").read_text())

q = p["q_N_mm"]
Ec = p["Ec_MPa"]


def test_seccion():
    """Comprueba el eje neutro y la rigidez."""
    ybar, D = seccion(p, Ec)

    assert ybar == pytest.approx(250.0)
    assert D == pytest.approx(1.7e13)


def test_equilibrio():
    """Comprueba las reacciones y el equilibrio vertical."""
    r = referencia(p, q, Ec)

    assert r["RAy_N"] == pytest.approx(20000.0)
    assert r["RBy_N"] == pytest.approx(20000.0)
    assert r["RAy_N"] + r["RBy_N"] == pytest.approx(
        q * p["L_mm"]
    )


def test_flecha():
    """Comprueba la magnitud de la flecha central."""
    r = referencia(p, q, Ec)

    assert r["flecha_mm"] == pytest.approx(3.829656862745098)


def test_tensiones():
    """Comprueba las tensiones en ambos materiales."""
    r = referencia(p, q, Ec)

    assert r["sx_m_MPa"] == pytest.approx(1.4705882352941178)
    assert r["sx_c_MPa"] == pytest.approx(-4.411764705882353)


def test_linealidad():
    """Comprueba la proporcionalidad respecto de la carga."""
    r1 = referencia(p, q, Ec)
    r2 = referencia(p, 1.2 * q, Ec)

    for variable in r1:
        assert r2[variable] == pytest.approx(1.2 * r1[variable])
