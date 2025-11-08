import pygame
from utils import load_image, load_images, Animation

from entities import PhysicsEntity, Player
from tilemap import Tilemap
from clouds import Clouds

pygame.init()


class Game:

    def __init__(self, caption):
        
        self.caption = caption
        
        self.SCENE_WIDTH = 960
        self.SCENE_HEIGHT = 720

        self.SCENE = pygame.display.set_mode(
            [self.SCENE_WIDTH, self.SCENE_HEIGHT]
        )

        self.DISPLAY = pygame.Surface([320, 240])

        self.fps = 60
        self.clock = pygame.time.Clock()


        self.assets = {
            'player': load_image('entities/player.png'),
            'grass': load_images('tiles/grass'),
            'stone': load_images('tiles/stone'),
            'background': load_image('background.png'),
            'clouds': load_images('clouds'),
            'player/idle': Animation(load_images('entities/player/idle'), img_dur=6),
            'player/run': Animation(load_images('entities/player/run'), img_dur=4),
            'player/jump': Animation(load_images('entities/player/jump')),
            'player/slide': Animation(load_images('entities/player/slide')),
            'player/wall_slide': Animation(load_images('entities/player/wall_slide')),
        }

        self.clouds = Clouds(self.assets['clouds'], count=16)
        
        
        self.movement = [False, False]

        self.player = Player(self, [50, 50], [8, 15])

        self.tilemap = Tilemap(self, tile_size=16)

        self.scroll = [0, 0]


    def run(self):

        while True:
            self.clock.tick(self.fps)
            current_fps = self.clock.get_fps()
            pygame.display.set_caption(f'{self.caption} {current_fps}')


            #camera
            self.scroll[0] += (self.player.rect().centerx - self.DISPLAY.get_width()/2 - self.scroll[0]) / 30
            self.scroll[1] += (self.player.rect().centery - self.DISPLAY.get_height()/2 - self.scroll[1]) / 30

            self.DISPLAY.fill([183, 229, 247])
            self.DISPLAY.blit(self.assets['background'], [0, 0])

            self.clouds.update()
            self.clouds.render(self.DISPLAY, offset=self.scroll)

            
            #print( self.tilemap.physics_rects_around(self.player.pos) )
            
            self.tilemap.render(self.DISPLAY, offset=self.scroll)

            


            
            self.player.update(self.tilemap, [self.movement[1] - self.movement[0], 0]) # Конец прошлого урока.
            self.player.render(self.DISPLAY, offset=self.scroll)
            
            scaled_DISPLAY = pygame.transform.scale_by(self.DISPLAY, 3)
            self.SCENE.blit(scaled_DISPLAY, [0, 0])
            


            pygame.display.update()
            

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_LEFT:
                        self.movement[0] = True

                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = True

                    if event.key == pygame.K_UP:
                        self.player.velocity[1] = -3


                if event.type == pygame.KEYUP:

                    if event.key == pygame.K_LEFT:
                        self.movement[0] = False

                    if event.key == pygame.K_RIGHT:
                        self.movement[1] = False
            

        



if __name__ == '__main__':
    game = Game('NXinja')
    game.run()







        
