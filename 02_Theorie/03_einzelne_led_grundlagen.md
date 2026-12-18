# 💡 Einzel-LED Grundlagen


## 🕯️ Wie wurde Licht erzeugt, bevor es LEDs gab?

Vor der Erfindung der LED wurden verschiedene Lichtquellen genutzt:

- **Kerzen und Öllampen:** Die ältesten künstlichen Lichtquellen, brennen mit einer Flamme.
- **Glühlampen:** Seit ca. 1879, erzeugen Licht durch einen erhitzten Draht (Wolfram-Faden) im Vakuum.
- **Leuchtstofflampen:** Nutzen Gasentladung und Leuchtstoffe, sind effizienter als Glühlampen.
- **Halogenlampen:** Weiterentwicklung der Glühlampe, heller und langlebiger.
- **Gaslampen:** (z.B. Straßenbeleuchtung im 19. Jahrhundert)

Erst ab den 1960er Jahren wurden LEDs entwickelt und revolutionierten die Beleuchtung durch ihre Effizienz, Langlebigkeit und Vielseitigkeit.


## Was ist eine LED?
Eine **LED** (Licht-Emittierende Diode) ist ein elektronisches Bauteil, das Licht abgibt, wenn Strom hindurchfließt. Sie ist sehr effizient und in vielen Farben erhältlich.

>

## 🔌 Anschluss einer LED am Raspberry Pi Pico

### Benötigte Bauteile:
- 1x LED (z.B. rot)
- 1x 220 Ohm Widerstand (Schutz für die LED)
- 2x Jumper-Kabel

### Schaltskizze:
```
LED (+) Anode  → Widerstand → GP16 (Pico)
LED (-) Kathode → GND (Pico)
```
![Einzel-LED Schaltung](../assets/single_led.jpg)
### Merksatz für LED: Kurz, Kathode, Kante

- **Kurz**: Das kürzere Bein der LED ist die **Kathode** (Minuspol).
- **Kante**: Manche LEDs haben eine kleine **Kante** oder Abflachung am Gehäuse – diese zeigt zur Kathode.
### Beispiel-Foto: Einzelne LED am Raspberry Pi Pico

![Einzelne LED am Raspberry Pi Pico angeschlossen](../assets/single_led_pico.jpg)

> 💡 **Hinweis:** Falls Jumperkabel verlötet werden sollen, achtet darauf, dass sie Kupfer-Litzen besitzen. Günstige Jumperkabel bestehen oft aus CCA (Copper Clad Aluminum) und lassen sich schlecht löten.



*Das Foto zeigt eine einzelne LED mit Widerstand, verbunden mit dem Raspberry Pi Pico. Die Anode ist über den Widerstand an GP16 angeschlossen, die Kathode an GND.*

### Anschluss auf dem Breadboard

![Einzelne LED mit 220-Ohm-Widerstand am Raspberry Pi Pico auf dem Breadboard](../assets/single_led_board.jpg)

 💡 **Eingebaute LED:** Der Raspberry Pi Pico H hat bereits eine LED auf der Platine. Sie ist an GP25 angeschlossen und benötigt keine zusätzliche Verkabelung oder einen Widerstand. Um sie mit dem Beispiel unten zu verwenden, ersetze `machine.Pin(16, machine.Pin.OUT)` durch `machine.Pin(25, machine.Pin.OUT)`. Beim Pico W wird die eingebaute LED stattdessen mit `machine.Pin("LED", machine.Pin.OUT)` angesprochen.

## 📝 Beispiel-Code
```python
import machine
import time

# GPIO 16 als Ausgang für die LED einstellen
led = machine.Pin(16, machine.Pin.OUT)

# LED einschalten
led.value(1)

# Eine Sekunde warten
time.sleep(1)

# LED ausschalten
led.value(0)
```
---

## 🧩 Weitere Programmieraufgaben

- **Wie blinkt die LED schneller?**


- **Wie blinkt die LED häufiger?**
 

- **Wie verwende ich einen anderen PIN?**
 

- **Wie lasse ich die LED am Anfang 3 Sekunden eingeschaltet, bevor das Blinken beginnt?**

## ⚠️ Häufige Fehler
- LED falsch herum eingesteckt (Anode/Kathode vertauscht)
- Widerstand vergessen (LED wird zu heiß)
- Falscher Pin im Code
