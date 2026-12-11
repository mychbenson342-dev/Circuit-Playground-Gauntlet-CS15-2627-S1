"""Task Overview:
Create a reaction game that can be played with 2 players. One player will be "Red" and the other "Blue". Red will have the Button A and Blue will have Button B. When the NeoPixels all turn white, the player who presses their button first wins. If a player presses early, they lose. The events in the game should carry out as below:
    - At the start of the game, NeoPixels 0-4 will be red and NeoPixels 5-9 should be blue.
    - The game should wait for a random number of seconds and then turn the NeoPixels all white (do not use sleep as it will not catch if someone pressed early)
    - If someone pressed early, they lose and their opponent wins.
    - If nobody pressed early, the person who pressed first after the lights turned white wins.
    - Display the color of the winner on all the NeoPixels
    - Include a sound when showing the winner.
"""

from adafruit_circuitplayground.express import cpx
import random
import time

cpx.pixels.brightness = 0.2

red = (255, 0, 0)
blue = (0, 0, 255)
white = (255, 255, 255)

for i in range(5):
    cpx.pixels[i] = red
for i in range(5, 10):
    cpx.pixels[i] = blue

wait_time = random.uniform(1.5, 4.0)
start_time = time.monotonic()
winner = None

while time.monotonic() - start_time < wait_time:
    if cpx.button_a:
        winner = blue
        break
    if cpx.button_b:
        winner = red
        break
    time.sleep(0.01)

if winner is None:
    cpx.pixels.fill(white)
    while winner is None:
        if cpx.button_a:
            winner = red
        if cpx.button_b:
            winner = blue
        time.sleep(0.01)

cpx.pixels.fill(winner)
cpx.play_tone(660, 0.3)
