"""Task Overview:
Whenever the light detected by the Circuit Playground Express drops below a certain threshold:
    - The NeoPixels light up.

Whenever the light detected rises above a certain threshold:
    - The NeoPixels turn off.
You may choose the threshold value so that the program works in an expected way.
"""

from adafruit_circuitplayground.express import cpx

threshold = 50
color = (0, 255, 0)
no_color = (0, 0, 0)

while True:
    if cpx.light < threshold:
        cpx.pixels.fill(color)
    elif cpx.light > threshold:
        cpx.pixels.fill(no_color)