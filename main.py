import math
import random
import pygame

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
W, H = screen.get_size()
clock = pygame.time.Clock()
font = pygame.font.SysFont('consolas', 40)
big_font = pygame.font.SysFont('consolas', 90, bold=True)

CENTER = pygame.Vector2(W / 2, H / 2)

TANK_SIZE = (150, 150)
TOWER_SIZE = (250, 250)
BULLET_SIZE = (200,200)
MUZZLE_DIST = 48            # расстояние от центра до конца ствола
ANIM_DELAY = 0.2            # через сколько секунд переключается кадр танка
SHOT_COOLDOWN = 0.15        # секунд между выстрелами
BULLET_SPEED = 900
shot_timer = 0.0


def load_image(name, size=None):
    img = pygame.image.load(name).convert_alpha()
    if size:
        img = pygame.transform.scale(img, size)
    return img


tower_img = load_image("tower.png", TOWER_SIZE)
bullet_img = load_image("bullet.png", BULLET_SIZE)

# кадры анимации для каждого цвета
TANK_COLORS = ["red", "blue", "green", "yellow"]
tank_frames = {
    color: [load_image(f"{color}_tank1.png", TANK_SIZE),
            load_image(f"{color}_tank2.png", TANK_SIZE)]
    for color in TANK_COLORS


class Tank:
    def __init__(self):
        angle = random.uniform(0, 2 * math.pi)
        radius = 1100
        self.pos = CENTER + pygame.Vector2(math.cos(angle), math.sin(angle)) * radius
        speed = random.uniform(100, 150)
        self.vel = (CENTER - self.pos).normalize() * speed

        # выбор цвета танка и направление к башне
        deg = math.degrees(angle) + 180
        color = random.choice(TANK_COLORS)
        self.frames = [pygame.transform.rotate(f, -deg) for f in tank_frames[color]]

        self.frame_index = 0
        self.anim_timer = random.uniform(0, ANIM_DELAY)  # чтобы танки не мигали синхронно

    def update(self, dt):
        self.pos += self.vel * dt
        self.anim_timer += dt
        if self.anim_timer >= ANIM_DELAY:
            self.anim_timer -= ANIM_DELAY
            self.frame_index = (self.frame_index + 1) % len(self.frames)

    def draw(self, surf):
        image = self.frames[self.frame_index]
        surf.blit(image, image.get_rect(center=self.pos))


class Bullet:
    def __init__(self, pos, direction, angle_deg):
        self.pos = pygame.Vector2(pos)
        self.vel = direction * BULLET_SPEED
        # пуля поворачивается по направлению полёта
        self.image = pygame.transform.rotate(bullet_img, -angle_deg)

    def update(self, dt):
        self.pos += self.vel * dt

    def off_screen(self):
        return not (-40 < self.pos.x < W + 40 and -40 < self.pos.y < H + 40)

    def draw(self, surf):
        surf.blit(self.image, self.image.get_rect(center=self.pos))

