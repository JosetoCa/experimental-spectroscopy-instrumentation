from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from scipy.signal import savgol_filter
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import interp1d

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "pinturas"
FIG_DIR = BASE_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)
# # Ruta del archivo local
# ruta_1 = r"C:\Proyectos\LabI\attachments\1_ICO.csv"
# ruta_2 = r"C:\Proyectos\LabI\attachments\2_vinitex.csv"
# ruta_3 = r"C:\Proyectos\LabI\attachments\3_corona.csv"
# ruta_ruido = r"C:\Proyectos\LabI\attachments\noise.csv"
# ruta_estandar = r"C:\Proyectos\LabI\attachments\estandar.csv"

# ruta_1_e = r"C:\Proyectos\LabI\attachmentse\1_ICO_e.csv"
# ruta_2_e = r"C:\Proyectos\LabI\attachmentse\2_vinitex_e.csv"
# ruta_3_e = r"C:\Proyectos\LabI\attachmentse\3_corona_e.csv"
# ruta_ruido_e= r"C:\Proyectos\LabI\attachmentse\noise_e.csv"
# ruta_estandar_e = r"C:\Proyectos\LabI\attachmentse\estandar_e.csv"



# df_estandar = pd.read_csv(ruta_estandar,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_estandar['lo'] = pd.to_numeric(df_estandar['lo'], errors='coerce')
# df_estandar['intensidad'] = pd.to_numeric(df_estandar['intensidad'], errors='coerce')

# df_1 = pd.read_csv(ruta_1,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_1['lo'] = pd.to_numeric(df_1['lo'], errors='coerce')
# df_1['intensidad'] = pd.to_numeric(df_1['intensidad'], errors='coerce')

# df_2 = pd.read_csv(ruta_2,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_2['lo'] = pd.to_numeric(df_2['lo'], errors='coerce')
# df_2['intensidad'] = pd.to_numeric(df_2['intensidad'], errors='coerce')

# df_3 = pd.read_csv(ruta_3,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_3['lo'] = pd.to_numeric(df_3['lo'], errors='coerce')
# df_3['intensidad'] = pd.to_numeric(df_3['intensidad'], errors='coerce')

# df_ruido = pd.read_csv(ruta_ruido,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_ruido['lo'] = pd.to_numeric(df_ruido['lo'], errors='coerce')
# df_ruido['intensidad'] = pd.to_numeric(df_ruido['intensidad'], errors='coerce')



# df_estandar_e = pd.read_csv(ruta_estandar_e,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_estandar_e['lo'] = pd.to_numeric(df_estandar_e['lo'], errors='coerce')
# df_estandar_e['intensidad'] = pd.to_numeric(df_estandar_e['intensidad'], errors='coerce')

# df_1_e = pd.read_csv(ruta_1_e,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_1_e['lo'] = pd.to_numeric(df_1_e['lo'], errors='coerce')
# df_1_e['intensidad'] = pd.to_numeric(df_1_e['intensidad'], errors='coerce')

# df_2_e = pd.read_csv(ruta_2_e,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_2_e['lo'] = pd.to_numeric(df_2_e['lo'], errors='coerce')
# df_2_e['intensidad'] = pd.to_numeric(df_2_e['intensidad'], errors='coerce')

# df_3_e = pd.read_csv(ruta_3_e,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_3_e['lo'] = pd.to_numeric(df_3_e['lo'], errors='coerce')
# df_3_e['intensidad'] = pd.to_numeric(df_3_e['intensidad'], errors='coerce')

# df_ruido_e = pd.read_csv(ruta_ruido_e,skiprows=54,
#         header=None,
#         names=['lo', 'intensidad'])
# df_ruido_e['lo'] = pd.to_numeric(df_ruido_e['lo'], errors='coerce')
# df_ruido_e['intensidad'] = pd.to_numeric(df_ruido_e['intensidad'], errors='coerce')

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.signal import savgol_filter
# from scipy.ndimage import gaussian_filter1d


# mask1 = (370 < df_estandar["lo"]) & (df_estandar["lo"] < 700)
# I_1 = gaussian_filter1d( df_1['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10) 
# I_2 = gaussian_filter1d( df_2['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10)
# I_3 = gaussian_filter1d( df_3['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10)

# I_e = gaussian_filter1d( df_estandar['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10) 

# reflectancia_1 = I_1/I_e
# reflectancia_2 = I_2/I_e
# reflectancia_3 = I_3/I_e

