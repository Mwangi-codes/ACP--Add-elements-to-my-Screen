import pygame

pygame.init()

WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My first game screen")

WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
BLACK = (0, 0, 0)

rect_width, rect_height = 150, 80
rect_x = (WIDTH - rect_width) // 2
rect_y = (HEIGHT - rect_height) // 2

font = pygame.font.SysFont(None, 36)
text = font.render("Hello Pygame", True, BLACK)
text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 80))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (rect_x, rect_y, rect_width, rect_height))
    screen.blit(text, text_rect)

    pygame.display.update()

pygame.quit()
