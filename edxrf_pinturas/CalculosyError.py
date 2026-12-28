"""
Cálculo de área ROI, incertidumbre y razón Ti/Ca - Pinturas blancas
comerciales (ICO, Viniltex, Corona)

Este script SOLO calcula los resultados finales reportados en el
Cuadro 2 del artículo: área neta de Ca y Ti (con su incertidumbre) y la
razón Ti/Ca. No incluye el proceso de verificación de calibración,
análisis de la placa, ni diagnósticos exploratorios de picos -esas
etapas ya se completaron y sus resultados (la calibración corregida
usada aquí) están validados en el análisis completo del proyecto.
"""

import numpy as np
from scipy.integrate import trapezoid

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

# Energías teóricas Kα de los elementos de interés (keV)
E_CA_KALPHA = 3.69
E_TI_KALPHA = 4.51

# Semiancho de la ventana ROI alrededor de cada energía teórica (keV)
SEMIANCHO_ROI = 0.25

# Sustracción de fondo (Bremsstrahlung) mediante línea base lineal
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
# ÁREA ROI E INCERTIDUMBRE
# ---------------------------------------------------------------------

def indices_ventana_roi(energias, energia_central, semiancho):
    """Índices del arreglo 'energias' que delimitan una ventana ROI."""
    idx_izq = int(np.argmin(np.abs(energias - (energia_central - semiancho))))
    idx_der = int(np.argmin(np.abs(energias - (energia_central + semiancho))))
    return idx_izq, idx_der


def area_y_error(cuentas, energias, idx_izq, idx_der, restar_fondo=True):
    """
    Integra el área neta bajo la curva entre idx_izq e idx_der (línea
    base lineal para estimar y restar el fondo continuo), y calcula su
    incertidumbre estadística de conteo de fotones (Poisson):

        sigma_N = sqrt(G + B)

    donde G es la suma de cuentas brutas en la ventana y B la suma de
    cuentas de fondo estimadas en esa misma ventana. sigma_N se
    convierte a las mismas unidades del área integrada multiplicando
    por el ancho de canal en energía (M_CAL).

    Devuelve (area, sigma_area).
    """
    y = cuentas[idx_izq:idx_der + 1].astype(float)
    x = energias[idx_izq:idx_der + 1]

    if restar_fondo:
        fondo = np.linspace(y[0], y[-1], len(y))
        y_neto = y - fondo
        y_neto[y_neto < 0] = 0.0
    else:
        fondo = np.zeros_like(y)
        y_neto = y

    area = trapezoid(y_neto, x)

    G = np.sum(y)
    B = np.sum(fondo)
    sigma_area = np.sqrt(max(G + B, 0.0)) * M_CAL

    return area, sigma_area


# ---------------------------------------------------------------------
# CÁLCULO PRINCIPAL: ÁREA Ca, ÁREA Ti, RAZÓN Ti/Ca
# ---------------------------------------------------------------------

def calcular_resultados(archivos):
    """
    Para cada muestra, calcula el área neta de Ca y Ti (con
    incertidumbre) y la razón Ti/Ca (con incertidumbre propagada por
    suma en cuadratura de errores relativos).

    Devuelve un diccionario:
    {marca: {"area_ca", "sigma_ca", "area_ti", "sigma_ti",
             "razon_ti_ca", "sigma_ratio"}}
    """
    resultados = {}

    for marca, archivo in archivos.items():
        cuentas = leer_mca(archivo)
        canales = np.arange(len(cuentas))
        energias = canal_a_energia(canales)

        idx_izq, idx_der = indices_ventana_roi(energias, E_CA_KALPHA, SEMIANCHO_ROI)
        area_ca, sigma_ca = area_y_error(cuentas, energias, idx_izq, idx_der, RESTAR_FONDO)

        idx_izq, idx_der = indices_ventana_roi(energias, E_TI_KALPHA, SEMIANCHO_ROI)
        area_ti, sigma_ti = area_y_error(cuentas, energias, idx_izq, idx_der, RESTAR_FONDO)

        razon_ti_ca = area_ti / area_ca
        sigma_ratio = razon_ti_ca * np.sqrt(
            (sigma_ti / area_ti) ** 2 + (sigma_ca / area_ca) ** 2
        )

        resultados[marca] = {
            "area_ca": area_ca,
            "sigma_ca": sigma_ca,
            "area_ti": area_ti,
            "sigma_ti": sigma_ti,
            "razon_ti_ca": razon_ti_ca,
            "sigma_ratio": sigma_ratio,
        }

    return resultados


def imprimir_tabla(resultados):
    """Imprime una tabla resumen con los resultados de todas las muestras."""
    print(f"{'Muestra':<10} {'Área Ca (u.a.)':<20} {'Área Ti (u.a.)':<20} {'Razón Ti/Ca':<15}")
    print("-" * 65)
    for marca, r in resultados.items():
        area_ca_str = f"{r['area_ca']:.1f} ± {r['sigma_ca']:.1f}"
        area_ti_str = f"{r['area_ti']:.1f} ± {r['sigma_ti']:.1f}"
        ratio_str = f"{r['razon_ti_ca']:.3f} ± {r['sigma_ratio']:.3f}"
        print(f"{marca:<10} {area_ca_str:<20} {area_ti_str:<20} {ratio_str:<15}")


# ---------------------------------------------------------------------
# EJECUCIÓN
# ---------------------------------------------------------------------

if __name__ == "__main__":
    resultados = calcular_resultados(ARCHIVOS)
    imprimir_tabla(resultados)