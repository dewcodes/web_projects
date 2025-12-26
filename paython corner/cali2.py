import pygame
import math
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Handstand Pushup Animation")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

clock = pygame.time.Clock()

def draw_stick_figure(surface, x, y_offset, scale=80):
    """
    Draw a stick figure upside down (handstand) with pushup animation.
    x, y_offset : control horizontal position and vertical offset
    scale : size of the figure
    """

    # Vertical movement for pushup (sinusoidal motion)
    pushup_motion = math.sin(pygame.time.get_ticks() * 0.005) * 30

    # Base positions (upside-down human)
    head = (x, y_offset + pushup_motion)
    shoulder = (x, y_offset + scale * 0.5 + pushup_motion)
    hip = (x, y_offset + scale + pushup_motion)

    left_hand = (x - scale * 0.4, y_offset + scale * 1.5 + pushup_motion)
    right_hand = (x + scale * 0.4, y_offset + scale * 1.5 + pushup_motion)

    left_foot = (x - scale * 0.3, y_offset + scale * 2 + pushup_motion)
    right_foot = (x + scale * 0.3, y_offset + scale * 2 + pushup_motion)

    # Draw head
    pygame.draw.circle(surface, BLACK, head, int(scale * 0.25), 2)

    # Draw body
    pygame.draw.line(surface, BLACK, shoulder, hip, 3)

    # Arms
    pygame.draw.line(surface, BLACK, shoulder, left_hand, 3)
    pygame.draw.line(surface, BLACK, shoulder, right_hand, 3)

    # Legs
    pygame.draw.line(surface, BLACK, hip, left_foot, 3)
    pygame.draw.line(surface, BLACK, hip, right_foot, 3)

# Main loop
def main():
    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw figure in center
        draw_stick_figure(screen, WIDTH // 2, 100)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
