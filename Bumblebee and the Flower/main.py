import pgzrun
import random

WIDTH=600
HEIGHT=500
Score=0
Game_Over=False

bee=Actor("bumblebee")
bee.x=100
bee.y=100

flower=Actor("flower")
def move():
    flower.x=random.randint(50,WIDTH-100)
    flower.y=random.randint(50,HEIGHT-100)

def draw():
    screen.blit("bg",(0,0))
    bee.draw()
    flower.draw()
    if Game_Over:
        screen.fill("yellow")

def update():
    if keyboard.a:
        bee.x=bee.x-2

    if keyboard.d:
        bee.x=bee.x+2

    if keyboard.w:
        bee.y=bee.y-2
    
    if keyboard.s:
        bee.y=bee.y+2

    if bee.colliderect(flower):
        move()

def time_up():
    global Game_Over
    Game_Over=True

move()
clock.schedule(time_up,25.0)
pgzrun.go()