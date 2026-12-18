
#!/usr/bin/python

"""
Python driver for MCP4922 DAC with Raspberry Pi 3 Model B+
Dual-channel, 12-bit Digital-to-Analog Converter.

Supports hardware SPI communication only.
Required libraries: RPi.GPIO and spidev

Hardware Connections:

MCP4922             Raspberry Pi
-----------------------------------------
CS                  GPIO08 (Physical Pin 24)
SDI                 GPIO10 (Physical Pin 19 - MOSI)
SCK                 GPIO11 (Physical Pin 23 - SCLK)
"""

from typing import Literal

import RPi.GPIO as GPIO
import spidev


class MCP4922:
    """Driver class for controlling the MCP4922 DAC module."""

    spi = spidev.SpiDev()

    def __init__(self, bus=0, device=1, chip_select: int | None = None):
        """
        Configure the MCP4922 using hardware SPI.

        Default configuration:
        SPI Bus: 0
        SPI Device: 1
        Chip Select: BCM GPIO 8 / BOARD Pin 24
        """

        gpio_mode = GPIO.getmode()

        if gpio_mode == GPIO.BOARD:
            default_cs = 24
        elif gpio_mode == GPIO.BCM:
            default_cs = 8
        else:
            raise ValueError(
                "GPIO mode is not configured. Set it using GPIO.setmode()."
            )

        self.bus = bus
        self.device = device

        self.chip_select = (
            default_cs if chip_select is None else chip_select
        )

        GPIO.setup(self.chip_select, GPIO.OUT)
        GPIO.output(self.chip_select, 1)

        # Open the SPI interface during object initialization.
        self.spi.open(self.bus, self.device)

    def __repr__(self) -> str:
        return (
            f"MCP4922(bus={self.bus}, "
            f"device={self.device}, "
            f"chip_select={self.chip_select}"
        )

    def set_voltage(self, channel: Literal[0, 1], value: int):
        """
        Set the analog output voltage.

        Parameters:
            channel: DAC output channel (0 or 1).
            value: Digital input value between 0 and 4095.
        """

        if channel == 0:
            output = 0x3000
        elif channel == 1:
            output = 0xB000
        else:
            raise ValueError(
                "Invalid channel! Select either channel 0 or channel 1."
            )

        value = min(max(value, 0), 4095)
        output |= value

        high_byte = (output >> 8) & 0xFF
        low_byte = output & 0xFF

        GPIO.output(self.chip_select, 0)
        self.spi.writebytes([high_byte, low_byte])
        GPIO.output(self.chip_select, 1)

    def set_voltage_gain(self, channel: Literal[0, 1], value: int):
        """
        Configure the DAC output with a gain of 2.

        The reference voltage is supplied through VrefA (Pin 13)
        or VrefB (Pin 11), depending on the selected channel.

        The output voltage remains limited by the supply voltage.
        """

        if channel == 0:
            output = 0x1000
        elif channel == 1:
            output = 0x9000
        else:
            raise ValueError(
                "Invalid channel! Select either channel 0 or channel 1."
            )

        value = min(max(value, 0), 4095)
        output |= value

        high_byte = (output >> 8) & 0xFF
        low_byte = output & 0xFF

        GPIO.output(self.chip_select, 0)
        self.spi.writebytes([high_byte, low_byte])
        GPIO.output(self.chip_select, 1)

    def set_voltage_buffered(self, channel: Literal[0, 1], value: int):
        """
        Set the DAC output using its internal reference buffer feature.

        Refer to the MCP4922 datasheet for buffer configuration details.
        """

        if channel == 0:
            output = 0x7000
        elif channel == 1:
            output = 0xF000
        else:
            raise ValueError(
                "Invalid channel! Select either channel 0 or channel 1."
            )

        value = min(max(value, 0), 4095)
        output |= value

        high_byte = (output >> 8) & 0xFF
        low_byte = output & 0xFF

        GPIO.output(self.chip_select, 0)
        self.spi.writebytes([high_byte, low_byte])
        GPIO.output(self.chip_select, 1)

    def shutdown(self, channel: Literal[0, 1]):
        """
        Disable the selected DAC channel to reduce power consumption.

        The output is set to zero with the specified shutdown
        output impedance of 500K Ohms.
        """

        if channel == 0:
            output = 0x2000
        elif channel == 1:
            output = 0xA000
        else:
            raise ValueError(
                "Invalid channel! Select either channel 0 or channel 1."
            )

        high_byte = (output >> 8) & 0xFF
        low_byte = output & 0xFF

        GPIO.output(self.chip_select, 0)
        self.spi.writebytes([high_byte, low_byte])
        GPIO.output(self.chip_select, 1)

    def close(self):
        """Close the SPI communication interface."""

        self.spi.close()

    def open(self):
        """Reinitialize the SPI communication interface."""

        self.spi.open(self.bus, self.device)
