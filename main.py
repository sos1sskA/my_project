import math
import random
import pygame
from settings import *

pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption(CAPTION)
W, H = screen.get_size()
clock = pygame.time.Clock()
font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)
big_font = pygame.font.SysFont(FONT_NAME, BIG_FONT_SIZE, bold=True)

CENTER = pygame.Vector2(W / 2, H / 2)

BUTTON_W, BUTTON_H = 400, 80
restart_rect = pygame.Rect(0, 0, BUTTON_W, BUTTON_H)
restart_rect.center = (W // 2, H // 2 + 220)
quit_rect = pygame.Rect(0, 0, BUTTON_W, BUTTON_H)
quit_rect.center = (W // 2, H // 2 + 330)


def draw_button(rect, label):
    hover = rect.collidepoint(pygame.mouse.get_pos())
    color = (90, 90, 90) if hover else (50, 50, 50)
    pygame.draw.rect(screen, color, rect, border_radius=12)
    text = font.render(label, False, (255, 255, 255))
    screen.blit(text, text.get_rect(center=rect.center))


def load_image(name, size=None):
    img = pygame.image.load(f"{ASSETS_DIR}/{name}").convert_alpha()
    if size:
        img = pygame.transform.scale(img, size)
    return img


tower_img = load_image(TOWER_IMAGE, TOWER_SIZE)
bullet_img = load_image(BULLET_IMAGE, BULLET_SIZE)

# кадры анимации для каждого цвета
tank_frames = {
    color: [load_image(TANK_IMAGE_TEMPLATE.format(color=color, frame=1), TANK_SIZE),
            load_image(TANK_IMAGE_TEMPLATE.format(color=color, frame=2), TANK_SIZE)]
    for color in TANK_COLORS
}

fake_tank_frames = {
    color: [load_image(FAKE_TANK_IMAGE_TEMPLATE.format(color=color, frame=1), TANK_SIZE),
            load_image(FAKE_TANK_IMAGE_TEMPLATE.format(color=color, frame=2), TANK_SIZE)]
    for color in TANK_COLORS
}

class Tank:
    def __init__(self):
        angle = random.uniform(0, 2 * math.pi)
        radius = math.hypot(W, H) / 2 + SPAWN_MARGIN
        self.pos = CENTER + pygame.Vector2(math.cos(angle), math.sin(angle)) * radius
        speed = random.uniform(TANK_SPEED_MIN, TANK_SPEED_MAX)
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


class FakeTank:
    def __init__(self):
        angle = random.uniform(0, 2 * math.pi)
        radius = math.hypot(W, H) / 2 + SPAWN_MARGIN
        self.pos = CENTER + pygame.Vector2(math.cos(angle), math.sin(angle)) * radius
        speed = random.uniform(TANK_SPEED_MIN, TANK_SPEED_MAX)
        self.vel = (CENTER - self.pos).normalize() * speed
        deg = math.degrees(angle) + 180
        color = random.choice(TANK_COLORS)
        self.frames = [pygame.transform.rotate(f, -deg) for f in fake_tank_frames[color]]
        self.frame_index = 0
        self.anim_timer = random.uniform(0, ANIM_DELAY) 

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
        m = BULLET_OFFSCREEN_MARGIN
        return not (-m < self.pos.x < W + m and -m < self.pos.y < H + m)

    def draw(self, surf):
        surf.blit(self.image, self.image.get_rect(center=self.pos))


tanks, fake_tanks, bullets = [], [], []
score = 0
game_over = False
spawn_timer = 0.0
spawn_delay = START_SPAWN_DELAY
shot_timer = 0.0
direction = pygame.Vector2(1, 0)
angle_deg = 0
fake_chance = 0.1


def reset_game():
    global score, game_over, spawn_timer, spawn_delay, shot_timer, fake_chance
    tanks.clear()
    fake_tanks.clear()
    bullets.clear()
    score = 0
    game_over = False
    spawn_timer = 0.0
    spawn_delay = START_SPAWN_DELAY
    shot_timer = SHOT_COOLDOWN
    fake_chance = 0.1


running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and game_over:
            if restart_rect.collidepoint(event.pos):
                reset_game()
            elif quit_rect.collidepoint(event.pos):
                running = False

    dt = clock.tick(60) / 1000  # секунды между кадрами

    # угол от башни к мыши
    if not game_over:
        mx, my = pygame.mouse.get_pos()
        direction = pygame.Vector2(mx, my) - CENTER
        if direction.length() > 0:
            direction = direction.normalize()
        else:
            direction = pygame.Vector2(1, 0)
        angle_deg = math.degrees(math.atan2(direction.y, direction.x))

    # стрельба из башни
    shot_timer = max(0, shot_timer - dt)
    if not game_over and shot_timer == 0 and pygame.mouse.get_pressed()[0]:
        muzzle = CENTER + direction * MUZZLE_DIST
        bullets.append(Bullet(muzzle, direction, angle_deg))
        shot_timer = SHOT_COOLDOWN

    # спавн танков
    if not game_over:
        spawn_timer += dt
        if spawn_timer >= spawn_delay:
            spawn_timer = 0
            fake_chance = min(fake_chance + CHANCE_STEP, MAX_CHANCE)
            probability = random.random()
            if probability > fake_chance:
                tanks.append(Tank())
            else: 
                fake_tanks.append(FakeTank())
            spawn_delay = max(MIN_SPAWN_DELAY, spawn_delay - SPAWN_DELAY_STEP)  # постепенно сложнее

        for t in tanks:
            t.update(dt)
        for f in fake_tanks:
            f.update(dt)
        for b in bullets:
            b.update(dt)

        # попадания
        for b in bullets[:]:
            for t in tanks[:]:
                if b.pos.distance_to(t.pos) < HIT_RADIUS:
                    bullets.remove(b)
                    tanks.remove(t)
                    score += 1
                    break

        for b in bullets[:]:
            for f in fake_tanks[:]:
                if b.pos.distance_to(f.pos) < HIT_RADIUS:
                    bullets.remove(b)
                    fake_tanks.remove(f)
                    game_over = True
                    break

        
        # танк доехал до башни
        for t in tanks[:]:
            if t.pos.distance_to(CENTER) < TOWER_HIT_RADIUS:
                game_over = True

        for f in fake_tanks[:]:
            if f.pos.distance_to(CENTER) < TOWER_HIT_RADIUS:
                fake_tanks.remove(f)

        bullets = [b for b in bullets if not b.off_screen()]

    # отрисовка
    screen.fill((BACKGROUND_COLOR))
    for t in tanks:
        t.draw(screen)
    for f in fake_tanks:
        f.draw(screen)
    for b in bullets:
        b.draw(screen)

    # поворот башни
    rotated = pygame.transform.rotate(tower_img, -angle_deg)
    screen.blit(rotated, rotated.get_rect(center=CENTER))

    screen.blit(font.render(f"Score: {score}", False, TEXT_COLOR), (4, 4))
    if game_over:
        text = big_font.render("GAME OVER", False, GAME_OVER_COLOR)
        screen.blit(text, text.get_rect(center=(W // 2, 100)))
        draw_button(restart_rect, "Играть заново")
        draw_button(quit_rect, "Выйти из игры")

    pygame.display.flip()

pygame.quit()
