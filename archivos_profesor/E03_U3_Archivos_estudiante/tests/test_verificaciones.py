
"""Pruebas de las funciones de verificacion."""

import pytest

from src.verificaciones import (
    error_relativo,
    equilibrio,
    convergencia
)


def test_error_relativo():
    assert error_relativo(98, 100) == pytest.approx(2)


def test_equilibrio_correcto():
    r = equilibrio(20000, 20000, 8, 5000)

    assert r["error_pct"] == pytest.approx(0)
    assert r["cumple"] is True


def test_equilibrio_incorrecto():
    r = equilibrio(19000, 20000, 8, 5000)

    assert r["error_pct"] == pytest.approx(2.5)
    assert r["cumple"] is False


def test_convergencia_correcta():
    r = convergencia(-3.80, -3.85, 2)

    assert r["cumple"] is True


def test_convergencia_incorrecta():
    r = convergencia(-3.50, -3.85, 2)

    assert r["cumple"] is False


def test_referencia_cero():
    r = convergencia(0, 0, 2)

    assert r["tipo"] == "absoluto"
    assert r["cumple"] is True
