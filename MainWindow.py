from PySide6.QtWidgets import QApplication, QWidget, QLabel, QSlider, QDoubleSpinBox, QPushButton
from PySide6.QtCore import Qt, QTimer

from Body import Body
from GraphWindow import GraphWindow
from AboutWindow import AboutWindow


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()
        # the two bodies, created when Start is pressed
        self.body1 = None
        self.body2 = None
        self.dt = 0.01

        # data of the run, for the graphs
        self.counter = 0
        self.time_list = []
        self.body1_temperatures = []
        self.body2_temperatures = []

        # other windows
        self.graph_window = GraphWindow(self)
        self.about_window = AboutWindow()

        # the timer (it starts only when Start is pressed)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.setGeometry(100, 100, 600, 460)

        # ---------- body 1 (left) ----------
        self.slider1 = QSlider(Qt.Orientation.Vertical, self)
        self.slider1.setGeometry(30, 40, 20, 200)
        self.slider1.setRange(0, 200)
        self.slider1.setValue(0)
        self.slider1.valueChanged.connect(self.left_temperature_changed)

        self.body1_label = QLabel(self)
        self.body1_label.setGeometry(70, 40, 120, 200)
        self.body1_label.setObjectName("body")

        self.temp1_caption = QLabel("Temp.", self)
        self.temp1_caption.setGeometry(30, 270, 60, 25)
        self.temp1_spin = QDoubleSpinBox(self)
        self.temp1_spin.setGeometry(100, 270, 110, 25)
        self.temp1_spin.setRange(0, 200)
        self.temp1_spin.setValue(0.0)
        self.temp1_spin.setSuffix(" °C")
        self.temp1_spin.setReadOnly(True)
        self.temp1_spin.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)

        self.mass1_caption = QLabel("Mass", self)
        self.mass1_caption.setGeometry(30, 305, 60, 25)
        self.mass1_spin = QDoubleSpinBox(self)
        self.mass1_spin.setGeometry(100, 305, 110, 25)
        self.mass1_spin.setRange(0.01, 10000)
        self.mass1_spin.setValue(10.0)
        self.mass1_spin.setSuffix(" kg")

        self.cap1_caption = QLabel("H. Cap.", self)
        self.cap1_caption.setGeometry(30, 340, 60, 25)
        self.cap1_spin = QDoubleSpinBox(self)
        self.cap1_spin.setGeometry(100, 340, 110, 25)
        self.cap1_spin.setRange(0.01, 10000)
        self.cap1_spin.setValue(0.4)
        self.cap1_spin.setSuffix(" J/kg°C")

        # ---------- conductor (middle) ----------
        self.conductor_label = QLabel(self)
        self.conductor_label.setGeometry(190, 120, 220, 40)
        self.conductor_label.setObjectName("conductor")

        self.conductivity_caption = QLabel("Conductivity", self)
        self.conductivity_caption.setGeometry(250, 40, 100, 25)
        self.conductivity_caption.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.conductivity_spin = QDoubleSpinBox(self)
        self.conductivity_spin.setGeometry(240, 70, 120, 25)
        self.conductivity_spin.setRange(0.01, 10000)
        self.conductivity_spin.setValue(1.0)
        self.conductivity_spin.setSuffix(" J/s°C")

        self.start_button = QPushButton("Start", self)
        self.start_button.setGeometry(240, 270, 120, 35)
        self.start_button.setCheckable(True)
        self.start_button.toggled.connect(self.start_stop_button_method)

        self.graphs_button = QPushButton("Open Graph Window", self)
        self.graphs_button.setGeometry(225, 315, 150, 35)
        self.graphs_button.clicked.connect(self.graphs_clicked)

        self.about_button = QPushButton("About", self)
        self.about_button.setGeometry(240, 360, 120, 35)
        self.about_button.clicked.connect(self.about_clicked)

        # ---------- body 2 (right) ----------
        self.body2_label = QLabel(self)
        self.body2_label.setGeometry(410, 40, 120, 200)
        self.body2_label.setObjectName("body")

        self.slider2 = QSlider(Qt.Orientation.Vertical, self)
        self.slider2.setGeometry(550, 40, 20, 200)
        self.slider2.setRange(0, 200)
        self.slider2.setValue(0)
        self.slider2.valueChanged.connect(self.right_temperature_changed)

        self.temp2_spin = QDoubleSpinBox(self)
        self.temp2_spin.setGeometry(390, 270, 110, 25)
        self.temp2_spin.setRange(0, 200)
        self.temp2_spin.setValue(0.0)
        self.temp2_spin.setSuffix(" °C")
        self.temp2_spin.setReadOnly(True)
        self.temp2_spin.setButtonSymbols(QDoubleSpinBox.ButtonSymbols.NoButtons)
        self.temp2_caption = QLabel("Temp.", self)
        self.temp2_caption.setGeometry(510, 270, 60, 25)

        self.mass2_spin = QDoubleSpinBox(self)
        self.mass2_spin.setGeometry(390, 305, 110, 25)
        self.mass2_spin.setRange(0.01, 10000)
        self.mass2_spin.setValue(10.0)
        self.mass2_spin.setSuffix(" kg")
        self.mass2_caption = QLabel("Mass", self)
        self.mass2_caption.setGeometry(510, 305, 60, 25)

        self.cap2_spin = QDoubleSpinBox(self)
        self.cap2_spin.setGeometry(390, 340, 110, 25)
        self.cap2_spin.setRange(0.01, 10000)
        self.cap2_spin.setValue(0.4)
        self.cap2_spin.setSuffix(" J/kg°C")
        self.cap2_caption = QLabel("H. Cap.", self)
        self.cap2_caption.setGeometry(510, 340, 60, 25)

        # start with the right colors
        self.left_temperature_changed(0)
        self.right_temperature_changed(0)

    def set_body_color(self, body_label, temperature):
        # 0 degrees = black, 200 degrees = full red
        red = int(temperature * 255 / 200)
        body_label.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

    def left_temperature_changed(self, value):
        self.temp1_spin.setValue(value)
        self.set_body_color(self.body1_label, value)

    def right_temperature_changed(self, value):
        self.temp2_spin.setValue(value)
        self.set_body_color(self.body2_label, value)

    def start_stop_button_method(self, checked):
        if checked:
            self.start_button.setText("Stop")

            # new bodies with the values from the screen
            self.body1 = Body(self.mass1_spin.value(), self.cap1_spin.value(), self.temp1_spin.value())
            self.body2 = Body(self.mass2_spin.value(), self.cap2_spin.value(), self.temp2_spin.value())

            # reset the data of the last run
            self.counter = 0
            self.time_list = []
            self.body1_temperatures = []
            self.body2_temperatures = []

            self.timer.start(10)  # 100 times a second
        else:
            self.start_button.setText("Start")
            self.timer.stop()

    def timer_method(self):
        # save the data for the graphs
        self.time_list.append(self.counter * self.dt)
        self.body1_temperatures.append(self.body1.temperature)
        self.body2_temperatures.append(self.body2.temperature)
        self.counter = self.counter + 1

        # physics
        sigma = self.conductivity_spin.value()
        I1 = sigma * (self.body2.temperature - self.body1.temperature)
        I2 = sigma * (self.body1.temperature - self.body2.temperature)
        Q1 = I1 * self.dt
        Q2 = I2 * self.dt
        T1 = self.body1.add_heat(Q1)
        T2 = self.body2.add_heat(Q2)

        # update the screen - slider first, then the exact number
        self.slider1.setValue(round(T1))
        self.temp1_spin.setValue(T1)
        self.slider2.setValue(round(T2))
        self.temp2_spin.setValue(T2)

    def graphs_clicked(self):
        self.graph_window.show()

    def about_clicked(self):
        self.about_window.show()

    def closeEvent(self, event):
        self.timer.stop()
        self.graph_window.close()
        self.about_window.close()


if __name__ == "__main__":
    app = QApplication()
    with open("style.qss") as f:
        app.setStyleSheet(f.read())
    window = MainWindow()
    window.show()
    app.exec()