# plt.plot(df_estandar['lo'][mask1],reflectancia_1)
# plt.plot(df_estandar['lo'][mask1],reflectancia_2)
# plt.plot(df_estandar['lo'][mask1],reflectancia_3)
# plt.show()


# I_1_e = gaussian_filter1d( df_1_e['intensidad'][mask1]-df_ruido_e['intensidad'][mask1], sigma=10) 
# I_2_e = gaussian_filter1d( df_2_e['intensidad'][mask1]-df_ruido_e['intensidad'][mask1], sigma=10)
# I_3_e = gaussian_filter1d( df_3_e['intensidad'][mask1]-df_ruido_e['intensidad'][mask1], sigma=10)

# I_e_e = gaussian_filter1d( df_estandar_e['intensidad'][mask1]-df_ruido_e['intensidad'][mask1], sigma=10) 

# reflectancia_1_e = I_1_e/I_e_e
# reflectancia_2_e = I_2_e/I_e_e
# reflectancia_3_e = I_3_e/I_e_e

# plt.plot(df_estandar['lo'][mask1], reflectancia_1_e)
# plt.plot(df_estandar['lo'][mask1], reflectancia_2_e)
# plt.plot(df_estandar['lo'][mask1], reflectancia_3_e)
# plt.plot(df_estandar['lo'][mask1], np.ones_like(reflectancia_1_e), 'r-')
# plt.show()

#################################################################################

#################################################################################



# Rutas relativas al repositorio
ruta_1 = DATA_DIR / "1_ICO.csv"
ruta_2 = DATA_DIR / "2_vinitex.csv"
ruta_3 = DATA_DIR / "3_corona.csv"
ruta_ruido = DATA_DIR / "noise.csv"
ruta_estandar = DATA_DIR / "estandar.csv"

ruta_1_e = DATA_DIR / "1_ICO_e.csv"
ruta_2_e = DATA_DIR / "2_vinitex_e.csv"
ruta_3_e = DATA_DIR / "3_corona_e.csv"
ruta_ruido_e = DATA_DIR / "noise_e.csv"
ruta_estandar_e = DATA_DIR / "estandar_e.csv"



