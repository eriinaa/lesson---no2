import pgzrun
from random import randint

title = "Good Shot" 
width = 500
height = 500

message = ""

pingu = Actor('pingu')

def draw():
    screen.clear()
    screen.fill(color = (186, 207, 204))
    pingu.draw()
    screen.draw.text(message, center = (400, 10), fontsize= 30)

def place_pingu():
    pingu.x = randint(50, width = 50)
    pingu.y = randint(50, height = 50)

def on_mouse_down(pos):
    global message
    if pingu.collidepoint(pos):
        message = "Good Shot"
        place_pingu()
    else:
        message = "You Missed"

place_pingu()
pgzrun.go()