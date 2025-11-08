import sys

import pygame


from utils import load_images
from tilemap import Tilemap


class Editor:

    def __init__(self):
        pygame.init()

        pygame.display.set_caption('Editor')

        self.SCENE = pygame.display.set_mode([1280, 720])
        self.DISPLAY = pygame.Surface([320, 240])

        self.clock = pygame.time.Clock()
        self.FPS = 60

        self.assets = {
            'grass': load_images('tiles/grass')
        }

        self.movement = [False, False, False, False]

        self.tilemap = Tilemap(self, tile_size=16)

        # tilemap.load

        self.scroll = [0, 0]

        self.tile_list = list(self.assets)
        self.tile_group = 0
        self.tile_variant = 1

        self.clicking = False
        self.right_clicking = False
        self.shift = False
        self.ongrid = True

        self.running = True

    def run(self):
        while self.running:2
            
            self.DISPLAY.fill([183, 229, 247])

            current_tile_img = self.assets[self.tile_list[self.tile_group]][self.tile_variant]
            current_tile_img.set_alpha(200)
            

            self.DISPLAY.blit(current_tile_img, pygame.mouse.get_pos())
            


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        print('LKM')




            display_new_size = [self.DISPLAY.get_width() * 4, self.DISPLAY.get_height() * 3] 
            display_scaled = pygame.transform.scale(self.DISPLAY, display_new_size)
            self.SCENE.blit(display_scaled, [0, 0])
            pygame.display.update()

app = Editor()
app.run()
pygame.quit()







