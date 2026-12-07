import asyncio
import statistics

import numpy as np
import pyvisa
from bleak import BleakScanner

from pmf.arduino_device import ArduinoVISADevice, list_resources


async def get_device_names():
    devices = await BleakScanner.discover(timeout=5.0)
    names = [d.name for d in devices if d.name]
    return names

class Phone_Connect:
    RSSI_MIN = -80
    RSSI_MAX = -40

    def __init__(self, phone: str, scan_time: float = 1, arduino_string):
        self.search_name = phone
        self.scan_time = scan_time
        self.signal = None
        self.phone_name = None
        self.readings = []
        self.led_device = ArduinoVISADevice(arduino_string)

    async def bluetooth_scan(self):
        results = await BleakScanner.discover(timeout=self.scan_time, return_adv=True)
        for device, adv in results.values():
            name = device.name or adv.local_name 
            if name and self.search_name in name:
                return name, int(adv.rssi)
        return None, None

    def update(self):

        name, rssi = asyncio.run(self.bluetooth_scan())
        if rssi is None:
            return False
        self.phone_name = name
        self.signal = rssi
        self.readings.append(rssi)
        return True

    def get_rssi(self):
        avg_rssi_value = np.array([])
        return self.signal

    def light_value(self, rssi, low_rssi = RSSI_MIN, high_rssi = RSSI_MAX):
        frac = (rssi - low_rssi) / (high_rssi - low_rssi)
        frac = max(0.0, min(1.0, frac))
        return int(frac * 1023)


if __name__ == "__main__":
    list_wow = list_resources()
    print(list_wow)
    arduino_string = "ASRL14::INSTR"
    phone = Phone_Connect("Motomotophone", arduino_string = arduino_string)
    while True:
        if phone.update():
            rssi_value = phone.signal
            print(f"{phone.phone_name}: {rssi_value} dBm")
            print(phone.light_value(phone.signal))
            phone.led_device.set_output_value(phone.light_value(rssi_value))
        else:
            print("Phone not found")