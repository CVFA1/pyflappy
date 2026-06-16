import pygame
import sys
import random

pygame.init()

WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PyFlappy")

SKY_BLUE = (135, 206, 235)
PIPE_GREEN = (34, 139, 34)
BIRD_YELLOW = (255, 215, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

FPS = 60
clock = pygame.time.Clock()
font = pygame.font.SysFont('arial', 36, bold=True)

def draw_bird(x, y):
    pygame.draw.circle(screen, BIRD_YELLOW, (int(x), int(y)), 15)
    pygame.draw.circle(screen, BLACK, (int(x) + 5, int(y) - 5), 3)

def draw_pipes(pipes):
    for pipe in pipes:
        pygame.draw.rect(screen, PIPE_GREEN, (pipe['x'], 0, pipe['width'], pipe['top']))
        pygame.draw.rect(screen, PIPE_GREEN, (pipe['x'], pipe['top'] + pipe['gap'], pipe['width'], HEIGHT))

def check_collision(bird_y, pipes):
    if bird_y - 15 <= 0 or bird_y + 15 >= HEIGHT:
        return True
    
    for pipe in pipes:
        if 50 + 15 > pipe['x'] and 50 - 15 < pipe['x'] + pipe['width']:
            if bird_y - 15 < pipe['top'] or bird_y + 15 > pipe['top'] + pipe['gap']:
                return True
    return False

def reset_game():
    return {
        'bird_y': HEIGHT // 2,
        'velocity': 0,
        'pipes': [],
        'score': 0,
        'spawn_timer': 0,
        'game_over': False
    }

def main():
    state = reset_game()
    GRAVITY = 0.5
    JUMP = -8
    PIPE_SPEED = 3
    PIPE_WIDTH = 50
    PIPE_GAP = 150
    SPAWN_INTERVAL = 100

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if state['game_over']:
                        state = reset_game()
                    else:
                        state['velocity'] = JUMP

        if not state['game_over']:
            state['velocity'] += GRAVITY
            state['bird_y'] += state['velocity']

            state['spawn_timer'] += 1
            if state['spawn_timer'] >= SPAWN_INTERVAL:
                top_height = random.randint(50, HEIGHT - PIPE_GAP - 50)
                state['pipes'].append({
                    'x': WIDTH,
                    'top': top_height,
                    'width': PIPE_WIDTH,
                    'gap': PIPE_GAP,
                    'passed': False
                })
                state['spawn_timer'] = 0
            for pipe in state['pipes']:
                pipe['x'] -= PIPE_SPEED
                
                if not pipe['passed'] and pipe['x'] + pipe['width'] < 50:
                    state['score'] += 1
                    pipe['passed'] = True

            state['pipes'] = [pipe for pipe in state['pipes'] if pipe['x'] + pipe['width'] > 0]
            if check_collision(state['bird_y'], state['pipes']):
                state['game_over'] = True

        screen.fill(SKY_BLUE)
        
        draw_pipes(state['pipes'])
        draw_bird(50, state['bird_y'])

        score_text = font.render(str(state['score']), True, WHITE)
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 50))

        if state['game_over']:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 128))
            screen.blit(overlay, (0, 0))
            
            game_over_text = font.render("GAME OVER", True, WHITE)
            restart_text = font.render("Press SPACE", True, WHITE)
            
            screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 40))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 10))

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()