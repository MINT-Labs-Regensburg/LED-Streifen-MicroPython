"""
AUFGABE 1: Erste LED einschalten

Schalte die eingebaute LED des Pico ein und wieder aus.
"""

import machine
import time

led = machine.Pin(25, machine.Pin.OUT)

led.value(1)
time.sleep(1)
led.value(0)
