# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_time = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updateable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Asteroid.containers = (asteroids, updateable, drawable)
    AsteroidField.containers = (updateable)
    field = AsteroidField()
    Shot.containers = (shots,updateable,drawable)
    Player.containers = (updateable,drawable)
    player1 = Player(x,y)
    state = True
    while state:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updateable.update(dt)

        for rock in asteroids:
            if player1.collision(rock):
                state = False
            for shot in shots:
                if shot.collision(rock):
                    rock.kill()
        screen.fill("black")

        for drew in drawable:
            drew.draw(screen)

        pygame.display.flip()
        print(state)
        dt = game_time.tick(60) / 1000
    
    print("Game over!")
    exit()

if __name__ == "__main__":
    main()
