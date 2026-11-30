import pygame

#initialize pygame
pygame.init()

#create game window
WIDTH = 400
HEIGHT = 600

bird_x = 100
bird_y = 300

bird_velocity = 0
gravity = 0.5
jump_strength = -8


pipe_x = 400
pipe_width = 60
pipe_gap = 160

pipe_top_height = 150
pipe_speed = 3


screen = pygame.display.set_mode((WIDTH, HEIGHT))

# set window title
pygame.display.set_caption("My First Flabby Bird Game")

SKY_BLUE = (135,206,235)

# GAME CLOCK
clock = pygame.time.Clock()

running = True

while running:
    # Check events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_velocity = jump_strength

    # Background color
    screen.fill(SKY_BLUE)

    pipe_x -= pipe_speed

    # top pipe
    pygame.draw.rect(
        screen,
        (0, 180, 0),
        (pipe_x, 0, pipe_width, pipe_top_height)
    )

    # bottom pipe
    pygame.draw.rect(
        screen,
        (0, 180, 0),
        (
            pipe_x,
            pipe_top_height + pipe_gap,
            pipe_width,
            HEIGHT
        )
    )

    bird_velocity += gravity
    bird_y += bird_velocity

    # draw bird
    # pygame.draw.circle(screen, color, position, radius)
    pygame.draw.circle(
        screen,
        (255,220,0),
        (bird_x, int(bird_y)),
        20
    )

    #When the pipe leaves the screen, move it back to the right:
    if pipe_x < -pipe_width:
        pipe_x = WIDTH

    # Update display
    pygame.display.update()

    # Limit game to 60 FPS
    clock.tick(60)

# Close pygame
pygame.quit()