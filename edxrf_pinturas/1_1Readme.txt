================================================================
 ANÁLISIS EDXRF - PINTURAS BLANCAS COMERCIALES (ICO, Viniltex, Corona)
================================================================

Este directorio contiene los scripts finales usados para el análisis
EDXRF del artículo, junto con los archivos de datos crudos (.mca) y
las gráficas ya generadas.

----------------------------------------------------------------
 ARCHIVOS DE DATOS (.mca)
----------------------------------------------------------------

Pinturas (muestras de interés):
  1_ICO_20260604.mca
  2_VINITEX_20260604.mca
  3_CORONA_20260604.mca

Elementos de calibración (espectros de referencia puros):
  silicio_20260604.mca
  vanadio_20260604.mca
  cobre_20260604.mca
  bismuto_20260604.mca

Sustrato / blanco (sin pintura):
  placa_20260604.mca

Todos los archivos fueron adquiridos el 04/06/2026 en una única
sesión continua, con la misma configuración del detector AMPTEK X123
(ganancia = 3), confirmado a partir de su metadata interna.

----------------------------------------------------------------
 CALIBRACIÓN USADA EN TODOS LOS SCRIPTS
----------------------------------------------------------------

  E(canal) = 0.012756 * canal - 0.407321   (keV)

Obtenida por ajuste lineal (mínimos cuadrados) entre el canal del
pico más intenso de cada elemento puro (Si, V, Cu, Bi) y su energía
característica tabulada. Esta ecuación es la que reportan en la
Sección 4.1 del artículo, y es la que usan TODOS los scripts de
esta carpeta -está escrita como constante (M_CAL, E0_CAL) al inicio
de cada uno, no se recalcula en cada corrida.

----------------------------------------------------------------
 SCRIPTS - QUÉ HACE CADA UNO Y EN QUÉ ORDEN CORRERLOS
----------------------------------------------------------------

1) 1VerificacionCalibracion.py
   -----------------------------------------------------------
   Qué hace: identifica el canal del pico principal de cada
   elemento de calibración (Si, V, Cu, Bi), compara la calibración
   del software del detector (DPPMCA) contra las energías teóricas
   tabuladas -documentando el desfase sistemático reportado en el
   artículo (~0.3-0.4 keV)-, y deriva la calibración final por
   mínimos cuadrados.

   Por qué correrlo primero: es el soporte numérico de la ecuación
   de calibración usada en todos los demás scripts. No genera
   archivos de salida, solo imprime resultados en consola.

   Requiere: silicio_20260604.mca, vanadio_20260604.mca,
             cobre_20260604.mca, bismuto_20260604.mca

2) CodigoGraficas.py
   -----------------------------------------------------------
   Qué hace: genera las gráficas finales usadas en el artículo -el
   espectro completo (0-27 keV) de las 3 pinturas superpuestas, y
   el zoom individual de cada pintura (3-5.5 keV) con las líneas
   teóricas de Ca y Ti señaladas.

   Salidas: espectro_completo.png, figura2_ICO.png,
            figura2_Viniltex.png, figura2_Corona.png

   Requiere: 1_ICO_20260604.mca, 2_VINITEX_20260604.mca,
             3_CORONA_20260604.mca

3) CalculosError.py  (o "CalculosyError.py", mismo archivo)
   -----------------------------------------------------------
   Qué hace: calcula el área neta de Ca y Ti (ventana ROI ±0.25 keV,
   con sustracción de fondo lineal) para las 3 pinturas, su
   incertidumbre estadística de conteo (Poisson: sigma = sqrt(G+B)),
   y la razón Ti/Ca con su incertidumbre propagada.

   Salida: tabla en consola -son los números exactos del Cuadro 2
   del artículo.

   Requiere: 1_ICO_20260604.mca, 2_VINITEX_20260604.mca,
             3_CORONA_20260604.mca

4) VerificacionPlaca.py
   -----------------------------------------------------------
   Qué hace: calcula el área de Ca en la placa (sustrato sin
   pintura) con el mismo método que en CalculosError.py, y la
   compara contra el área de Ca de cada pintura -esto documenta la
   afirmación del artículo sobre la contribución del sustrato a la
   señal de Ca (~17-31%).

   Requiere: placa_20260604.mca, 1_ICO_20260604.mca,
             2_VINITEX_20260604.mca, 3_CORONA_20260604.mca

----------------------------------------------------------------
 NOTAS IMPORTANTES
----------------------------------------------------------------

- Estos 4 scripts son versiones LIMPIAS, hechas solo para reproducir
  los resultados finales reportados en el artículo. No incluyen todo
  el proceso exploratorio (identificación de picos por prominencia,
  comparación de hipótesis sobre el origen de picos no identificados,
  etc.) que se hizo antes de llegar a la calibración y el método
  final.

- Ningún script modifica ni recalcula la calibración de los demás:
  los 4 usan la misma ecuación final, ya validada.

- Requieren Python 3 con las librerías: numpy, scipy, matplotlib.
  Instalar con: pip install numpy scipy matplotlib

- Los 4 scripts asumen que los archivos .mca están en la MISMA
  carpeta desde donde se ejecuta el script (rutas relativas, no
  absolutas).
================================================================