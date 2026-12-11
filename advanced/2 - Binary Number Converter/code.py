"""Task Overview:
Your Circuit Playground will represent binary numbers using the NeoPixels and then print the converted value as a base 10 number to the terminal.
    - 0 will be represented by a blank NeoPixel
    - 1 will be represented by a white NeoPixel
    - The Circuit Playground will start blank, waiting for input.
Starting from pixel 0, the circuit playground will do the following:
    - When Button A is pressed, the next NeoPixel will be a 0.
    - When Button B is pressed, the next NeoPixel will be a 1.
    - When all 10 values have been assigned, convert the number to base 10 and print it to the terminal

If you have a binary number stored as a string, such as this:
"1011010010"

You can convert it to a decimal value like this:
value = int("1011010010", 2)
"""

from adafruit_circuitplayground.express import cpx
import time

cpx.pixels.brightness = 0.2
cpx.pixels.fill((0, 0, 0))

bits = ""
i = 0

while i < 10:
    if cpx.button_a:
        cpx.pixels[i] = (0, 0, 0)
        bits = bits + "0"
        i = i + 1
        while cpx.button_a:
            time.sleep(0.01)
    if cpx.button_b and i < 10:
        cpx.pixels[i] = (255, 255, 255)
        bits = bits + "1"
        i = i + 1
        while cpx.button_b:
            time.sleep(0.01)
    time.sleep(0.01)

print(int(bits, 2))
