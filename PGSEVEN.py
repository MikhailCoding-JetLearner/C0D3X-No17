import pgzrun
from pygame import Rect
import random
WIDTH = 817
HEIGHT = 435

spaceship_enemy = Actor('spaceship enemy')
spaceship_player = Actor('spaceship player')
enemy = []
for i in range(13):
    for j in range(2):
        enemy.append(Actor('spaceship enemy'))
        enemy[-1].x = 100 + 50*i
        enemy[-1].y = 100 + 50*j
spaceship_player.x = 500
spaceship_player.y = 350
x = 5
y = 5
def draw():
    screen.blit('fantasy night sky',(0, 0))
    spaceship_player.draw()
    for enemies in enemy:
        enemies.draw()

direction = 1

def update():
    global x, y, direction
    if keyboard.left:
        spaceship_player.x -= 10
    if keyboard.right:
        spaceship_player.x += 10
    for enemies in enemy:
        enemies.x += direction
        if enemy[-1].x >= WIDTH:
            direction = direction * -1


'''    if spaceship_enemy.y == 435:
        y = -5
    if spaceship_enemy.y == 0:
        y = 5
    if spaceship_enemy.x <= 0:
        x = 5
    if spaceship_enemy.x >= 820:
        x = -5'''
pgzrun.go()