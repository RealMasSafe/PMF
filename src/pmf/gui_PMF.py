import asyncio
import sys

import pyqtgraph as pg
from PySide6 import QtWidgets
from PySide6.QtCore import QTimer, Slot

from pmf.controller import Phone_Connect, get_device_names
from pmf.arduino_device import list_resources

pg.setConfigOption("background", "w")
pg.setConfigOption("foreground", "k")


class UserInterface(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.phone = None
        self.timer = QTimer(self)
        self.timer.setInterval(100)  # poll every 100 ms
        self.timer.timeout.connect(self.poll_phone)

        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)

        vbox = QtWidgets.QVBoxLayout(central_widget)
        port = QtWidgets.QHBoxLayout()
        vbox.addLayout(port)

        # bluetooth devices
        self.choose_port = QtWidgets.QComboBox()
        port.addWidget(QtWidgets.QLabel("Devices:"))
        port.addWidget(self.choose_port)

        # choose arduino
        self.arduino_string = QtWidgets.QComboBox()
        self.arduino_string.addItems(list_resources())
        port.addWidget(QtWidgets.QLabel("Arduino:"))
        port.addWidget(self.arduino_string)

        controls_1 = QtWidgets.QHBoxLayout()
        vbox.addLayout(controls_1)

        refresh_button = QtWidgets.QPushButton(text="Refresh")
        self.search_button = QtWidgets.QPushButton(text="Search")
        controls_1.addWidget(refresh_button)
        controls_1.addWidget(self.search_button)

        refresh_button.clicked.connect(self.refresh)
        self.search_button.clicked.connect(self.search)

        self.refresh()

    @Slot(str)
    def set_device(self, value):
        self.choose_port.setCurrentText(value)

    @Slot()
    def refresh(self):
        self.device_names = asyncio.run(get_device_names())
        self.choose_port.clear()
        self.choose_port.addItems(self.device_names)

    @Slot()
    def search(self):
        # Toggle: click again to stop
        if self.timer.isActive():
            self.timer.stop()
            self.search_button.setText("Search")
            return

        self.phone = Phone_Connect(self.choose_port.currentText(), arduino_string=self.arduino_string.currentText())
        self.timer.start()
        self.search_button.setText("Stop")

    @Slot()
    def poll_phone(self):
        if self.phone and self.phone.update():
            rssi_value = self.phone.signal
            light = self.phone.light_value(rssi_value)
            print(f"{self.phone.phone_name}: {rssi_value} dBm, light={light}")
            self.phone.led_device.set_output_value(light)

    def closeEvent(self, event):
        self.timer.stop()
        super().closeEvent(event)


def main():
    app = QtWidgets.QApplication(sys.argv)

    from bleak.backends.winrt.util import uninitialize_sta
    uninitialize_sta()

    ui = UserInterface()
    ui.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()