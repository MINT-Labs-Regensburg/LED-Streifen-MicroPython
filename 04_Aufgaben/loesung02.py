"""
AUFGABE 2: Eine RGB LED am LED Streifen einschalten

Schalte die erste LED rot ein.
"""

import machine
from neopixel import NeoPixel


# GPIO-Pin, an dem die Datenleitung des LED-Streifens angeschlossen ist
PIN_NR = 16
# data_pin als Output schalten
data_pin = machine.Pin(PIN_NR, machine.Pin.OUT)

# LED-Streifen mit 10 LEDs einrichten
leds = NeoPixel(data_pin, 10)

# Erste LED (Index 0) auf Rot setzen (RGB)
leds[0] = (255, 0, 0)
# Farbänderung an den LED-Streifen senden
leds.write()
