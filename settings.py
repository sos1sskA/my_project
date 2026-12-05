# ---------- Окно ----------
CAPTION = 'TOWER BLAST'
BACKGROUND_COLOR = (134, 163, 118)

# ---------- Шрифты ----------
FONT_NAME = 'consolas'
FONT_SIZE = 40
BIG_FONT_SIZE = 90
TEXT_COLOR = (255, 255, 255)
GAME_OVER_COLOR = (255, 90, 90)

# ---------- Картинки ----------
ASSETS_DIR = "assets"
TOWER_IMAGE = "tower.png"
BULLET_IMAGE = "bullet.png"
TANK_COLORS = ["blue", "green", "yellow", "red"]
HITTED_TANK_COLORS = ["yellow", "red"]
# для танка собирается имя вида red_tank1.png, red_tank2.png
TANK_IMAGE_TEMPLATE = "{color}_tank{frame}.png"
FAKE_TANK_IMAGE_TEMPLATE = "fake_{color}_tank{frame}.png"
HITTED_TANK_IMAGE_TEMPLATE = "{color}_hitted_tank{frame}.png"

TANK_SIZE = (150, 150)
TOWER_SIZE = (250, 250)
BULLET_SIZE = (200, 200)

# ---------- Башня и стрельба ----------
MUZZLE_DIST = 48            # расстояние от центра до конца ствола
SHOT_COOLDOWN = 0.15        # секунд между выстрелами
BULLET_SPEED = 900
BULLET_OFFSCREEN_MARGIN = 40

# ---------- Танки ----------
TANK_SPEED_MIN = 100
TANK_SPEED_MAX = 150
ANIM_DELAY = 0.1            # через сколько секунд переключается кадр танка
SPAWN_MARGIN = 120          # насколько далеко за краем экрана появляются танки
ARMORED_TANKS = ["yellow", "red"]
HEAVY_ARMOR = 2             # значение брони бронированного танка
LIGHT_ARMOR = 1             # значение брони обычного танка
HIT_TIMER = 0.1             # время анимации подбития

# ---------- Спавн и сложность ----------
START_SPAWN_DELAY = 2.0
MIN_SPAWN_DELAY = 0.4
SPAWN_DELAY_STEP = 0.02     # на сколько ускоряется спавн после каждого танка
CHANCE_STEP = 0.01          # шанс появления фейкового танка увеличивается
MAX_CHANCE = 0.5
ARMORED_CHANCE = 0.3        # спавн бронированных танков

# ---------- Столкновения ----------
HIT_RADIUS = 60             # попадание пули по танку
TOWER_HIT_RADIUS = 180      # танк доехал до башни -> game over

# ---------- Кнопки ----------
BUTTON_W = 400
BUTTON_H = 80
