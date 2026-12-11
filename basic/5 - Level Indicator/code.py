"""Task Overview:
The Circuit Playground Express in continuously checking its accelerometer values. There should be a deadzone for both x and y that ranges between -1 and 1 to indicate being level on that axis.
    - If x > 1 then pixels 5-9 should light up red
    - If x < 1 then pixels 0-4 should light up red
    - If y > 1 then pixels 0-2 and 7-9 should light up red
    - If y < 1 then pixels 2-7 should light up red
    - If the Circuit Playground is in the deadzone for both x and y, all 10 pixels should light up green
    - If the Circuit Playground is not in the deadzone, then it should also start a tone to indicate that it is not level
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.2
red = (255, 0, 0)
green = (0, 255, 0)
off = (0, 0, 0)

while True:
    x, y, z = cpx.acceleration
    cpx.pixels.fill(off)

    if -1 <= x <= 1 and -1 <= y <= 1:
        cpx.pixels.fill(green)
        cpx.stop_tone()
    else:
        if x > 1:
            for p in [5, 6, 7, 8, 9]:
                cpx.pixels[p] = red
        if x < -1:
            for p in [0, 1, 2, 3, 4]:
                cpx.pixels[p] = red
        if y > 1:
            for p in [0, 1, 2, 7, 8, 9]:
                cpx.pixels[p] = red
        if y < -1:
            for p in [2, 3, 4, 5, 6, 7]:
                cpx.pixels[p] = red
        cpx.start_tone(440)

    time.sleep(0.02)

