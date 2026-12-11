"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.3
color = (0, 255, 0)
no_color = (0, 0, 0)
colors = [no_color, color]

pixel_on = [False] * 10
prev = [False] * 7
pad_pixels = [[5, 6], [7, 8], [9], [0], [1, 2], [3], [4]]

while True:
    touches = [
        cpx.touch_A1,
        cpx.touch_A2,
        cpx.touch_A3,
        cpx.touch_A4,
        cpx.touch_A5,
        cpx.touch_A6,
        cpx.touch_A7,
    ]
    for i in range(7):
        if touches[i] and not prev[i]:
            state = not pixel_on[pad_pixels[i][0]]
            for p in pad_pixels[i]:
                pixel_on[p] = state
                cpx.pixels[p] = colors[state]
        prev[i] = touches[i]
    time.sleep(0.02)

#i used ai for some of the code, i was so confused, on whatto do especially for the pixel on varaible but
#i understand it