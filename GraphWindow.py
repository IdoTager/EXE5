from PySide6.QtWidgets import QApplication, QWidget, QComboBox, QPushButton, QFileDialog
from PySide6.QtGui import QDesktopServices
from PySide6.QtCore import QUrl
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class GraphWindow(QWidget):

    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.setGeometry(750, 100, 640, 400)

        # the graph
        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setParent(self)
        self.canvas.setGeometry(10, 10, 450, 380)
        self.ax = self.figure.add_subplot(111)
        self.set_axes_labels()

        self.body_combo = QComboBox(self)
        self.body_combo.setGeometry(480, 20, 140, 30)
        self.body_combo.addItems(["Body 1", "Body 2"])

        self.plot_button = QPushButton("Plot Temperature", self)
        self.plot_button.setGeometry(480, 65, 140, 35)
        self.plot_button.clicked.connect(self.plot_clicked)

        self.clear_button = QPushButton("All Clear", self)
        self.clear_button.setGeometry(480, 110, 140, 35)
        self.clear_button.clicked.connect(self.clear_clicked)

        self.export_button = QPushButton("Export to csv", self)
        self.export_button.setGeometry(480, 155, 140, 35)
        self.export_button.clicked.connect(self.export_clicked)

    def set_axes_labels(self):
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.ax.grid(True)

    def plot_clicked(self):
        if self.main_window is None:
            return

        if self.body_combo.currentIndex() == 0:
            self.ax.plot(self.main_window.time_list, self.main_window.body1_temperatures,
                         color="red", label="Body 1")
        else:
            self.ax.plot(self.main_window.time_list, self.main_window.body2_temperatures,
                         color="blue", label="Body 2")

        self.ax.legend()
        self.canvas.draw()

    def clear_clicked(self):
        self.ax.clear()
        self.set_axes_labels()
        self.canvas.draw()

    def export_clicked(self):
        if self.main_window is None:
            return

        filename, _ = QFileDialog.getSaveFileName(self, "Save data", "", "CSV files (*.csv)")
        if filename == "":
            return  # the user pressed cancel

        time_list = self.main_window.time_list
        temperatures1 = self.main_window.body1_temperatures
        temperatures2 = self.main_window.body2_temperatures

        with open(filename, 'w') as f:
            f.write("Time (s),Temperature 1 (C),Temperature 2 (C)\n")
            for i in range(len(time_list)):
                f.write(f"{time_list[i]},{temperatures1[i]},{temperatures2[i]}\n")

        # open the file with the default program (Excel), works on every OS
        QDesktopServices.openUrl(QUrl.fromLocalFile(filename))


if __name__ == "__main__":
    app = QApplication()
    with open("style.qss") as f:
        app.setStyleSheet(f.read())
    window = GraphWindow()
    window.show()
    app.exec()
