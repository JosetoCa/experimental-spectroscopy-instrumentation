"""
Generación de gráficas de espectros EDXRF - Pinturas blancas comerciales
(ICO, Viniltex, Corona)

Este script SOLO produce las gráficas finales usadas en el artículo.
No incluye el proceso de verificación de calibración, análisis de la
placa, ni cálculo de incertidumbres -esas etapas ya se completaron y
sus resultados (la calibración corregida usada aquí) están validados
en el análisis completo del proyecto.
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# CONFIGURACIÓN
# ---------------------------------------------------------------------

ARCHIVOS = {
    "ICO":     "1_ICO_20260604.mca",
    "Viniltex": "2_VINITEX_20260604.mca",
    "Corona":  "3_CORONA_20260604.mca",
}

# Calibración instrumental corregida: E(canal) = M_CAL * canal + E0_CAL
# Obtenida por ajuste lineal (mínimos cuadrados) entre el canal del pico
# más intenso de 4 elementos puros de referencia (Si, V, Cu, Bi) y su
# energía característica tabulada. Ver el análisis completo del
# proyecto para el detalle de cómo se determinó y validó.
M_CAL = 0.012756    # keV/canal
E0_CAL = -0.407321  # keV

# Energías teóricas de las líneas de interés (keV)
E_CA_KALPHA = 3.69
E_CA_KBETA = 4.01
E_TI_KALPHA = 4.51
E_TI_KBETA = 4.93


# ---------------------------------------------------------------------
# LECTURA DE ARCHIVOS .mca Y CONVERSIÓN A ENERGÍA
# ---------------------------------------------------------------------

def leer_mca(nombre_archivo):
    """Lee un archivo .mca y devuelve el arreglo de cuentas por canal."""
    datos = []
    with open(nombre_archivo, "r", encoding="latin-1") as f:
        leyendo_datos = False
        for linea in f:
            linea = linea.strip()
            if linea == "<<DATA>>":
                leyendo_datos = True
                continue
            if linea.startswith("<<END>>"):
                leyendo_datos = False
                continue
            if leyendo_datos:
                try:
                    datos.append(int(linea))
                except ValueError:
                    pass
    return np.array(datos)


def canal_a_energia(canales):
    """Convierte números de canal a energía (keV) usando la calibración."""
    return M_CAL * canales + E0_CAL


def cargar_espectros(archivos):
    """
    Lee todos los archivos y devuelve un diccionario:
    {marca: (energias, cuentas)}
    """
    espectros = {}
    for marca, archivo in archivos.items():
        cuentas = leer_mca(archivo)
        canales = np.arange(len(cuentas))
        energias = canal_a_energia(canales)
        espectros[marca] = (energias, cuentas)
    return espectros


# ---------------------------------------------------------------------
# GRÁFICA 1: Espectro completo (0-27 keV), las 3 muestras superpuestas
# ---------------------------------------------------------------------

def graficar_espectro_completo(espectros, nombre_archivo="espectro_completo.png"):
    plt.figure(figsize=(10, 5))
    for marca, (energias, cuentas) in espectros.items():
        plt.plot(energias, cuentas, label=marca, linewidth=1.2)

    plt.xlabel("Energía (keV)", fontsize=11)
    plt.ylabel("Cuentas", fontsize=11)
    plt.xticks(np.arange(0, 27, 2))
    plt.legend(fontsize=10)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(nombre_archivo, dpi=300, bbox_inches="tight")
    print(f"Guardada: {nombre_archivo}")
    plt.show()


# ---------------------------------------------------------------------
# GRÁFICA 2: Zoom Ca/Ti para publicación (subplots apilados verticalmente)
# ---------------------------------------------------------------------

def graficar_individuales(espectros, e_min=3.0, e_max=5.5, prefijo="figura2"):
    """
    Genera UN archivo PNG independiente por cada muestra (no un único
    archivo con subplots combinados). Cada imagen se guarda como
    "{prefijo}_{marca}.png" -por ejemplo, figura2_ICO.png.

    No se incluye un título interno con el nombre de la marca: al
    presentarse como figuras individuales en el artículo, cada una
    llevará su propio \\caption en LaTeX que ya identifica la muestra,
    así que un título dentro de la imagen sería redundante (mismo
    criterio aplicado a la gráfica del espectro completo).
    """
    archivos_generados = []

    for marca, (energias, cuentas) in espectros.items():
        mascara = (energias >= e_min) & (energias <= e_max)

        plt.figure(figsize=(7, 4))
        plt.plot(energias[mascara], cuentas[mascara], color="#1f77b4", linewidth=1.3)
        plt.axvline(E_CA_KALPHA, color="#2ca02c", linestyle="--", linewidth=1.1,
                    label=r"Ca $K\alpha$ (3.69 keV)")
        plt.axvline(E_CA_KBETA, color="#2ca02c", linestyle=":", linewidth=1.1,
                    label=r"Ca $K\beta$ (4.01 keV)")
        plt.axvline(E_TI_KALPHA, color="#d62728", linestyle="--", linewidth=1.1,
                    label=r"Ti $K\alpha$ (4.51 keV)")
        plt.axvline(E_TI_KBETA, color="#d62728", linestyle=":", linewidth=1.1,
                    label=r"Ti $K\beta$ (4.93 keV)")

        plt.xlabel("Energía (keV)", fontsize=11)
        plt.ylabel("Cuentas", fontsize=11)
        plt.tick_params(labelsize=9)
        plt.legend(fontsize=8.5, loc="upper right", framealpha=0.9)
        plt.grid(True, alpha=0.25)
        plt.tight_layout()

        nombre_archivo = f"{prefijo}_{marca}.png"
        plt.savefig(nombre_archivo, dpi=300, bbox_inches="tight")
        print(f"Guardada: {nombre_archivo}")
        archivos_generados.append(nombre_archivo)
        plt.show()

    return archivos_generados
def graficar_subplots(espectros,
                      e_min=3.0,
                      e_max=5.5,
                      nombre_archivo="figura2_subplots.png"):

    fig, axs = plt.subplots(
        1, 3,
        figsize=(17, 5),
        sharex=True,
        sharey=True
    )

    marcas = list(espectros.keys())

    for i, (ax, marca) in enumerate(zip(axs, marcas)):

        energias, cuentas = espectros[marca]

        mascara = (energias >= e_min) & (energias <= e_max)

        ax.plot(
            energias[mascara],
            cuentas[mascara],
            color="#1f77b4",
            linewidth=2
        )

        # Líneas características
        ax.axvline(E_CA_KALPHA,
                   color="#2ca02c",
                   linestyle="--",
                   linewidth=1.8)

        ax.axvline(E_CA_KBETA,
                   color="#2ca02c",
                   linestyle=":",
                   linewidth=1.8)

        ax.axvline(E_TI_KALPHA,
                   color="#d62728",
                   linestyle="--",
                   linewidth=1.8)

        ax.axvline(E_TI_KBETA,
                   color="#d62728",
                   linestyle=":",
                   linewidth=1.8)

        ax.set_xlim(e_min, e_max)
        ax.set_ylim(0, 28000)

        ax.set_title(
            marca,
            fontsize=18,
            fontweight="bold"
        )

        ax.grid(True, alpha=0.30)

        ax.tick_params(
            axis="both",
            labelsize=15
        )

        # Sólo el primer panel muestra las etiquetas del eje Y
        if i > 0:
            ax.tick_params(labelleft=False)

    # Etiquetas comunes
    fig.supxlabel(
        "Energía (keV)",
        fontsize=18
    )

    fig.supylabel(
        "Cuentas",
        fontsize=18
    )

    # Leyenda única
    handles = [
        plt.Line2D([], [], color="#2ca02c",
                   linestyle="--",
                   linewidth=2,
                   label=r"Ca $K\alpha$"),

        plt.Line2D([], [], color="#2ca02c",
                   linestyle=":",
                   linewidth=2,
                   label=r"Ca $K\beta$"),

        plt.Line2D([], [], color="#d62728",
                   linestyle="--",
                   linewidth=2,
                   label=r"Ti $K\alpha$"),

        plt.Line2D([], [], color="#d62728",
                   linestyle=":",
                   linewidth=2,
                   label=r"Ti $K\beta$")
    ]

    fig.legend(
        handles=handles,
        loc="upper center",
        ncol=4,
        fontsize=14,
        frameon=True,
        bbox_to_anchor=(0.5, 1.04)
    )

    plt.tight_layout(rect=[0.03, 0.03, 1, 0.92])

    plt.savefig(
        nombre_archivo,
        dpi=600,
        bbox_inches="tight"
    )

    print(f"Guardada: {nombre_archivo}")

    plt.show()


# ---------------------------------------------------------------------
# EJECUCIÓN
# ---------------------------------------------------------------------

if __name__ == "__main__":
    plt.rcParams.update({
    "font.size": 15,
    "axes.labelsize": 18,
    "xtick.labelsize": 15,
    "ytick.labelsize": 15,
    "legend.fontsize": 13,
})
    espectros = cargar_espectros(ARCHIVOS)

    graficar_espectro_completo(espectros)
    graficar_individuales(espectros)
    graficar_subplots(espectros)