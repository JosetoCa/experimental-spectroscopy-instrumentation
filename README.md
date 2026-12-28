# experimental-spectroscopy-instrumentation

Proyectos de **espectroscopía experimental (EDXRF y reflectancia/absorbancia óptica)** e **instrumentación de laboratorio** (adquisición en tiempo real por puerto serial en PyQt5/PyQtGraph e interfaz en LabVIEW) desarrollados en Python.

---

## Módulos incluidos

### 1. Análisis EDXRF de pinturas blancas comerciales (`edxrf_pinturas/`)
Caracterización elemental por fluorescencia de rayos X dispersiva en energía (**EDXRF**) de tres pinturas comerciales (ICO, Viniltex y Corona) a partir de espectros crudos `.mca`:
- `VerificacionCalibracion.py`: verificación de desfase del software DPPMCA frente a energías teóricas de patrones puros ($\mathrm{Si}, \mathrm{V}, \mathrm{Cu}, \mathrm{Bi}$) y calibración por mínimos cuadrados.
- `VerificacionPlaca.py`: cuantificación de la contribución del sustrato sin pintura en la ventana ROI de $\mathrm{Ca}$.
- `CalculosyError.py`: integración de áreas netas con sustracción de fondo lineal y propagación de incertidumbres.
- `CodigoGraficas.py` y `lectura.py`: lectura de archivos `.mca` y generación de las figuras espectrales finales.
- Consulta [edxrf_pinturas/1_1Readme.txt](edxrf_pinturas/1_1Readme.txt) para la descripción completa de cada archivo `.mca` y parámetro experimental.

### 2. Espectroscopía de reflectancia, absorbancia y colorimetría (`espectroscopia_reflectancia/`)
- [reflectancia_absorbancia.py](espectroscopia_reflectancia/reflectancia_absorbancia.py): procesamiento de espectros de reflectancia y coeficiente de atenuación con suavizado Savitzky–Golay y gaussiano, comparado contra datos de literatura (`Johnson.csv`, cobre).
- [reflectancia_difusa_pinturas.py](espectroscopia_reflectancia/reflectancia_difusa_pinturas.py): reflectancia difusa y análisis colorimétrico bajo iluminante estándar **CIE D65** (400–700 nm) para las tres pinturas blancas comerciales (ICO, Viniltex, Corona).
- Figuras generadas disponibles en `espectroscopia_reflectancia/figures/`.

### 3. Instrumentación y adquisición de datos (`instrumentacion/`)
- [lector_serial.py](instrumentacion/lector_serial.py): aplicación de escritorio (`PyQt5` + `pyqtgraph` + `pyserial`) para lectura y graficación en tiempo real de señales adquiridas por puerto serial (`COM`/USB).
- `interfaz_labview/`: proyecto e instrumento virtual de LabVIEW (`Interfaz_grafica.lvproj`, `Interfaz_grafica.vi`).

---

## Estructura del repositorio

```text
experimental-spectroscopy-instrumentation/
├── edxrf_pinturas/
│   ├── 1_1Readme.txt
│   ├── VerificacionCalibracion.py
│   ├── VerificacionPlaca.py
│   ├── CalculosyError.py
│   ├── CodigoGraficas.py
│   ├── lectura.py
│   ├── *.mca                             # 8 espectros crudos (Si, V, Cu, Bi, placa, ICO, Viniltex, Corona)
│   └── *.png                             # 5 figuras espectrales finales
├── espectroscopia_reflectancia/
│   ├── reflectancia_absorbancia.py
│   ├── reflectancia_difusa_pinturas.py
│   ├── data/
│   │   ├── reflectancia/                 # Espectros CSV + Johnson.csv
│   │   └── pinturas/                     # Espectros CSV de las 3 pinturas blancas
│   └── figures/                          # reflectancia.png, absorbancia.png, literatura.png, reflectancia_difusa.png
├── instrumentacion/
│   ├── lector_serial.py
│   └── interfaz_labview/
├── requirements.txt
├── .gitignore
├── LICENSE                               # Licencia MIT
└── README.md
```

---

## Requisitos e instalación

- **Python:** $\ge 3.10$
- **Dependencias de espectroscopía:** `numpy`, `scipy`, `pandas`, `matplotlib`.
- **Dependencias de instrumentación serial (opcionales):** `PyQt5`, `pyqtgraph`, `pyserial`.
- **Para abrir `interfaz_labview/`:** National Instruments LabVIEW.

En Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

En Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## Ejecución

### Análisis EDXRF (ejecutar dentro de `edxrf_pinturas/`)

```bash
cd edxrf_pinturas
python VerificacionCalibracion.py
python VerificacionPlaca.py
python CalculosyError.py
python CodigoGraficas.py
```

### Espectroscopía de reflectancia y absorbancia

```bash
python espectroscopia_reflectancia/reflectancia_absorbancia.py
python espectroscopia_reflectancia/reflectancia_difusa_pinturas.py
```

### Graficador serial en tiempo real

Ajusta `PORT` y `BAUD` en la cabecera de [instrumentacion/lector_serial.py](instrumentacion/lector_serial.py) según tu dispositivo y ejecuta:

```bash
python instrumentacion/lector_serial.py
```

---

## Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Consulta [LICENSE](LICENSE) para más detalles.
