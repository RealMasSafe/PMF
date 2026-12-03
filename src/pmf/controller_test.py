import asyncio
import statistics
from bleak import BleakScanner
from pmf.arduino_device import ArduinoVISADevice, list_resources
import pyvisa


class Phone_Connect:

    def __init__(self, phone: str, scan_time: float = 0.1):
        self.search_name = phone
        self.scan_time = scan_time
        self.signal = None
        self.phone_name = None
        self.readings = []

    async def bluetooth_scan(self):
        results = await BleakScanner.discover(timeout=self.scan_time, return_adv=True)
        for device, adv in results.values():
            name = device.name or adv.local_name   # Android often puts the name in adv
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
        return self.signal


if __name__ == "__main__":
    list_wow = list_resources()
    print(list_wow)
    led_device = ArduinoVISADevice("ASRL/dev/cu.usbmodem1101::INSTR")
    phone = Phone_Connect("Kantuta")
    while True:
        if phone.update():
            print(f"{phone.phone_name}: {phone.signal} dBm ")
            if -60 <= phone.signal < -40:
                led_device.set_output_value(1024)
            elif -70 <= phone.signal < -60:
                led_device.set_output_value(750)
            elif -80 <= phone.signal < -70:
                led_device.set_output_value(540)
            elif phone.signal < -80:
                    led_device.set_output_value(440)
        else:
            print("Phone not found")