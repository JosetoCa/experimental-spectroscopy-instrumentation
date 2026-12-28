"""
Verificación de calibración instrumental - Soporte para el artículo
(Sección 4.1: desfase entre calibración del software DPPMCA y
calibración derivada directamente de los espectros crudos)

Este script:
1. Identifica el canal del pico más intenso de cada elemento de
   calibración (Si, V, Cu, Bi) a partir de sus archivos .mca crudos.
2. Calcula la energía que le asignaría la calibración reportada por
   el software del detector durante la adquisición, y la compara
   contra la energía teórica tabulada -esto documenta el desfase.
3. Ajusta una calibración independiente (mínimos cuadrados) usando
   esos mismos canales, y reporta la ecuación final usada en el resto
   del análisis.
"""

import numpy as np

# ---------------------------------------------------------------------
# CONFIGURACIÓN
# ---------------------------------------------------------------------

ARCHIVOS_CALIBRACION = {
    "Silicio (Si)": "silicio_20260604.mca",
    "Vanadio (V)":  "vanadio_20260604.mca",
    "Cobre (Cu)":   "cobre_20260604.mca",
    "Bismuto (Bi)": "bismuto_20260604.mca",
}

# Energía teórica de la línea principal usada para calibrar cada
# elemento (keV). Bi se calibra con su línea L, no K, ya que su serie
# K (Z=83) excede el rango operativo del detector (>77 keV).
ENERGIA_TEORICA = {
    "Silicio (Si)": 1.740,   # Kα
    "Vanadio (V)":  4.952,   # Kα
    "Cobre (Cu)":   8.048,   # Kα
    "Bismuto (Bi)": 10.839,  # Lα1
}

# Calibración reportada por el software DPPMCA del detector durante
# la sesión de adquisición (diálogo "Calibrate", ecuación E = A + B*c).
A_SOFTWARE = -0.0253055
B_SOFTWARE = 0.012699


# ---------------------------------------------------------------------
# LECTURA DE ARCHIVOS .mca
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


# ---------------------------------------------------------------------
# PASO 1: IDENTIFICAR EL CANAL DEL PICO PRINCIPAL DE CADA ELEMENTO
# ---------------------------------------------------------------------

def obtener_canales_pico(archivos):
    """
    Para cada elemento, identifica el canal del pico más intenso
    (se asume que corresponde a la línea principal, ya que domina
    ampliamente la señal en un espectro de elemento puro).
    """
    canales = {}
    for elemento, archivo in archivos.items():
        cuentas = leer_mca(archivo)
        canales[elemento] = int(np.argmax(cuentas))
    return canales


# ---------------------------------------------------------------------
# PASO 2: DOCUMENTAR EL DESFASE (calibración del software vs. teórica)
# ---------------------------------------------------------------------

def reportar_desfase_software(canales, energia_teorica, a_software, b_software):
    print("=" * 78)
    print("DESFASE: calibración del software DPPMCA vs. energía teórica")
    print("=" * 78)
    print(f"Ecuación del software:  E(c) = {a_software} + {b_software} * c\n")
    print(f"{'Elemento':<16}{'Canal':<8}{'E software (keV)':<20}"
          f"{'E teórica (keV)':<18}{'Desfase (keV)':<15}")
    print("-" * 78)

    desfases = []
    for elemento, canal in canales.items():
        e_software = a_software + b_software * canal
        e_teorica = energia_teorica[elemento]
        desfase = e_software - e_teorica
        desfases.append(desfase)
        print(f"{elemento:<16}{canal:<8}{e_software:<20.3f}{e_teorica:<18.3f}{desfase:<+15.3f}")

    print("-" * 78)
    print(f"Desfase promedio: {np.mean(desfases):+.3f} keV "
          f"(rango: {np.min(desfases):+.3f} a {np.max(desfases):+.3f} keV)\n")


# ---------------------------------------------------------------------
# PASO 3: CALIBRACIÓN INDEPENDIENTE (ajuste sobre los datos crudos)
# ---------------------------------------------------------------------

def calibracion_independiente(canales, energia_teorica):
    """
    Ajusta una calibración lineal (mínimos cuadrados) directamente
    entre los canales identificados en los espectros crudos y las
    energías teóricas tabuladas. No depende de ninguna calibración
    previa del software.
    """
    elementos = list(canales.keys())
    lista_canales = [canales[e] for e in elementos]
    lista_energias = [energia_teorica[e] for e in elementos]

    m, e0 = np.polyfit(lista_canales, lista_energias, 1)

    print("=" * 78)
    print("CALIBRACIÓN INDEPENDIENTE (ajuste sobre los datos crudos)")
    print("=" * 78)
    print(f"Ecuación resultante:  E(c) = {m:.6f} * c + ({e0:.6f})\n")

    print(f"{'Elemento':<16}{'Canal':<8}{'E ajustada (keV)':<20}"
          f"{'E teórica (keV)':<18}{'Residuo (keV)':<15}")
    print("-" * 78)
    for elemento in elementos:
        canal = canales[elemento]
        e_ajustada = m * canal + e0
        e_teorica = energia_teorica[elemento]
        residuo = e_ajustada - e_teorica
        print(f"{elemento:<16}{canal:<8}{e_ajustada:<20.4f}{e_teorica:<18.3f}{residuo:<+15.4f}")

    print("-" * 78)
    print(f"\nComparación de pendientes: "
          f"m (ajustada) = {m:.6f}  vs.  B (software) = {B_SOFTWARE:.6f}  "
          f"-> diferencia relativa = {100*abs(m - B_SOFTWARE)/B_SOFTWARE:.2f}%\n")

    return m, e0


# ---------------------------------------------------------------------
# EJECUCIÓN
# ---------------------------------------------------------------------

if __name__ == "__main__":
    canales = obtener_canales_pico(ARCHIVOS_CALIBRACION)

    reportar_desfase_software(canales, ENERGIA_TEORICA, A_SOFTWARE, B_SOFTWARE)
    m_final, e0_final = calibracion_independiente(canales, ENERGIA_TEORICA)

    print("=" * 78)
    print("ECUACIÓN FINAL USADA EN EL RESTO DEL ANÁLISIS")
    print("=" * 78)
    print(f"E(c) = {m_final:.6f} * c + ({e0_final:.6f})")