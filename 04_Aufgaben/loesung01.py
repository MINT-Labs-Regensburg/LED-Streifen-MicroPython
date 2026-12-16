"""
AUFGABE 1: Erste LED einschalten

Schalte die eingebaute LED des Pico ein und wieder aus.
"""

import machine
import time

led_pin = machine.Pin(25, machine.Pin.OUT)

led_pin.value(1)
time.sleep(1)
led_pin.value(0)
