import random


class Cloud:
    def __init__(self, pos, img, depth, speed):
        self.pos = pos
        self.img = img
        self.speed = speed
        self.depth = depth

    def update(self):
        self.pos[0] += self.speed

    def render(self, surf, offset):
        render_pos = [
            self.pos[0] - offset[0] * self.depth,
            self.pos[1] - offset[1] * self.depth
        ]
        surf.blit(self.img, [
                render_pos[0] % (surf.get_width() + self.img.get_width()) - self.img.get_width(),
                render_pos[1] % (surf.get_height() + self.img.get_height()) - self.img.get_height(),
            ])


class Clouds:
    def __init__(self, cloud_images, count=16):
        self.clouds = []

        for i in range(count):
            pos = [random.random() * 99999, random.random() * 99999]
            cloud_img = random.choice(cloud_images)
            speed = random.random() * 0.05 + 0.05
            depth = random.random() * 0.6 + 0.6
            self.clouds.append(
                    Cloud(pos, cloud_img, speed, depth)
                )


    def update(self):
        for cloud in self.clouds:
            cloud.update()

    def render(self, surf, offset):
        for cloud in self.clouds:
            cloud.render(surf, offset=offset)











        

            


