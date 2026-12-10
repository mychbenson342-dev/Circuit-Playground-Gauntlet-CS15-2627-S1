"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
"""
from adafruit_circuitplayground.express import cpx

C4 = 262
D4 = 294
E4 = 330
G4 = 392

def maryhada():
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(D4, 0.5)
    cpx.play_tone(C4, 0.5)
    cpx.play_tone(D4, 0.5)

def littlelamb():
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(E4, 1)

def littlelamb2():
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(E4, 1)

def maryhada2():
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(D4, 0.5)
    cpx.play_tone(C4, 0.5)
    cpx.play_tone(D4, 0.5)

def littlelambits():
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(E4, 0.5)

def fleecewaswhiteas():
    cpx.play_tone(D4, 0.5)
    cpx.play_tone(D4, 0.5)
    cpx.play_tone(E4, 0.5)
    cpx.play_tone(D4, 0.5)

def snow():
    cpx.play_tone(C4, 2)

while True:
    if cpx.button_a or cpx.button_b:
        maryhada()
    elif cpx.button_a or cpx.button_b:
        littlelamb()
    elif cpx.button_a or cpx.button_b:
        littlelamb2()
    elif  cpx.button_a or cpx.button_b:
        maryhada2()
    elif cpx.button_a or cpx.button_b:
        littlelambits()
    elif cpx.button_a or cpx.button_b:
        fleecewaswhiteas()
    elif cpx.button_a or cpx.button_b:
        snow()