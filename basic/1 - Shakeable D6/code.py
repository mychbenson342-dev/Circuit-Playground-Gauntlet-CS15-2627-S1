"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
"""
from adafruit_circuitplayground.express import cpx
import random
R = (255, 0, 0)
O = (255, 80, 0)
Y = (255, 200, 0)
G = (0, 255, 0)
B = (0, 0, 255)
I = (75, 0, 130)
V = (180, 0, 255)

choices = [R,O,Y,G,B,I,V]
while True:
    if cpx.shake