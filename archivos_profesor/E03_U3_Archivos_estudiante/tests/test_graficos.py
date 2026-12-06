
"""Pruebas de graficos con datos sinteticos.
No corresponden a resultados de ANSYS.
"""

import sys
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "src"))

import graficos


@pytest.fixture
def parametros():

    return json.loads(
        (ROOT / "datos/modelo.json").read_text()
    )


def test_grafico_convergencia(tmp_path, monkeypatch,
                             parametros):

    monkeypatch.setattr(
        graficos, "FIGURAS", tmp_path
    )

    # Datos ficticios para comprobar el programa.
    resultados = [
        {
            "malla": "M1",
            "nelem": 320,
            "u_c_mm": -3.70,
            "sx_m_MPa": 1.40,
            "sx_c_MPa": -4.20
        },
        {
            "malla": "M2",
            "nelem": 1280,
            "u_c_mm": -3.80,
            "sx_m_MPa": 1.45,
            "sx_c_MPa": -4.35
        },
        {
            "malla": "M3",
            "nelem": 5120,
            "u_c_mm": -3.82,
            "sx_m_MPa": 1.47,
            "sx_c_MPa": -4.40
        }
    ]

    graficos.grafico_convergencia(
        resultados, parametros
    )

    assert (tmp_path / "convergencia.png").is_file()
    assert (tmp_path / "convergencia.pdf").is_file()

    assert (
        tmp_path / "convergencia.png"
    ).stat().st_size > 0

    assert (
        tmp_path / "convergencia.pdf"
    ).stat().st_size > 0


def test_grafico_sensibilidad(tmp_path, monkeypatch):

    monkeypatch.setattr(
        graficos, "FIGURAS", tmp_path
    )

    resultados = []

    # Datos sinteticos para nueve combinaciones.
    for Ec in [24000.0, 30000.0, 36000.0]:

        for q in [6.4, 8.0, 9.6]:

            factor = q / 8.0
            rigidez = 30000.0 / Ec

            resultados.append({
                "Ec_MPa": Ec,
                "q_N_mm": q,
                "u_c_mm": -3.8 * factor * rigidez,
                "sx_m_MPa": 1.5 * factor,
                "sx_c_MPa": -4.4 * factor
            })

    graficos.grafico_sensibilidad(resultados)

    assert (tmp_path / "sensibilidad.png").is_file()
    assert (tmp_path / "sensibilidad.pdf").is_file()

    assert (
        tmp_path / "sensibilidad.png"
    ).stat().st_size > 0

    assert (
        tmp_path / "sensibilidad.pdf"
    ).stat().st_size > 0