df_estandar = pd.read_csv(ruta_estandar,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_estandar['lo'] = pd.to_numeric(df_estandar['lo'], errors='coerce')
df_estandar['intensidad'] = pd.to_numeric(df_estandar['intensidad'], errors='coerce')

df_1 = pd.read_csv(ruta_1,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_1['lo'] = pd.to_numeric(df_1['lo'], errors='coerce')
df_1['intensidad'] = pd.to_numeric(df_1['intensidad'], errors='coerce')

df_2 = pd.read_csv(ruta_2,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_2['lo'] = pd.to_numeric(df_2['lo'], errors='coerce')
df_2['intensidad'] = pd.to_numeric(df_2['intensidad'], errors='coerce')

df_3 = pd.read_csv(ruta_3,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_3['lo'] = pd.to_numeric(df_3['lo'], errors='coerce')
df_3['intensidad'] = pd.to_numeric(df_3['intensidad'], errors='coerce')

df_ruido = pd.read_csv(ruta_ruido,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_ruido['lo'] = pd.to_numeric(df_ruido['lo'], errors='coerce')
df_ruido['intensidad'] = pd.to_numeric(df_ruido['intensidad'], errors='coerce')






mask1 = (399 < df_estandar["lo"]) & (df_estandar["lo"] < 701)
I_1 = gaussian_filter1d( df_1['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10) 
I_2 = gaussian_filter1d( df_2['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10)
I_3 = gaussian_filter1d( df_3['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10)

I_e = gaussian_filter1d( df_estandar['intensidad'][mask1]-df_ruido['intensidad'][mask1], sigma=10) 

reflectancia_1 = I_1/I_e
reflectancia_2 = I_2/I_e
reflectancia_3 = I_3/I_e

plt.plot(df_estandar['lo'][mask1],reflectancia_1)
plt.plot(df_estandar['lo'][mask1],reflectancia_2)
plt.plot(df_estandar['lo'][mask1],reflectancia_3)
plt.show()

import matplotlib.pyplot as plt

# Configuración global
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 12,
    "axes.labelsize": 14,
    "axes.titlesize": 14,
    "legend.fontsize": 11,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11
})

fig, ax = plt.subplots(figsize=(7, 5))

ax.plot(
    df_estandar['lo'][mask1],
    reflectancia_1,
    lw=2.0,
    label='ICO'
)

ax.plot(
    df_estandar['lo'][mask1],
    reflectancia_2,
    lw=2.0,
    label='Vinitex'
)

ax.plot(
    df_estandar['lo'][mask1],
    reflectancia_3,
    lw=2.0,
    label='Corona'
)

ax.set_xlabel('Longitud de onda (nm)')
ax.set_ylabel('Reflectancia relativa')
ax.set_xlim(400, 700)

ax.grid(True, alpha=0.3)
ax.legend(frameon=False)

# Estilo más limpio para publicación
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()

plt.savefig(
    FIG_DIR / "reflectancia_difusa.png",
    dpi=600,
    bbox_inches='tight',
    facecolor='white'
)

plt.show()





# ==========================================
# 1. CONSTANTES Y VECTORES ESTÁNDAR (400-700 nm, intervalos de 10 nm)
# ==========================================
longitudes_onda = np.arange(400, 710, 10)

# Distribución espectral relativa del iluminante D65
S_D65 = np.array([
    82.75, 91.49, 93.43, 86.68, 104.86, 117.01, 117.81, 114.86, 115.92, 108.81,
    109.35, 107.80, 104.79, 107.69, 104.41, 104.05, 100.00, 96.33, 95.79, 88.69,
    90.01, 89.60, 87.70, 83.29, 83.70, 80.03, 80.21, 82.28, 78.28, 69.72, 71.61
])

# Funciones de mezcla de color del Observador Estándar CIE 1964 (10 grados)
x_bar = np.array([
    0.0191, 0.0434, 0.0847, 0.1406, 0.2045, 0.2647, 0.3147, 0.3577, 0.3837, 0.3867,
    0.3468, 0.2625, 0.1654, 0.0894, 0.0435, 0.0210, 0.0115, 0.0118, 0.0249, 0.0637,
    0.1388, 0.2514, 0.3803, 0.5103, 0.6062, 0.6391, 0.5843, 0.4631, 0.3175, 0.1912, 0.1066
])
y_bar = np.array([
    0.0020, 0.0045, 0.0087, 0.0145, 0.0214, 0.0295, 0.0387, 0.0496, 0.0621, 0.0747,
    0.0895, 0.1206, 0.1862, 0.2904, 0.4233, 0.5805, 0.7327, 0.8689, 0.9586, 0.9949,
    0.9950, 0.9501, 0.8544, 0.7061, 0.5316, 0.3754, 0.2470, 0.1528, 0.0894, 0.0504, 0.0273
])
z_bar = np.array([
    0.0860, 0.1971, 0.3894, 0.6568, 0.9725, 1.2825, 1.5535, 1.7985, 1.9673, 2.0273,
    1.8519, 1.4146, 0.8931, 0.4815, 0.2330, 0.1118, 0.0573, 0.0287, 0.0135, 0.0051,
    0.0016, 0.0004, 0.0001, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000
])

# Valores de referencia para el blanco perfecto (Iluminante D65, Observador 10°)
X_n = 94.811
Y_n = 100.000
Z_n = 107.304
x_n = 0.3138
y_n = 0.3310



# ==========================================
# 1. CONSTANTES COLORIMÉTRICAS ESTÁNDAR
# Iluminante D65 y Observador CIE 1964 (10°)
# Rango: 400 nm a 700 nm, intervalo de 10 nm
# ==========================================
longitudes_onda = np.arange(400, 710, 10)

S_D65 = np.array([
    82.75, 91.49, 93.43, 86.68, 104.86, 117.01, 117.81, 114.86, 115.92, 108.81,
    109.35, 107.80, 104.79, 107.69, 104.41, 104.05, 100.00, 96.33, 95.79, 88.69,
    90.01, 89.60, 87.70, 83.29, 83.70, 80.03, 80.21, 82.28, 78.28, 69.72, 71.61
])

x_bar = np.array([
    0.0191, 0.0847, 0.3234, 0.7183, 1.1118, 1.3465, 1.3262, 1.0567, 0.6133, 0.2809,
    0.0526, 0.0143, 0.0427, 0.1373, 0.2777, 0.4566, 0.6657, 0.8845, 1.0743, 1.2173,
    1.2721, 1.2334, 1.1240, 0.9634, 0.7656, 0.5671, 0.3921, 0.2570, 0.1601, 0.0950, 0.0543
])

y_bar = np.array([
    0.0020, 0.0088, 0.0339, 0.0805, 0.1340, 0.1903, 0.2536, 0.3391, 0.4608, 0.6067,
    0.7915, 0.9412, 1.0482, 1.0743, 1.0440, 0.9620, 0.8282, 0.6655, 0.4996, 0.3533,
    0.2335, 0.1466, 0.0875, 0.0496, 0.0258, 0.0123, 0.0055, 0.0024, 0.0010, 0.0004, 0.0002
])

z_bar = np.array([
    0.0860, 0.3894, 1.5535, 3.4682, 5.5654, 6.7275, 6.3273, 4.4988, 2.2633, 1.0305,
    0.3533, 0.1453, 0.0714, 0.0475, 0.0315, 0.0137, 0.0026, 0.0000, 0.0000, 0.0000,
    0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000
])

# Constante de normalización k y valores del blanco de referencia perfecto
k = 100.0 / np.sum(S_D65 * y_bar)
X_n = k * np.sum(S_D65 * x_bar)
Y_n = k * np.sum(S_D65 * y_bar)  # Siempre será 100
Z_n = k * np.sum(S_D65 * z_bar)

# Coordenadas cromáticas del iluminante
x_n = X_n / (X_n + Y_n + Z_n)
y_n = Y_n / (X_n + Y_n + Z_n)

# ==========================================
# 2. FUNCIONES MATEMÁTICAS
# ==========================================
def calcular_colorimetria(reflectancia):
    """
    Calcula L*, a*, b* y el Índice de Blancura CIE 
    dada una matriz de reflectancia [0, 1] de 31 puntos (400-700 nm).
    """
    # Triestímulo XYZ
    X = k * np.sum(reflectancia * S_D65 * x_bar)
    Y = k * np.sum(reflectancia * S_D65 * y_bar)
    Z = k * np.sum(reflectancia * S_D65 * z_bar)
    
    # Coordenadas Cromáticas
    suma_XYZ = X + Y + Z
    x = X / suma_XYZ if suma_XYZ != 0 else 0
    y = Y / suma_XYZ if suma_XYZ != 0 else 0
    
    # Índice de Blancura (CIE) y Tinte (Tw)
    W_cie = Y + 800 * (x_n - x) + 1700 * (y_n - y)
    Tinte = 900 * (x_n - x) - 650 * (y_n - y)
    
    # Transformación CIELAB
    def f(t):
        delta = 6.0 / 29.0
        return t**(1/3) if t > delta**3 else (t / (3 * delta**2)) + (4.0 / 29.0)
    
    L = 116.0 * f(Y / Y_n) - 16.0
    a = 500.0 * (f(X / X_n) - f(Y / Y_n))
    b = 200.0 * (f(Y / Y_n) - f(Z / Z_n))
    
    return {"L*": L, "a*": a, "b*": b, "W_CIE": W_cie, "Tinte": Tinte}

# ==========================================
# 3. EJECUCIÓN DEL ANÁLISIS
# ==========================================
# Asumiendo que df_estandar['lo'], reflectancia_1, reflectancia_2 y reflectancia_3 ya están definidos:
# (He comentado tus inter_reflectancia para que el código sea estructural, descoméntalas en tu entorno)


inter_reflectancia_1 = interp1d(df_estandar['lo'][mask1], reflectancia_1, kind='cubic')
inter_reflectancia_2 = interp1d(df_estandar['lo'][mask1], reflectancia_2, kind='cubic')
inter_reflectancia_3 = interp1d(df_estandar['lo'][mask1], reflectancia_3, kind='cubic')

datos_muestras = {
    "Pintura 1": inter_reflectancia_1(longitudes_onda),
    "Pintura 2": inter_reflectancia_2(longitudes_onda),
    "Pintura 3": inter_reflectancia_3(longitudes_onda)
}

print("=== Análisis Colorimétrico Nativo (D65/10°) ===\n")
for nombre, reflectancia in datos_muestras.items():
    res = calcular_colorimetria(reflectancia)
    print(f"[{nombre}]")
    print(f" L*: {res['L*']:.2f}")
    print(f" a*: {res['a*']:.2f}")
    print(f" b*: {res['b*']:.2f}")
    print(f" Índice Blancura: {res['W_CIE']:.2f}")
    print(f" Tinte: {res['Tinte']:.2f}\n")
