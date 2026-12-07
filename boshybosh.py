import asyncio
from bleak import BleakScanner


async def get_device_names():
    devices = await BleakScanner.discover(timeout=5.0)
    names = [d.name for d in devices if d.name]
    return names


if __name__ == "__main__":
    print(asyncio.run(get_device_names()))
