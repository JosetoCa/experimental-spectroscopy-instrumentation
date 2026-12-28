import sys
import serial
import pyqtgraph as pg
from PyQt5 import QtWidgets, QtCore
from collections import deque

# -------- CONFIGURACIÓN --------
PORT = 'COM10'        # Importante cambiar por la entrada correspondiente
BAUD = 9600
N_PUNTOS = 100      # puntos visibles en la gráfica
# -------------------------------

class SerialPlotter(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()

        # Serial
        self.ser = serial.Serial(PORT, BAUD, timeout=1)

        # Buffer de datos
        self.data = deque([0]*N_PUNTOS, maxlen=N_PUNTOS)

        # Gráfica
        self.plotWidget = pg.PlotWidget()
        self.setCentralWidget(self.plotWidget)
        self.curve = self.plotWidget.plot(self.data)

        self.plotWidget.setTitle("Presión Cámara Evaporadora")
        self.plotWidget.setLabel('left', 'Presión', units='Torr')
        self.plotWidget.setLabel('bottom', 'Muestras')

        # Timer
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(50)   # ms

    def leer_presion(self):
        try:
            linea = self.ser.readline().decode('utf-8').strip()

            # ejemplo:
            # 2, 7.6100E+02,5, 0.0000E+00

            partes = linea.split(',')

            if len(partes) >= 2:
                presion = float(partes[1])
                return presion

        except:
            pass

        return None

    def update(self):
        p = self.leer_presion()

        if p is not None:
            self.data.append(p)
            self.curve.setData(self.data)

    def closeEvent(self, event):
        self.ser.close()
        event.accept()


if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    main = SerialPlotter()
    main.show()
    sys.exit(app.exec_())