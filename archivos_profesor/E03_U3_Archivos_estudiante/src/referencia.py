
"""Referencia Euler-Bernoulli, independiente del solver.
Unidades: N, mm y MPa.
"""

def seccion(p, Ec):
    """Calcula el eje neutro y la rigidez a flexion."""

    # Datos geometricos y propiedades de los materiales
    b = p["b_mm"]
    hm = p["hm_mm"]
    hc = p["hc_mm"]
    Em = p["Em_MPa"]

    # Areas de las dos capas
    Am = b * hm
    Ac = b * hc

    # Posicion de los centroides
    ym = hm / 2
    yc = hm + hc / 2

    # Posicion del eje neutro
    ybar = (Em * Am * ym + Ec * Ac * yc) / (Em * Am + Ec * Ac)

    # Momentos de inercia de cada capa
    Im = b * hm**3 / 12
    Ic = b * hc**3 / 12

    # Rigidez a flexion de la seccion compuesta
    D = Em * (Im + Am * (ym - ybar)**2)
    D += Ec * (Ic + Ac * (yc - ybar)**2)

    return ybar, D


def referencia(p, q, Ec):
    """Calcula flecha, reacciones y tensiones teoricas.
    No sustituye los resultados del solver.
    """

    L = p["L_mm"]
    hm = p["hm_mm"]
    hc = p["hc_mm"]
    Em = p["Em_MPa"]

    # Eje neutro y rigidez
    ybar, D = seccion(p, Ec)

    # Centroides de los materiales
    ym = hm / 2
    yc = hm + hc / 2

    # Reacciones verticales en los apoyos
    RAy = q * L / 2
    RBy = q * L / 2

    # Momento flector maximo
    M = q * L**2 / 8

    # Magnitud de la flecha central
    flecha = 5 * q * L**4 / (384 * D)

    # Tensiones longitudinales en los centroides
    sx_m = -Em * M * (ym - ybar) / D
    sx_c = -Ec * M * (yc - ybar) / D

    return {
        "flecha_mm": flecha,
        "RAy_N": RAy,
        "RBy_N": RBy,
        "sx_m_MPa": sx_m,
        "sx_c_MPa": sx_c
    }

