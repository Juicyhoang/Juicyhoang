import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
screen_width = 600
screen_height = 400
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Snake Game")

# Colors
black = (0, 0, 0)
white = (255, 255, 255)

# Snake class
class Snake:
    def __init__(self):
        self.position = [100, 50]
        self.body = [[100, 50], [90, 50], [80, 50]]
        self.direction = "RIGHT"
        self.change_to = self.direction

    def change_dir_to(self, dir):
        if dir == "RIGHT" and not self.direction == "LEFT":
            self.direction = "RIGHT"
        if dir == "LEFT" and not self.direction == "RIGHT":
            self.direction = "LEFT"
        if dir == "UP" and not self.direction == "DOWN":
            self.direction = "UP"
        if dir == "DOWN" and not self.direction == "UP":
            self.direction = "DOWN"

    def move(self):
        if self.direction == "RIGHT":
            self.position[0] += 10
        if self.direction == "LEFT":
            self.position[0] -= 10
        if self.direction == "UP":
            self.position[1] -= 10
        if self.direction == "DOWN":
            self.position[1] += 10
        self.body.insert(0, list(self.position))

    def grow(self):
        pass # The body will grow because we won't pop the tail

    def shrink(self):
        self.body.pop()

    def draw(self, surface):
        for pos in self.body:
            pygame.draw.rect(surface, white, pygame.Rect(pos[0], pos[1], 10, 10))

# Food class
class Food:
    def __init__(self):
        self.position = [random.randrange(1, (screen_width//10)) * 10,
                         random.randrange(1, (screen_height//10)) * 10]
        self.is_food_on_screen = True

    def draw(self, surface):
        pygame.draw.rect(surface, white, pygame.Rect(self.position[0], self.position[1], 10, 10))

    def respawn(self):
        self.position = [random.randrange(1, (screen_width//10)) * 10,
                         random.randrange(1, (screen_height//10)) * 10]

# Game loop
def game_loop():
    snake = Snake()
    food = Food()
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    snake.change_dir_to("RIGHT")
                if event.key == pygame.K_LEFT:
                    snake.change_dir_to("LEFT")
                if event.key == pygame.K_UP:
                    snake.change_dir_to("UP")
                if event.key == pygame.K_DOWN:
                    snake.change_dir_to("DOWN")

        snake.move()

        # Wall collision
        if snake.position[0] < 0 or snake.position[0] > screen_width-10:
            game_over(score)
        if snake.position[1] < 0 or snake.position[1] > screen_height-10:
            game_over(score)

        # Body collision
        for block in snake.body[1:]:
            if snake.position == block:
                game_over(score)

        # Snake and food collision
        if snake.position == food.position:
            score += 1
            snake.grow()
            food.respawn()
        else:
            snake.shrink()

        screen.fill(black)
        snake.draw(screen)
        food.draw(screen)
        show_score(score)
        pygame.display.update()
        pygame.time.Clock().tick(15)

def show_score(score):
    font = pygame.font.SysFont('arial', 20)
    score_surface = font.render(f"Score: {score}", True, white)
    screen.blit(score_surface, (10, 10))

def game_over(score):
    font = pygame.font.SysFont('arial', 40)
    game_over_surface = font.render("Game Over", True, white)
    screen.blit(game_over_surface, (screen_width/2 - 100, screen_height/2 - 50))
    show_score(score)
    pygame.display.flip()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_loop()
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

if __name__ == "__main__":
    while True:
        game_loop()
