#the bits and maximum voltage given as a constant
BITS = 10
MAX_VOLTAGE = 3.3
MAX_ADC = 2**BITS - 1

#the mimimum calculation needed for the program to give the correct values

resolution_value = MAX_VOLTAGE/MAX_ADC

#calculate voltage value from the adc value
def voltage_from_raw(adc_value: int) -> float:
    """Gets the voltage from a given adc value

    Args:
        adc_value: the raw value that is connected with the resolution value 

    Returns:
        voltage: that is resolution value times the adc value
    """
    return float(resolution_value * adc_value)

#calculate ADC value from the voltage
def raw_from_volt(volt: float) -> int:
    """From the voltage the raw adc value gets returned

    Args:
        volt

    Returns:
        adc value: by deviding the voltage by the resolution value
    """
    return int(volt / resolution_value)


