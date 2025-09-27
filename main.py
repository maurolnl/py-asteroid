import sys
from turtle import update
from asteroid import Asteroid
from asteroidfield import AsteroidField
import asteroidfield
from constants import *
import pygame

from player import Player
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroidfield = AsteroidField()

    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return

      updatable.update(dt)

      for asteroid in asteroids:
        for shot in shots:
          if asteroid.collide(shot):
            shot.kill()
            asteroid.split()
        if player.collide(asteroid):
          print("Game over!")
          sys.exit()
        

      screen.fill("black")

      for d in drawable:
        d.draw(screen)

      pygame.display.flip()

      dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
