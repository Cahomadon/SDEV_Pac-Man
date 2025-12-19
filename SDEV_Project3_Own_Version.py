import pygame
import random

pygame.init()

# -------------------------
# CONSTANTS
# -------------------------
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 30
ROWS, COLS = HEIGHT // GRID_SIZE, WIDTH // GRID_SIZE

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# -------------------------
# LEVEL DEFINITIONS
# -------------------------

level_1_maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 4, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1],
    [1, 2, 1, 3, 1, 2, 1, 3, 2, 2, 2, 2, 1, 3, 1, 2, 1, 3, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

level_2_maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 4, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1],
    [1, 2, 1, 3, 1, 2, 1, 3, 2, 0, 0, 2, 1, 3, 1, 2, 1, 3, 2, 1],
    [1, 2, 1, 2, 1, 2, 1, 2, 2, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

level_3_maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 4, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1],
    [1, 2, 1, 3, 1, 2, 1, 3, 2, 0, 0, 2, 1, 3, 1, 2, 1, 3, 2, 1],
    [1, 2, 1, 2, 1, 2, 1, 2, 2, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]
level_4_maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 4, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 2, 1, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 1],
    [1, 2, 1, 3, 1, 2, 1, 3, 2, 0, 0, 2, 1, 3, 1, 2, 1, 3, 2, 1],
    [1, 2, 1, 2, 1, 2, 1, 2, 2, 2, 2, 2, 2, 2, 1, 2, 1, 2, 2, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

all_levels = [level_1_maze, level_2_maze, level_3_maze, level_4_maze]


# -------------------------
# GLOBAL VARIABLES
# -------------------------
maze = []
pacman_pos = [0, 0]
ghost_positions = []
pellet_positions = []
score = 0
lives = 3
current_level_index = 0


# -------------------------
# HELPER FUNCTIONS
# -------------------------

def display_message(screen, message, color=WHITE):
    font = pygame.font.Font(None, 50)
    text = font.render(message, True, color)
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(text, rect)
    pygame.display.flip()
    pygame.time.delay(1500)


def load_level(level_index):
    global maze, pacman_pos, ghost_positions, pellet_positions

    maze = [row[:] for row in all_levels[level_index]]
    ghost_positions = []
    pellet_positions = []

    for r in range(len(maze)):
        for c in range(len(maze[r])):
            if maze[r][c] == 4:
                pacman_pos = [r, c]
            elif maze[r][c] == 3:
                ghost_positions.append([r, c])
            elif maze[r][c] == 2:
                pellet_positions.append((r, c))

    print(f"Loaded Level {level_index + 1}")


def draw_maze(screen):
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            x, y = c * GRID_SIZE, r * GRID_SIZE
            cell = maze[r][c]

            if cell == 1:
                pygame.draw.rect(screen, BLUE, (x, y, GRID_SIZE, GRID_SIZE))
            elif cell == 2:
                pygame.draw.circle(screen, WHITE, (x + 15, y + 15), 5)
            elif cell == 3:
                pygame.draw.circle(screen, RED, (x + 15, y + 15), 12)
            elif cell == 4:
                pygame.draw.circle(screen, YELLOW, (x + 15, y + 15), 12)


def check_bounds(r, c):
    return 0 <= r < ROWS and 0 <= c < COLS


def move_pacman(direction, screen):
    global pacman_pos, score

    r, c = pacman_pos
    nr, nc = r, c

    if direction == "UP": nr -= 1
    elif direction == "DOWN": nr += 1
    elif direction == "LEFT": nc -= 1
    elif direction == "RIGHT": nc += 1

    if not check_bounds(nr, nc): 
        return

    if maze[nr][nc] != 1:
        # Eat pellet
        if (nr, nc) in pellet_positions:
            pellet_positions.remove((nr, nc))
            score += 10

        maze[r][c] = 0
        pacman_pos = [nr, nc]
        maze[nr][nc] = 4

    check_collision(screen)
    check_win_condition(screen)


def move_ghosts(screen):
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]

    for ghost in ghost_positions:
        r, c = ghost
        random.shuffle(dirs)

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            if check_bounds(nr, nc) and maze[nr][nc] in (0, 2):
                # Restore pellet if ghost was standing on one
                if (r, c) in pellet_positions:
                    maze[r][c] = 2
                else:
                    maze[r][c] = 0

                ghost[0], ghost[1] = nr, nc
                maze[nr][nc] = 3
                break

    check_collision(screen)


def check_collision(screen):
    global lives, pacman_pos

    for ghost in ghost_positions:
        if pacman_pos == ghost:
            lives -= 1
            if lives > 0:
                display_message(screen, "You lost a life!", RED)
            else:
                display_message(screen, "GAME OVER!", RED)
                pygame.quit()
                exit()

            # Reset position
            for r in range(len(maze)):
                for c in range(len(maze[r])):
                    if maze[r][c] == 4:
                        maze[r][c] = 0

            r, c = find_pacman_start()
            pacman_pos = [r, c]
            maze[r][c] = 4


def check_win_condition(screen):
    global current_level_index

    if not pellet_positions:
        current_level_index += 1
        if current_level_index >= len(all_levels):
            display_message(screen, "YOU WIN!", YELLOW)
            pygame.quit()
            exit()

        display_message(screen, f"Level {current_level_index} Complete!", YELLOW)
        load_level(current_level_index)


def find_pacman_start():
    for r in range(len(maze)):
        for c in range(len(maze[r])):
            if maze[r][c] == 4:
                return r, c
    return 1, 1  # fallback


# -------------------------
# MAIN LOOP
# -------------------------

def main():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Pac-Man (Fixed Version)")
    clock = pygame.time.Clock()

    load_level(0)

    while True:
        screen.fill(BLACK)
        draw_maze(screen)

        # HUD
        font = pygame.font.Font(None, 36)
        screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
        screen.blit(font.render(f"Lives: {lives}", True, WHITE), (WIDTH - 120, 10))

        move_ghosts(screen)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    move_pacman("UP", screen)
                elif event.key == pygame.K_DOWN:
                    move_pacman("DOWN", screen)
                elif event.key == pygame.K_LEFT:
                    move_pacman("LEFT", screen)
                elif event.key == pygame.K_RIGHT:
                    move_pacman("RIGHT", screen)

        clock.tick(5)


if __name__ == "__main__":
    main()
