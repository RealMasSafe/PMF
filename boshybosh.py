import asyncio
import statistics
from bleak import BleakScanner

RSSI_1M  = -59
n = 2.5

class Phone_Connect:

    def __init__(self, phone: str, scan_time: float = 2.0):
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


    def light(dBm):
        pass

if __name__ == "__main__":
    phone = Phone_Connect("Kantuta")
    while True:
        if phone.update():
            print(f"{phone.phone_name}: {phone.signal} dBm ")
        else:
            print("Phone not found")