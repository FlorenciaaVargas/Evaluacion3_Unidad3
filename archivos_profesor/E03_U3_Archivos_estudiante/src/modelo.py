
"""Modelo estructural de la viga bicapa mediante PyMAPDL."""

import math
from malla_2d import crear_malla, fuerzas_superiores


def propiedades(mapdl, p, Ec):
    """Define el elemento, espesor y materiales."""

    # Elemento bidimensional
    mapdl.et(1, 182)
    mapdl.keyopt(1, 1, 2)
    mapdl.keyopt(1, 3, 3)

    # Espesor de la viga
    mapdl.r(1, p["b_mm"])

    # Material 1: madera
    mapdl.mp("EX", 1, p["Em_MPa"])
    mapdl.mp("PRXY", 1, p["num"])

    # Material 2: hormigon
    mapdl.mp("EX", 2, Ec)
    mapdl.mp("PRXY", 2, p["nuc"])

    # Activar elemento y constante real
    mapdl.type(1)
    mapdl.real(1)


def contorno_y_carga(mapdl, malla, q):
    """Aplica los apoyos y las fuerzas nodales."""

    mapdl.allsel("ALL")

    # Apoyo izquierdo articulado
    mapdl.d(malla.apoyo_a, "UX", 0)
    mapdl.d(malla.apoyo_a, "UY", 0)

    # Apoyo derecho movil
    mapdl.d(malla.apoyo_b, "UY", 0)

    # Fuerzas verticales en los nodos superiores
    for nodo, fuerza in fuerzas_superiores(malla, q):
        mapdl.f(int(nodo), "FY", float(fuerza))

    mapdl.allsel("ALL")


def extraer(mapdl, malla):
    """Obtiene los resultados del modelo resuelto."""

    mapdl.allsel("ALL")

    # Desplazamiento vertical central
    u_c = mapdl.get_value(
        "NODE", malla.consulta_u, "U", "Y"
    )

    # Reacciones verticales
    RAy = mapdl.get_value(
        "NODE", malla.apoyo_a, "RF", "FY"
    )

    RBy = mapdl.get_value(
        "NODE", malla.apoyo_b, "RF", "FY"
    )

    # Tension longitudinal en madera
    mapdl.esel("S", "MAT", "", 1)

    sx_m = mapdl.get_value(
        "NODE", malla.consulta_m, "S", "X"
    )

    # Tension longitudinal en hormigon
    mapdl.allsel("ALL")
    mapdl.esel("S", "MAT", "", 2)

    sx_c = mapdl.get_value(
        "NODE", malla.consulta_c, "S", "X"
    )

    # Restaurar todas las selecciones
    mapdl.allsel("ALL")

    return {
        "u_c_mm": float(u_c),
        "RAy_N": float(RAy),
        "RBy_N": float(RBy),
        "sx_m_MPa": float(sx_m),
        "sx_c_MPa": float(sx_c)
    }


def ejecutar_caso(mapdl, p, malla_data, q, Ec, log_path):

    mapdl.finish()
    mapdl.clear()
    mapdl.prep7()

    propiedades(mapdl, p, Ec)

    # Geometria suministrada por el profesor
    m = crear_malla(
        malla_data["nx"],
        malla_data["nym"],
        malla_data["nyc"],
        p["L_mm"],
        p["hm_mm"],
        p["hc_mm"]
    )

    # Crear nodos y elementos
    with mapdl.non_interactive:

        for nid, x, y in m.nodos:
            mapdl.n(int(nid), float(x), float(y), 0.0)

        for eid, mat, n1, n2, n3, n4 in m.elementos:
            mapdl.mat(int(mat))
            mapdl.e(int(n1), int(n2), int(n3), int(n4))

    contorno_y_carga(mapdl, m, q)

    # Solucion estatica lineal
    mapdl.allsel("ALL")
    mapdl.finish()
    mapdl.slashsolu()

    mapdl.antype("STATIC")
    mapdl.nlgeom("OFF")
    mapdl.acel(0, 0, 0)
    mapdl.outres("ALL", "ALL")

    response = mapdl.solve()

    # Guardar registro de ejecucion
    log_path.write_text(str(response), encoding="utf-8")

    # Postproceso
    mapdl.finish()
    mapdl.post1()
    mapdl.set("LAST")
    mapdl.rsys(0)
    mapdl.allsel("ALL")

    out = extraer(mapdl, m)

    # Comprobar que los resultados sean validos
    for key in [
        "u_c_mm",
        "RAy_N",
        "RBy_N",
        "sx_m_MPa",
        "sx_c_MPa" ]:
        if key not in out or not math.isfinite(float(out[key])):
            raise ValueError("Salida ausente/no finita: " + key)

    mapdl.allsel("ALL")
    mapdl.finish()

    return dict(
        out,
        nelem=len(m.elementos),
        nnodos=len(m.nodos))