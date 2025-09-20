import pgzrun
from random import randint

WIDTH = 600
HEIGHT = 500

score = 0
game_over = False

bee = Actor("bumblebee")
bee.pos = 100,100

flower = Actor("flower")
flower.pos = 200,200

def draw():
    screen.blit("bg", (0,0))
    flower.draw()
    bee.draw()
    screen.draw.text("Score: " + str(score), color="black", topleft=(10,10))

    if game_over:
        
        screen.fill("yellow")
        screen.draw.text("Your Time Is Up!\n Your Final Score is " + str(score), color="red", center=(WIDTH/2,HEIGHT/2))

       

def place_flower():
    flower.x = randint(70, (WIDTH-70))
    flower.y = randint(70, (HEIGHT-70))


def time_up():
    global game_over 
    game_over = True

def update():
    global score

    if keyboard.a:
        bee.x = bee.x - 2
    if keyboard.d:
        bee.x = bee.x + 2
    if keyboard.w:
        bee.y = bee.y - 2
    if keyboard.s:
        bee.y = bee.y + 2

    flower_collected = bee.colliderect(flower)

    if flower_collected:
        score = score + 10
        place_flower()


clock.schedule(time_up, 30.0)



pgzrun.go()