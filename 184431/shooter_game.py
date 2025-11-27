import pygame
import random

pygame.init()

# Размеры окна
WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Игра на астероиды и врагов")
clock = pygame.time.Clock()

# Загрузка изображений
rocket_img = pygame.image.load('rocket.png')
enemy_img = pygame.image.load('ufo.png')
asteroid_img = pygame.image.load('asteroid.png')

# Создаем изображение для пули
bullet_img = pygame.Surface((5, 10))
bullet_img.fill((255, 255, 0))

# Создаем шрифт для отображения счетчика врагов
font = pygame.font.SysFont('Arial', 30)

# Переменная счетчика уничтоженных врагов
enemies_destroyed = 0

# Класс для ракеты
class Rocket(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(rocket_img, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 10
        self.speed_x = 0

    def update(self):
        self.rect.x += self.speed_x
        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > WIDTH:
            self.rect.right = WIDTH

# Класс для врага
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('ufo.png')
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = 1.3

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.rect.x = random.randint(0, WIDTH - self.rect.width)
            self.rect.y = -self.rect.height

# Класс для астероида (остается неподвижным и не уничтожается)
class Asteroid(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('asteroid.png')
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = -self.rect.height
        self.speed = 2

    def update(self):
        self.rect.y += self.speed
        if self.rect.top > HEIGHT:
            self.rect.x = random.randint(0, WIDTH - self.rect.width)
            self.rect.y = -self.rect.height

# Класс для пуль
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 10))
        self.image.fill((255, 255, 0))
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.top = y
        self.speed_y = -10

    def update(self):
        self.rect.y += self.speed_y
        if self.rect.bottom < 0:
            self.kill()

# Создаем героя
player = Rocket()

# Группы спрайтов
all_sprites = pygame.sprite.Group()
enemies = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
bullets = pygame.sprite.Group()

all_sprites.add(player)

# Создаем врагов и астероиды
for _ in range(3):
    enemy = Enemy()
    enemies.add(enemy)
    all_sprites.add(enemy)

for _ in range(4):
    asteroid = Asteroid()
    asteroids.add(asteroid)
    all_sprites.add(asteroid)

# Переменная для контроля стрельбы
shoot_cooldown = 500  # милисекунды
last_shot_time = 0

running = True
while running:
    dt = clock.tick(60)
    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player.speed_x = -5
            elif event.key == pygame.K_RIGHT:
                player.speed_x = 5
            elif event.key == pygame.K_SPACE:
                # Ограничение по времени между выстрелами
                if current_time - last_shot_time > shoot_cooldown:
                    bullet = Bullet(player.rect.centerx, player.rect.top)
                    bullets.add(bullet)
                    all_sprites.add(bullet)
                    last_shot_time = current_time

        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player.speed_x = 0

    # Обновляем все спрайты
    all_sprites.update()

    # Проверка столкновений пуль с врагами
    hits_enemies = pygame.sprite.groupcollide(bullets, enemies, True, True)
    for hit in hits_enemies:
        enemies_destroyed += 1  # Увеличиваем счетчик уничтоженных врагов
        # Создаем нового врага
        new_enemy = Enemy()
        enemies.add(new_enemy)
        all_sprites.add(new_enemy)

    # Проверка столкновений пуль с астероидами (остаются неподвижными и не уничтожаются)
    # В данном коде пули не уничтожают астероиды, поэтому ничего не делаем для этого

    # Проверка столкновений ракеты с врагами
    if pygame.sprite.spritecollideany(player, enemies):
        print("Столкновение с врагом!")
        running = False  # или можно реализовать другую логику конца игры

    # Проверка столкновений ракеты с астероидами
    if pygame.sprite.spritecollideany(player, asteroids):
        print("Столкновение с астероидом!")
        running = False

    # Отрисовка фона
    screen.fill((0, 0, 0))

    # Рисуем все спрайты
    all_sprites.draw(screen)

    # Отображение счетчика уничтоженных врагов
    text = font.render(f"Уничтожено врагов: {enemies_destroyed}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()

pygame.quit()