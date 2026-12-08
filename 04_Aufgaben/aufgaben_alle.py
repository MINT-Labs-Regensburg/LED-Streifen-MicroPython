"""
LED-STREIFEN PROGRAMMIEREN
Raspberry Pi Pico + WS2812B LED-Streifen
Zielgruppe: Schüler*innen ab 12 Jahren
Dauer: 3 Stunden

KURSABLAUF
00:00–00:10  10 min  Begrüßung und Einführung
00:10–00:25  15 min  Thonny und MicroPython kennenlernen
00:25–00:45  20 min  Erste LED einschalten
00:45–01:10  25 min  Farben programmieren
01:10–01:20  10 min  Pause
01:20–01:45  25 min  Alle 10 LEDs steuern
01:45–02:10  25 min  Lauflichter und Animationen
02:10–02:20  10 min  Pause
02:20–02:45  25 min  Eigene Lichtshow vorbereiten
02:45–03:00  15 min  Eigene Lichtshow präsentieren
"""

# ==============================================
# IMPORTS UND SETUP (für alle Aufgaben)
# ==============================================

import machine
import time
from neopixel import NeoPixel

# Eingebaute LED des Pico (für Aufgabe 1)
einzelne_led = machine.Pin(25, machine.Pin.OUT)

# LED-Streifen Setup
LED_GP = 16
ANZAHL_LEDS = 10
pin = machine.Pin(LED_GP, machine.Pin.OUT)
leds = NeoPixel(pin, ANZAHL_LEDS)

# ==============================================
# AUFGABE 1: Erste LED einschalten
# ==============================================
"""
Schalte die eingebaute LED des Pico ein und wieder aus.

Tipp: Verwende einzelne_led.value(1) zum Einschalten und
einzelne_led.value(0) zum Ausschalten.
"""

# ==============================================
# AUFGABE 2: Farben programmieren
# ==============================================
"""
Zeige nacheinander Rot, Grün und Blau auf der ersten LED des Streifens.

Tipp: Eine Farbe besteht aus drei Zahlen: (Rot, Grün, Blau).
Die erste LED hat den Index 0. Nach jeder Farbänderung braucht
der Streifen leds.write().
"""

# ==============================================
# AUFGABE 3: Alle 10 LEDs steuern
# ==============================================
"""
Schalte alle 10 LEDs in derselben Farbe ein.

Tipp: Verwende eine for-Schleife mit range(ANZAHL_LEDS).
"""

# ==============================================
# AUFGABE 4: Einfaches Lauflicht
# ==============================================
"""
Lass eine LED in einer Farbe von links nach rechts über den
Streifen laufen. Zwischen den Schritten soll eine kurze Pause sein.

Tipp: Schalte vor jedem Schritt alle LEDs aus und dann die aktuelle
LED ein. Verwende time.sleep(0.1) für die Pause.
"""

# ==============================================
# OPTIONAL FÜR FORTGESCHRITTENE: Taster
# ==============================================
"""
Wenn du schon fertig bist und ein Taster vorhanden ist:
Lass den LED-Streifen leuchten, solange du den Taster drückst.
Beim Loslassen sollen alle LEDs ausgehen.

Schließe den Taster zwischen GP15 und 3V3 an, nicht an 5V.
Verwende den internen Pull-down:
taster = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_DOWN)

Tipp: taster.value() ist 1, wenn der Taster gedrückt ist.
Prüfe den Wert in einer while-Schleife mit if und else.
"""

# ==============================================
# ABSCHLUSS: Eigene Lichtshow
# ==============================================
"""
Stelle deine eigene kurze Lichtshow zusammen:
- Wähle Farben und eine einfache Animation aus den Aufgaben.
- Zeige sie der Gruppe und erkläre kurz, was dein Programm macht.
"""
