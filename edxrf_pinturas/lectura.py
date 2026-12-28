import numpy as np

def leer_mca(nombre_archivo):
    datos = []
    metadata = {}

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

            elif " - " in linea:
                clave, valor = linea.split(" - ", 1)
                metadata[clave.strip()] = valor.strip()

    return np.array(datos), metadata



espectro1, info1 = leer_mca("1_ICO_20260604.mca")
espectro2, info2 = leer_mca("2_VINITEX_20260604.mca")
espectro3, info3 = leer_mca("3_CORONA_20260604.mca")


#print("Canales:", len(espectro))
#print("Tiempo vivo:", info.get("LIVE_TIME"))



import matplotlib.pyplot as plt
import numpy as np

canales1 = np.arange(len(espectro1))
energia1 = 0.0127328*canales1 + 0.405863

canales2 = np.arange(len(espectro2))
energia2 = 0.0127328*canales2 + 0.405863

canales3 = np.arange(len(espectro3))
energia3 = 0.0127328*canales3 + 0.405863


from scipy.signal import find_peaks, peak_widths
from scipy.integrate import trapezoid
# -------------------------
# Encontrar picos
# -------------------------
espectros = [espectro1, espectro2, espectro3]
energias = [energia1, energia2, energia3]

for i in range(3):
    picos, propiedades = find_peaks(
        espectros[i],
        prominence=5000
    )

    # -------------------------
    # Calcular FWHM
    # -------------------------

    resultados = peak_widths(
        espectros[i],
        picos,
        rel_height=0.5
    )

    anchos = resultados[0]
    izq = resultados[2]
    der = resultados[3]

    # -------------------------
    # Analizar cada pico
    # -------------------------


    for j, pico in enumerate(picos):

        # convertir índices fraccionarios a enteros
        idx_izq = int(np.floor(izq[j]))
        idx_der = int(np.ceil(der[j]))

        # energías del FWHM
        E_izq = energias[i][idx_izq]
        E_der = energias[i][idx_der]
        
        FWHM = E_der - E_izq

        # integración del área
        area = trapezoid(
            espectros[i][idx_izq:idx_der+1],
            energias[i][idx_izq:idx_der+1]
        )

        if j == 0:
            cal = area
            cuentas_roi = espectros[i][idx_izq:idx_der+1]

            G = np.sum(cuentas_roi)

            deltaE = energias[i][1] - energias[i][0]

            sigma_tit = np.sqrt(G) * deltaE
            sigma_area = sigma_tit

        if j == 1:
            tit = area
            cuentas_roi = espectros[i][idx_izq:idx_der+1]

            G = np.sum(cuentas_roi)

            deltaE = energias[i][1] - energias[i][0]

            sigma_cal = np.sqrt(G) * deltaE
            sigma_area = sigma_cal
    


        print(f"\nPico {j+1}")
        print(f"Energía pico = {energias[i][pico]:.3f} keV")
        print(f"FWHM = {FWHM:.3f} keV")
        print(f"Área = {area:.0f} ± {sigma_area:.0f}")

    ratio = tit/cal

    sigma_ratio = ratio*np.sqrt(
        (sigma_tit/tit)**2 +
        (sigma_cal/cal)**2
    )
    print(f"Razón = {ratio:.3f} ± {sigma_ratio:.3f}")














plt.figure(figsize=(10,5))
plt.plot(energia1, espectro1)
plt.plot(energia2, espectro2)
plt.plot(energia3, espectro3)
plt.xlabel("Energía (keV)")
plt.ylabel("Cuentas")
plt.title("Espectro XRF")
plt.legend(["ICO", "VINITEX", "CORONA"])
plt.grid(True, alpha=0.3)
plt.xticks(np.arange(0, 27, 2))
plt.show()