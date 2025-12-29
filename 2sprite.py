import pygame

WIDTH, HEIGHT = 640, 480
BG = (30, 30, 30)
PLAYER_COLOR = (70, 180, 240)
OTHER_COLOR = (255, 0, 0)
SPEED = 5

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Two Rectangles")
    clock = pygame.time.Clock()

    player = pygame.Rect(50, 50, 50, 50)
    other = pygame.Rect(300, 200, 120, 70)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (keys[pygame.K_LEFT] or keys[pygame.K_a])
        dy = (keys[pygame.K_DOWN] or keys[pygame.K_s]) - (keys[pygame.K_UP] or keys[pygame.K_w])

        player.x += dx * SPEED
        player.y += dy * SPEED

        # keep inside screen
        player.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

        screen.fill(BG)
        pygame.draw.rect(screen, PLAYER_COLOR, player)
        pygame.draw.rect(screen, OTHER_COLOR, other)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()