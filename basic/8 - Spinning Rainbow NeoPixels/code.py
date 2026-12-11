"""Task Overview:
Program a spinning rainbow on the NeoPixels. Each NeoPixel should start as a different color. Then the colors should move over by one position every 0.25 seconds.
    - When the switch is True the colors should shift clockwise
    - When the switch is False, the colors should shift counterclockwise
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.2

colors = [
    (255, 0, 0),
    (255, 80, 0),
    (255, 255, 0),
    (128, 255, 0),
    (0, 255, 0),
    (0, 255, 128),
    (0, 255, 255),
    (0, 128, 255),
    (0, 0, 255),
    (160, 0, 255),
]

while True:
    for i in range(10):
        cpx.pixels[i] = colors[i]

    if cpx.switch:
        colors = [colors[-1]] + colors[:-1]
    else:
        colors = colors[1:] + [colors[0]]

    time.sleep(0.25)