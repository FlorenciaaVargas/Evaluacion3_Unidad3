
"""Graficos de convergencia y sensibilidad de la viga bicapa."""

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from postproceso import leer_resultados
from referencia import referencia


ROOT = Path(__file__).resolve().parents[1]

FIGURAS = ROOT / "informe" / "figures"

VARIABLES = [
    ("u_c_mm", "Desplazamiento vertical (mm)"),
    ("sx_m_MPa", "Tension en madera (MPa)"),
    ("sx_c_MPa", "Tension en hormigon (MPa)")
]


def guardar_figura(fig, nombre):

    FIGURAS.mkdir(parents=True, exist_ok=True)

    fig.savefig(
        FIGURAS / (nombre + ".png"),
        dpi=300,
        bbox_inches="tight"
    )

    fig.savefig(
        FIGURAS / (nombre + ".pdf"),
        bbox_inches="tight"
    )

    plt.close(fig)


def grafico_convergencia(resultados, p):

    resultados = sorted(
        resultados,
        key=lambda r: int(r["nelem"])
    )

    ref = referencia(
        p,
        p["q_N_mm"],
        p["Ec_MPa"]
    )

    valores_ref = [
        -ref["flecha_mm"],
        ref["sx_m_MPa"],
        ref["sx_c_MPa"]
    ]

    etiquetas = [
        r["malla"] for r in resultados
    ]

    fig, ejes = plt.subplots(
        1, 3, figsize=(11, 3.5)
    )

    for ax, (variable, titulo), teorico in zip(
        ejes, VARIABLES, valores_ref
    ):

        valores = [
            r[variable] for r in resultados
        ]

        ax.plot(
            etiquetas,
            valores,
            marker="o",
            label="PyMAPDL"
        )

        ax.axhline(
            teorico,
            linestyle="--",
            color="gray",
            label="Euler-Bernoulli"
        )

        ax.set_xlabel("Malla")
        ax.set_ylabel(titulo)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)

    fig.tight_layout()

    guardar_figura(fig, "convergencia")


def grafico_sensibilidad(resultados):

    modulos = sorted({
        r["Ec_MPa"] for r in resultados
    })

    fig, ejes = plt.subplots(
        1, 3, figsize=(11, 3.5)
    )

    for ax, (variable, titulo) in zip(
        ejes, VARIABLES
    ):

        for Ec in modulos:

            grupo = sorted(
                [
                    r for r in resultados
                    if r["Ec_MPa"] == Ec
                ],
                key=lambda r: r["q_N_mm"]
            )

            cargas = [
                r["q_N_mm"] for r in grupo
            ]

            valores = [
                r[variable] for r in grupo
            ]

            ax.plot(
                cargas,
                valores,
                marker="o",
                label=f"Ec = {Ec:.0f} MPa"
            )

        ax.set_xlabel("Carga q (N/mm)")
        ax.set_ylabel(titulo)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)

    fig.tight_layout()

    guardar_figura(fig, "sensibilidad")


def main():

    parser = argparse.ArgumentParser(
        description="Graficos de la viga bicapa"
    )

    parser.add_argument(
        "--convergencia",
        type=Path,
        required=True
    )

    parser.add_argument(
        "--parametrico",
        type=Path,
        required=True
    )

    args = parser.parse_args()

    p = json.loads(
        (ROOT / "datos/modelo.json").read_text()
    )

    conv = leer_resultados(args.convergencia)
    param = leer_resultados(args.parametrico)

    if len(conv) != 3 or {
        r["malla"] for r in conv
    } != {"M1", "M2", "M3"}:
        raise ValueError(
            "Se requieren M1, M2 y M3 validas"
        )

    if any(
        r["q_N_mm"] != p["q_N_mm"]
        or r["Ec_MPa"] != p["Ec_MPa"]
        for r in conv
    ):
        raise ValueError(
            "Entradas incorrectas en convergencia"
        )

    esperados = {
        (q, Ec)
        for q in [6.4, 8.0, 9.6]
        for Ec in [24000.0, 30000.0, 36000.0]
    }

    if len(param) != 9 or {
        (r["q_N_mm"], r["Ec_MPa"])
        for r in param
    } != esperados:
        raise ValueError(
            "Se requieren los nueve casos validos"
        )

    if len({r["malla"] for r in param}) != 1:
        raise ValueError(
            "El estudio requiere una sola malla"
        )

    grafico_convergencia(conv, p)
    grafico_sensibilidad(param)

    print("Graficos generados correctamente.")
    print("Carpeta:", FIGURAS)


if __name__ == "__main__":
    main()
