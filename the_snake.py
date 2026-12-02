"""Игра «Изгиб Питона»."""

from random import choice

import pygame

# Константы для размеров поля и сетки:
SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Направления движения:
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Цвет фона - черный:
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Цвет границы ячейки
BORDER_COLOR = (93, 216, 228)

# Цвет яблока
APPLE_COLOR = (255, 0, 0)

# Цвет змейки
SNAKE_COLOR = (0, 255, 0)

# Скорость движения змейки:
SPEED = 20

# Настройка игрового окна:
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)

# Заголовок окна игрового поля:
pygame.display.set_caption('Змейка')

# Настройка времени:
clock = pygame.time.Clock()


KEY_DIRECTIONS = {
    pygame.K_UP: UP,
    pygame.K_DOWN: DOWN,
    pygame.K_LEFT: LEFT,
    pygame.K_RIGHT: RIGHT,
}
CELL_COUNT = GRID_WIDTH * GRID_HEIGHT


class GameObject:
    """Игровой объект с позицией и цветом."""

    def __init__(self, body_color=None):
        """Задать начальную позицию и цвет."""
        self.position = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.body_color = body_color

    def draw(self):
        """Предоставить точку расширения для отрисовки объекта."""

    def draw_cell(self, position):
        """Заполнить клетку цветом объекта и нарисовать рамку."""
        rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)


class Apple(GameObject):
    """Яблоко в случайной свободной клетке поля."""

    def __init__(self):
        """Установить цвет и случайную позицию."""
        super().__init__(APPLE_COLOR)
        self.randomize_position()

    def randomize_position(self, occupied=()):
        """Выбрать случайную клетку вне тела змейки."""
        occupied = set(occupied)
        self.position = choice([
            (x, y)
            for y in range(0, SCREEN_HEIGHT, GRID_SIZE)
            for x in range(0, SCREEN_WIDTH, GRID_SIZE)
            if (x, y) not in occupied
        ])

    def draw(self):
        """Нарисовать яблоко на игровом поле."""
        self.draw_cell(self.position)


class Snake(GameObject):
    """Змейка с сегментами, упорядоченными от головы к хвосту."""

    def __init__(self):
        """Создать змейку длиной в одну клетку."""
        super().__init__(SNAKE_COLOR)
        self.reset()

    def update_direction(self):
        """Применить направление из последнего нажатия."""
        if self.next_direction is not None:
            self.direction = self.next_direction
            self.next_direction = None

    def move(self):
        """Сдвинуть голову и при необходимости освободить хвост."""
        x, y = self.get_head_position()
        dx, dy = self.direction
        self.positions.insert(0, (
            (x + dx * GRID_SIZE) % SCREEN_WIDTH,
            (y + dy * GRID_SIZE) % SCREEN_HEIGHT,
        ))
        self.last = None
        if len(self.positions) > self.length:
            self.last = self.positions.pop()

    def draw(self):
        """Стереть освобождённую клетку и нарисовать сегменты."""
        if self.last is not None:
            rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, rect)
        for position in self.positions:
            self.draw_cell(position)

    def get_head_position(self):
        """Вернуть координаты головы змейки."""
        return self.positions[0]

    def reset(self):
        """Вернуть змейку в центр поля и направить вправо."""
        self.length = 1
        self.positions = [self.position]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None


def handle_keys(game_object):
    """Обработать стрелки и закрытие игрового окна."""
    dx, dy = game_object.direction
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN:
            direction = KEY_DIRECTIONS.get(event.key)
            if direction is not None and direction != (-dx, -dy):
                game_object.next_direction = direction


def main():
    """Запустить игру и обновлять поле на каждом такте."""
    pygame.init()
    snake = Snake()
    apple = Apple()
    if apple.position in snake.positions:
        apple.randomize_position(snake.positions)
    screen.fill(BOARD_BACKGROUND_COLOR)

    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        head = snake.get_head_position()
        if head in snake.positions[1:]:
            snake.reset()
            screen.fill(BOARD_BACKGROUND_COLOR)
            if apple.position in snake.positions:
                apple.randomize_position(snake.positions)
        elif head == apple.position:
            snake.length += 1
            snake.positions.append(snake.last)
            snake.last = None
            if snake.length == CELL_COUNT:
                snake.reset()
                screen.fill(BOARD_BACKGROUND_COLOR)
            apple.randomize_position(snake.positions)

        snake.draw()
        apple.draw()
        pygame.display.update()


if __name__ == '__main__':
    main()
