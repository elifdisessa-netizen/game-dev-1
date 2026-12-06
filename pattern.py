import pgzrun
import random

HEIGHT = 300
WIDTH = 300
def draw():
    w = WIDTH
    h = HEIGHT - 200
    for i in range (15):
        r=random.randint(0,255)
        g=random.randint(0,255)
        b=random.randint(0,255)
        rect = Rect((0,0),(w,h))
        rect.center = 150,150
        screen.draw.rect(rect,(r,g,b))

        w-=10
        h+=10

pgzrun.go()