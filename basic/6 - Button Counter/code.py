"""Task Overview:
Whenever the user presses Button A:
    - Increase the count by 1
Whenever the user presses Button B:
    - Decrease the count by 1
While the count is positive, the count should be represented with:
    - A yellow neopixel lit up in the ones place value
    - A red neopixel lit up in the tens place value
    - A blue neopixel lit up in the hundreds place value
    - If there is overlap, the color should appear as expected when those colors are mixed (ie: red and yellow make orange, blue and red make purple, blue and yellow make green, all 3 should make white in this case)
Do not allow the count to be negative
"""

from adafruit_circuitplayground.express import cpx
from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.2
yellow = (255, 255, 0)
red = (255, 0, 0)
blue = (0, 0, 255)
off = (0, 0, 0)

count = 0
prev_a = False
prev_b = False

while True:
    a = cpx.button_a
    b = cpx.button_b

    if a and not prev_a:
        count += 1
    if b and not prev_b and count > 0:
        count -= 1

    prev_a = a
    prev_b = b

    cpx.pixels.fill(off)

    if count > 0:
        o = count % 10
        t = (count // 10) % 10
        h = (count // 100) % 10

        for i in (o, t, h):
            r, g, bl = cpx.pixels[i]
            if i == o:
                r += yellow[0]
                g += yellow[1]
                bl += yellow[2]
            if i == t:
                r += red[0]
                g += red[1]
                bl += red[2]
            if i == h:
                r += blue[0]
                g += blue[1]
                bl += blue[2]
            cpx.pixels[i] = (r, g, bl)

    time.sleep(0.02)