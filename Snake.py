import pygame
import random
import sys
import cowsay

# Инициализация
pygame.init()

# Размеры окна
WIDTH = 600
HEIGHT = 400
BLOCK = 20

# Цвета
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PlayErsGames Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

# Шрифты
font = pygame.font.SysFont(None, 35)
cow_font = pygame.font.SysFont("consolas", 18)

def draw_snake(snake):
    for block in snake:
        pygame.draw.rect(screen, GREEN, (*block, BLOCK, BLOCK))


def message(text, color, y_offset=0):
    msg = font.render(text, True, color)
    screen.blit(msg, [WIDTH // 4, HEIGHT // 3 + y_offset])

def draw_multiline_text(text, color, start_y):
    lines = text.split("\n")
    y = start_y
    for line in lines:
        rendered = cow_font.render(line, True, color)
        screen.blit(rendered,(50, y))
        y += 20

def game():
    snake = [[100, 100]]
    direction = "RIGHT"
    food = [random.randrange(0, WIDTH, BLOCK),
            random.randrange(0, HEIGHT, BLOCK)]

    score = 0
    speed = 10

    running = True
    while running:
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                if event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                if event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"

        head = snake[0].copy()

        if direction == "LEFT":
            head[0] -= BLOCK
        if direction == "RIGHT":
            head[0] += BLOCK
        if direction == "UP":
            head[1] -= BLOCK
        if direction == "DOWN":
            head[1] += BLOCK

        # Проверка столкновения со стеной
        if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
            running = False

        # Проверка столкновения с собой
        if head in snake:
            running = False

        snake.insert(0, head)

        # Если съели еду
        if head == food:
            score += 1
            food = [random.randrange(0, WIDTH, BLOCK),
                    random.randrange(0, HEIGHT, BLOCK)]
        else:
            snake.pop()

        pygame.draw.rect(screen, RED, (*food, BLOCK, BLOCK))
        draw_snake(snake)

        score_text = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_text, [10, 10])

        pygame.display.update()
        clock.tick(speed)

    # Экран окончания игры
    screen.fill(BLACK)
    message("Game Over!", RED, 40)
    message(f"Final Score: {score}", WHITE, 20)

    cow_text = cowsay.get_output_string("cow", "LOOOOOOOOOX")
    draw_multiline_text(cow_text, WHITE, HEIGHT // 2 - 15)

    pygame.display.update()
    pygame.time.wait(3000)


if __name__ == "__main__":
    game()
