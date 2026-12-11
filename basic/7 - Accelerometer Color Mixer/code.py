"""Task Overview:
The Circuit Playground is continuously checking the values from the accelerometer. Map the accelerometer values to RGB values for the NeoPixels:
    - The accelerometer has a minimum of -9.81 and a maximum of 9.81
    - Map the values so that:
        -9.81 -> 0
        9.81  -> 255
    - The different axis of the accelerometer should control different colors on the Circuit Playground NeoPixels:
        - X -> Red
        - Y -> Green
        - Z -> Blue
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.2

while True:
    x, y, z = cpx.acceleration

    if x < -9.81:
        x = -9.81
    if x > 9.81:
        x = 9.81
    r = int((x + 9.81) / 19.62 * 255)

    if y < -9.81:
        y = -9.81
    if y > 9.81:
        y = 9.81
    g = int((y + 9.81) / 19.62 * 255)

    if z < -9.81:
        z = -9.81
    if z > 9.81:
        z = 9.81
    b = int((z + 9.81) / 19.62 * 255)

    color = (r, g, b)
    cpx.pixels.fill(color)
    time.sleep(0.02)

