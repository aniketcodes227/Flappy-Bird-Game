import pygame
import random
import sys

# -------------------- GAME SETTINGS --------------------
pygame.init()

WIDTH, HEIGHT = 400, 700
GROUND = 620

GRAVITY = 0.4
JUMP = -7
SPEED = 3
GAP = 180
PIPE_WIDTH = 70

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()
big_font = pygame.font.Font(None, 90)
small_font = pygame.font.Font(None, 36)
score_font = pygame.font.Font(None, 48)

# -------------------- PIPE CREATION --------------------
def new_pipe(x):
    top = random.randint(100, 340)
    return {
        "x": x,
        "top": top,
        "passed": False
    }


# -------------------- RESET GAME --------------------
def reset():
    global bird, bird_y, velocity, pipes, score, game_over

    bird = pygame.Rect(80, 300, 34, 34)
    bird_y = float(bird.y)
    velocity = 0

    pipes = [new_pipe(450), new_pipe(700)]
    score = 0
    game_over = False


reset()

# -------------------- MAIN GAME LOOP --------------------
while True:

    # Events and controls
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if game_over:
                    reset()
                else:
                    velocity = JUMP

    # Background
    screen.fill((112, 197, 206))

    if not game_over:
        # Bird movement and gravity
        velocity += GRAVITY
        bird_y += velocity
        bird.y = int(bird_y)

        # Move pipes
        for pipe in pipes:
            pipe["x"] -= SPEED

            # Recycle pipes after they leave the screen
            if pipe["x"] < -PIPE_WIDTH:
                pipe.update(new_pipe(pipe["x"] + 500))

        # Draw pipes and check collision
        for pipe in pipes:
            x = int(pipe["x"])
            top = pipe["top"]

            upper_pipe = pygame.Rect(x, 0, PIPE_WIDTH, top)
            lower_pipe = pygame.Rect(
                x, top + GAP, PIPE_WIDTH,
                GROUND - (top + GAP)
            )

            pygame.draw.rect(screen, (80, 180, 60), upper_pipe)
            pygame.draw.rect(screen, (40, 100, 30), upper_pipe, 4)

            pygame.draw.rect(screen, (80, 180, 60), lower_pipe)
            pygame.draw.rect(screen, (40, 100, 30), lower_pipe, 4)

            # Collision detection
            if bird.colliderect(upper_pipe) or bird.colliderect(lower_pipe):
                game_over = True

            # Score: increase once when the pipe passes the bird
            passed_now = x + PIPE_WIDTH < bird.left
            if passed_now and not pipe["passed"]:
                pipe["passed"] = True
                score += 1

        # Check top and ground boundaries
        if bird.top < 0 or bird.bottom > GROUND:
            game_over = True

    else:
        # Draw stationary pipes after game over
        for pipe in pipes:
            x = int(pipe["x"])
            top = pipe["top"]

            upper_pipe = pygame.Rect(x, 0, PIPE_WIDTH, top)
            lower_pipe = pygame.Rect(
                x, top + GAP, PIPE_WIDTH,
                GROUND - (top + GAP)
            )

            pygame.draw.rect(screen, (80, 180, 60), upper_pipe)
            pygame.draw.rect(screen, (40, 100, 30), upper_pipe, 4)
            pygame.draw.rect(screen, (80, 180, 60), lower_pipe)
            pygame.draw.rect(screen, (40, 100, 30), lower_pipe, 4)

    # Ground and grass
    soil = (0, GROUND, WIDTH, HEIGHT - GROUND)
    grass = (0, GROUND, WIDTH, 18)

    pygame.draw.rect(screen, (222, 216, 149), soil)
    pygame.draw.rect(screen, (115, 191, 46), grass)

    # Draw bird: body, eye and beak
    cx, cy = bird.center
    yellow = (255, 215, 0)
    orange = (255, 120, 0)

    pygame.draw.circle(screen, yellow, (cx, cy), 19)

    eye = (cx + 8, cy - 6)
    dot = (cx + 10, cy - 6)

    pygame.draw.circle(screen, "white", eye, 7)
    pygame.draw.circle(screen, "black", dot, 3)

    pygame.draw.polygon(
        screen,
        orange,
        [(cx + 14, cy), (cx + 28, cy + 5), (cx + 13, cy + 10)]
    )

    # Display score
    score_text = score_font.render(str(score), True, "white")
    score_rect = score_text.get_rect(center=(WIDTH // 2, 70))
    screen.blit(score_text, score_rect)

    # Game Over screen
    if game_over:
        pygame.draw.rect(
            screen,
            "white",
            (50, 250, 300, 160),
            border_radius=16
        )

        messages = [
            "GAME OVER",
            f"Score: {score}",
            "SPACE to restart"
        ]

        for i, message in enumerate(messages):
            line = small_font.render(message, True, "black")
            line_rect = line.get_rect(center=(WIDTH // 2, 285 + i * 45))
            screen.blit(line, line_rect)

    pygame.display.flip()
    clock.tick(60)
