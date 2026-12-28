"""
Verificación de la contribución de la placa (sustrato sin pintura) -
Soporte para el artículo (Sección 4.1: "la medición del sustrato sin
pintura mostró una contribución no despreciable en la ventana de
energía del Ca, ~17-31% del área neta medida en las muestras")

Este script:
1. Calcula el área neta de Ca en el espectro de la PLACA (sin pintura),
   usando exactamente el mismo método (ventana ROI + sustracción de
   fondo lineal) que se aplica a las pinturas.
2. Calcula el área neta de Ca en cada una de las tres pinturas, con el
   mismo método.
3. Reporta qué porcentaje del área de Ca medida en cada pintura podría
   explicarse por la contribución del sustrato -evidencia numérica
   directa de la afirmación hecha en el artículo.
"""

import numpy as np
from scipy.integrate import trapezoid

# ---------------------------------------------------------------------
# CONFIGURACIÓN
# ---------------------------------------------------------------------

ARCHIVO_PLACA = "placa_20260604.mca"

ARCHIVOS_PINTURAS = {
    "ICO":     "1_ICO_20260604.mca",
    "Viniltex": "2_VINITEX_20260604.mca",
    "Corona":  "3_CORONA_20260604.mca",
}

# Calibración instrumental corregida (misma usada en todo el análisis)
M_CAL = 0.012756    # keV/canal
E0_CAL = -0.407321  # keV

# Energía teórica Kα del Ca (keV) y semiancho de la ventana ROI
E_CA_KALPHA = 3.69
SEMIANCHO_ROI = 0.25

RESTAR_FONDO = True


# ---------------------------------------------------------------------
# LECTURA Y CALIBRACIÓN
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


# ---------------------------------------------------------------------
# ÁREA ROI (mismo método que en el cálculo de Ti/Ca de las pinturas)
# ---------------------------------------------------------------------

def indices_ventana_roi(energias, energia_central, semiancho):
    idx_izq = int(np.argmin(np.abs(energias - (energia_central - semiancho))))
    idx_der = int(np.argmin(np.abs(energias - (energia_central + semiancho))))
    return idx_izq, idx_der


def area_ca(archivo, restar_fondo=True):
    """
    Calcula el área neta de Ca (ventana ROI + sustracción de fondo
    lineal) para el archivo .mca indicado.
    """
    cuentas = leer_mca(archivo)
    canales = np.arange(len(cuentas))
    energias = canal_a_energia(canales)

    idx_izq, idx_der = indices_ventana_roi(energias, E_CA_KALPHA, SEMIANCHO_ROI)
    y = cuentas[idx_izq:idx_der + 1].astype(float)
    x = energias[idx_izq:idx_der + 1]

    if restar_fondo:
        fondo = np.linspace(y[0], y[-1], len(y))
        y_neto = y - fondo
        y_neto[y_neto < 0] = 0.0
    else:
        y_neto = y

    return trapezoid(y_neto, x)


# ---------------------------------------------------------------------
# EJECUCIÓN
# ---------------------------------------------------------------------

if __name__ == "__main__":
    area_placa = area_ca(ARCHIVO_PLACA, RESTAR_FONDO)

    print("=" * 70)
    print("CONTRIBUCIÓN DE LA PLACA (sustrato sin pintura) AL ÁREA DE Ca")
    print("=" * 70)
    print(f"Ventana ROI de Ca: {E_CA_KALPHA} ± {SEMIANCHO_ROI} keV\n")
    print(f"Área de Ca en la placa (sin pintura): {area_placa:.1f} u.a.\n")

    print(f"{'Muestra':<12}{'Área Ca pintura (u.a.)':<26}{'% atribuible a la placa':<26}")
    print("-" * 70)

    for marca, archivo in ARCHIVOS_PINTURAS.items():
        area_pintura = area_ca(archivo, RESTAR_FONDO)
        porcentaje = 100 * area_placa / area_pintura
        print(f"{marca:<12}{area_pintura:<26.1f}{porcentaje:<26.1f}")

    print("-" * 70)