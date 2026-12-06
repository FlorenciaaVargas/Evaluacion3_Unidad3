
"""Funciones para verificar los resultados numericos."""

import math


def error_relativo(valor, referencia):
    """Calcula el error relativo en porcentaje."""

    if not math.isfinite(valor) or not math.isfinite(referencia):
        raise ValueError("Los valores deben ser finitos")

    if referencia == 0:
        raise ValueError("La referencia no puede ser cero")

    return 100 * abs(valor - referencia) / abs(referencia)


def equilibrio(RAy, RBy, q, L):
    """Comprueba el equilibrio vertical de la viga."""

    carga_total = q * L
    reacciones = RAy + RBy

    error = error_relativo(reacciones, carga_total)

    return {
        "error_pct": error,
        "tolerancia_pct": 0.1,
        "cumple": error <= 0.1
    }


def convergencia(anterior, fina, tolerancia,
                 atol=1e-8):
    """Compara dos resultados de distintas mallas."""

    if not math.isfinite(anterior) or not math.isfinite(fina):
        raise ValueError("Los valores deben ser finitos")

    if abs(fina) <= atol:
        diferencia = abs(fina - anterior)

        return {
            "valor": diferencia,
            "tolerancia": atol,
            "tipo": "absoluto",
            "cumple": diferencia <= atol
        }

    error = error_relativo(anterior, fina)

    return {
        "valor": error,
        "tolerancia": tolerancia,
        "tipo": "porcentual",
        "cumple": error <= tolerancia
    }
