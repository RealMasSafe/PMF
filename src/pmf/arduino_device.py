"""Here the connection with the device is created and commands are added to it"""

import pyvisa
import pmf.ADC_value as adc
import time

def list_resources() -> list:
    """Gives the list of devices connected to the computer so that 
       you know what the device is what u want to use
    """

    rm = pyvisa.ResourceManager("@py")
    ports = list(rm.list_resources())
    
    return ports

class ArduinoVISADevice():
    """This class connects the program to the arduino device given the port of the device is inputted 
       when initializing this class.
    This class also makes it so that setting the output voltage/value is done in an easier way.
    Also making it easier to get what voltages are going through the channels that you want to look at.

    """
    def __init__(self, port: str):
        """Initializes the device class

        Args:
            port: port of the device that u want to use to measure
        """
        self.port = port
        rm = pyvisa.ResourceManager("@py")
        self.device = rm.open_resource(
        f"{port}", read_termination="\r\n", write_termination="\n"
        )
    
    def open(self):
        """Opens the arduino device"""

        rm = pyvisa.ResourceManager("@py")
        self.device = rm.open_resource(
        f"{self.port}", read_termination="\r\n", write_termination="\n"
        )

    def get_identification(self) -> str:
        """Gives the identification of the port

        Returns:
            The identification of the arduino
        """

        return self.device.query("*IDN?")

    def set_output_value(self, value: int) -> None:
        """Sets the output value you need to give a number between 0-1023

        Args:
            value: an integer between 0-1023
        """

        return self.device.query(f"OUT:CH0 {value}")

    def set_output_voltage(self, voltage: float) -> None:
        """Gets the voltage and turns it into an ADC value and then sets the device to the voltage 

        Args:
            voltage: a float number that the user wants to put in between 0-3.3V

        Returns:
            number: 
        """
        return self.device.query(f"OUT:CH0 {int(adc.raw_from_volt(voltage))}")


    def get_output_value(self) -> int:
        """Gives the output raw value through the output channel 0

        Returns:
            the output raw value through CH0
        """
        raw = int(self.device.query(f"OUT:CH0?"))
        return raw

    def get_output_voltage(self) -> float:
        """Gives the output voltage through the output channel 0

        Returns:
            output voltage value through channel 0
        """

        raw_value = int(self.device.query(f"OUT:CH0?"))
        return round(adc.voltage_from_raw(raw_value), 2)

    def get_input_value(self, channel: int) -> None:
        """Get the input through the channel

        Args:
            channel: a channel number that is used through the device and what u want to measure
        """

        return self.device.query(f"MEAS:CH{channel}?")

    def get_input_voltage(self, channel: int) -> float:
        """Get the voltage through the channel that the user has given

        Args:
            channel: the channel that is given by the user

        Returns:
            voltage value through the channel that is given
        """

        raw_value = int(self.device.query(f"MEAS:CH{channel}?"))
        return round(adc.voltage_from_raw(raw_value), 3)
    
    def turn_off(self) -> None:
        """Turns device/LED off by setting the output voltage to 0
        and then it closes the device

        Returns:
            query: turns the device off 
        """
        self.device.query(f"OUT:CH0 0")
        return self.device.close()
