from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from scipy.signal import savgol_filter
from scipy.ndimage import gaussian_filter1d

# Rutas relativas al repositorio
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "reflectancia"
FIG_DIR = BASE_DIR / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

ruta_i0malo = DATA_DIR / "i0.csv"
ruta_i0bueno = DATA_DIR / "i0bueno.csv"
ruta_45 = DATA_DIR / "45prom.csv"
ruta_ruido = DATA_DIR / "ruido.csv"
ruta_k = DATA_DIR / "Johnson.csv"


df_k = pd.read_csv(ruta_k,skiprows=52,
        header=None,
        names=['lo', 'k'])
df_k['lo'] = pd.to_numeric(df_k['lo'], errors='coerce')*1000
df_k['k'] = pd.to_numeric(df_k['k'], errors='coerce')
alpha = 4*np.pi*df_k['k']/df_k['lo']
df_i0malo = pd.read_csv(ruta_i0malo,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_i0malo['lo'] = pd.to_numeric(df_i0malo['lo'], errors='coerce')
df_i0malo['intensidad'] = pd.to_numeric(df_i0malo['intensidad'], errors='coerce')

df_i0bueno = pd.read_csv(ruta_i0bueno,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_i0bueno['lo'] = pd.to_numeric(df_i0bueno['lo'], errors='coerce')
df_i0bueno['intensidad'] = pd.to_numeric(df_i0bueno['intensidad'], errors='coerce')

df_45 = pd.read_csv(ruta_45,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_45['lo'] = pd.to_numeric(df_45['lo'], errors='coerce')
df_45['intensidad'] = pd.to_numeric(df_45['intensidad'], errors='coerce')

df_ruido = pd.read_csv(ruta_ruido,skiprows=54,
        header=None,
        names=['lo', 'intensidad'])
df_ruido['lo'] = pd.to_numeric(df_ruido['lo'], errors='coerce')
df_ruido['intensidad'] = pd.to_numeric(df_ruido['intensidad'], errors='coerce')
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter
from scipy.ndimage import gaussian_filter1d

plt.style.use("seaborn-v0_8-whitegrid")
plt.rcParams.update({
    "font.size": 12,
    "axes.titlesize": 15,
    "axes.labelsize": 13,
    "legend.fontsize": 11,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 120
})

def clean_spectrum(df, ruido, mask):
    y = df["intensidad"][mask].to_numpy() - ruido["intensidad"][mask].to_numpy()
    x = df["lo"][mask].to_numpy()
    return x, y

def plot_spectrum(ax, x, y, label, lw=2):
    ax.plot(x, y, linewidth=lw, label=label)

def final_format(ax, title, xlabel, ylabel):
    ax.set_title(title, pad=10)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.25)
    ax.legend(frameon=False)
    ax.tick_params(direction="in")
    ax.margins(x=0.01)

# -------------------------
# Datos ya leídos como en tu código
# -------------------------

mask1 = (350 < df_45["lo"]) & (df_45["lo"] < 700)
mask2 = df_45["intensidad"] < 0.1
mask = mask1 & mask2

# Suavizado
y_45_savgol = savgol_filter(df_45["intensidad"][mask] - df_ruido["intensidad"][mask],
                            window_length=351, polyorder=3)
y_i0malo_savgol = savgol_filter(df_i0malo["intensidad"][mask] - df_ruido["intensidad"][mask],
                                window_length=351, polyorder=3)
y_i0bueno_savgol = savgol_filter(df_i0bueno["intensidad"][mask] - df_ruido["intensidad"][mask],
                                 window_length=351, polyorder=3)
y_gauss_45 = gaussian_filter1d( df_45['intensidad'][mask]-df_ruido['intensidad'][mask], sigma=30) 
y_gauss_i0malo = gaussian_filter1d( df_i0malo['intensidad'][mask]-df_ruido['intensidad'][mask], sigma=30) 
y_gauss_i0bueno = gaussian_filter1d( df_i0bueno['intensidad'][mask]-df_ruido['intensidad'][mask], sigma=30) 


reflectancia_buena_gauss = (y_gauss_45)/(y_gauss_i0bueno) 
reflectancia_mala_gauss = (y_gauss_45)/(y_gauss_i0malo)

reflectancia_buena_savgol = y_45_savgol / y_i0bueno_savgol
reflectancia_mala_savgol = y_45_savgol / y_i0malo_savgol

# Absorbancia
d = 200
abosrbancia_buena_savgol = -np.log(reflectancia_buena_savgol) / (2 * d)
abosrbancia_mala_savgol = -np.log(reflectancia_mala_savgol) / (2 * d)

abosrbancia_buena_gauss = -np.log(reflectancia_buena_gauss) / (2 * d)
abosrbancia_mala_gauss = -np.log(reflectancia_mala_gauss) / (2 * d)

# Literatura
df_k = pd.read_csv(ruta_k, skiprows=52, header=None, names=["lo", "k"])
df_k["lo"] = pd.to_numeric(df_k["lo"], errors="coerce") * 1000
df_k["k"] = pd.to_numeric(df_k["k"], errors="coerce")
alpha = 4 * np.pi * df_k["k"] / df_k["lo"]

# -------------------------
# Figura 1: espectros de intensidad
# -------------------------
fig, ax = plt.subplots(figsize=(10, 5.5))

#ax.plot(df_45["lo"][mask], df_45["intensidad"][mask], alpha=0.35, linewidth=1.2, label="45° crudo")
ax.plot(df_45["lo"][mask], y_45_savgol, linewidth=2.2, label="45° suavizado")
ax.plot(df_i0bueno["lo"][mask], y_i0bueno_savgol, linewidth=2.2, label="I0 bueno")
#ax.plot(df_ruido["lo"][mask], df_ruido["intensidad"][mask], linewidth=1.5, label="Ruido")

final_format(ax, "Espectros medidos", "Longitud de onda (nm)", "Intensidad (u.a.)")
ax.set_xlim(350, 700)
fig.tight_layout()
plt.show()

# -------------------------
# Figura 2: reflectancia
# -------------------------
fig, ax = plt.subplots(figsize=(10, 5.5))

ax.plot(df_ruido["lo"][mask], reflectancia_buena_savgol, linewidth=2.4, label="Reflectancia suavizado Savitzky–Golay (Estándar 1).")
ax.plot(df_ruido["lo"][mask], reflectancia_mala_savgol, linewidth=2.0, alpha=0.85, label="Reflectancia suavizado Savitzky–Golay (Estándar 2).")
ax.plot(df_ruido["lo"][mask], reflectancia_buena_gauss, linewidth=2.0, alpha=0.85, label="Reflectancia suavizado gaussiano (Estándar 1).")
ax.plot(df_ruido["lo"][mask], reflectancia_mala_gauss, linewidth=2.0, alpha=0.85, label="Reflectancia suavizado gaussiano (Estándar 2).")

final_format(ax, "Reflectancia espectral", "Longitud de onda (nm)", "Reflectancia")
ax.set_xlim(350, 700)
ax.set_ylim(bottom=0)
fig.tight_layout()
fig.savefig(FIG_DIR / "reflectancia.png", dpi=300, bbox_inches="tight")
plt.show()

# -------------------------
# Figura 3: absorbancia / atenuación efectiva
# -------------------------
fig, ax = plt.subplots(figsize=(10, 5.5))

ax.plot(df_ruido["lo"][mask], abosrbancia_buena_savgol, linewidth=2.4, label="Absorbancia S–G (Estándar 1)")
ax.plot(df_ruido["lo"][mask], abosrbancia_mala_savgol, linewidth=2.0, alpha=0.85, label="Absorbancia S–G (Estándar 2)")
ax.plot(df_ruido["lo"][mask], abosrbancia_buena_gauss, linewidth=2.4, label="Absorbancia gaussiano (Estándar 1)")
ax.plot(df_ruido["lo"][mask], abosrbancia_mala_gauss, linewidth=2.0, alpha=0.85, label="Absorbancia gaussiano (Estándar 2)")

final_format(ax, "Coeficiente de atenuación", "Longitud de onda (nm)", "Absorbancia")
ax.set_xlim(350, 700)
fig.tight_layout()
fig.savefig(FIG_DIR / "absorbancia.png", dpi=300, bbox_inches="tight")
plt.show()

# -------------------------
# Figura 4: comparación con literatura
# -------------------------
fig, ax = plt.subplots(figsize=(10, 5.5))

ax.plot(df_k["lo"], alpha, linewidth=2.5, label="Literatura: Cu")
ax.plot(df_ruido["lo"][mask], abosrbancia_buena_savgol, linewidth=2.0, label="Experimental S-G (Estándar 1)")
ax.plot(df_ruido["lo"][mask], abosrbancia_mala_savgol, linewidth=2.0, label="Experimental S-g (Estándar 2)")
ax.plot(df_ruido["lo"][mask], abosrbancia_buena_gauss, linewidth=2.0, label="Experimental gauss (Estándar 1)")
ax.plot(df_ruido["lo"][mask], abosrbancia_mala_gauss, linewidth=2.0, label="Experimental gauss (Estándar 2)")


final_format(ax, "Coeficiente de atenuación / comparación", "Longitud de onda (nm)", "Coeficiente")
ax.set_xlim(350, 700)
fig.tight_layout()
fig.savefig(FIG_DIR / "literatura.png", dpi=300, bbox_inches="tight")
plt.show()



