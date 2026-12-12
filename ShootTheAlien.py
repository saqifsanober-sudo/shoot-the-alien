import pgzrun
import random

WIDTH=400
HEIGHT=600

score=0

TITLE=("screen")
PinkAlien=Actor('pinkalien')
message=("Shoot the alien")
def draw():
    screen.clear()
    PinkAlien.draw()
    screen.draw.text("Score: "+ str(score),(10,10))
    screen.draw.text(message,(WIDTH/2,HEIGHT/2))

def move_alien():
    PinkAlien.x=random.randint(0,WIDTH)
    PinkAlien.y=random.randint(0,HEIGHT)

move_alien()

def on_mouse_down(pos):
    global message
    global score
    if PinkAlien.collidepoint(pos):
        score+=1
        message="Good shot"
        move_alien()
    else:
        message="You missed"
        score-=1
        




pgzrun.go()
