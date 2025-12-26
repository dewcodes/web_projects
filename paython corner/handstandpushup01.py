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

def draw_handstand_pushup(surface, x, y_offset, scale=120):
    """
    Stick figure handstand pushup animation (arms bend + head moves to floor).
    """

    # Animation cycle
    t = pygame.time.get_ticks() * 0.005
    motion = (math.sin(t) + 1) / 2  # oscillates 0 → 1

    # Head position moves closer to ground at bottom
    y_move = motion * 40  

    # Arm bend (0 straight, max at bottom)
    arm_angle = motion * (math.pi / 4)  

    # Key body joints
    head = (x, y_offset + y_move)
    shoulder = (x, y_offset - scale * 0.3 + y_move)
    hip = (x, y_offset - scale * 0.9 + y_move)

    # Arms (shoulder → elbow → hand)
    arm_len = scale * 0.5
    left_elbow = (shoulder[0] - arm_len * math.sin(arm_angle / 2),
                  shoulder[1] + arm_len * math.cos(arm_angle / 2))
    right_elbow = (shoulder[0] + arm_len * math.sin(arm_angle / 2),
                   shoulder[1] + arm_len * math.cos(arm_angle / 2))

    left_hand = (left_elbow[0], left_elbow[1] + scale * 0.3)
    right_hand = (right_elbow[0], right_elbow[1] + scale * 0.3)

    # Legs straight up from hip
    left_foot = (x - scale * 0.3, hip[1] - scale * 1.2)
    right_foot = (x + scale * 0.3, hip[1] - scale * 1.2)

    # Draw stick figure (black lines only)
    pygame.draw.circle(surface, BLACK, head, int(scale * 0.15), 2)       # Head
    pygame.draw.line(surface, BLACK, shoulder, hip, 3)                   # Body
    pygame.draw.line(surface, BLACK, shoulder, left_elbow, 3)            # Left upper arm
    pygame.draw.line(surface, BLACK, left_elbow, left_hand, 3)           # Left forearm
    pygame.draw.line(surface, BLACK, shoulder, right_elbow, 3)           # Right upper arm
    pygame.draw.line(surface, BLACK, right_elbow, right_hand, 3)         # Right forearm
    pygame.draw.line(surface, BLACK, hip, left_foot, 3)                  # Left leg
    pygame.draw.line(surface, BLACK, hip, right_foot, 3)                 # Right leg

    # Ground line
    pygame.draw.line(surface, BLACK, (0, y_offset + scale * 0.6), (WIDTH, y_offset + scale * 0.6), 2)

# Main loop
def main():
    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw figure at center
        draw_handstand_pushup(screen, WIDTH // 2, 400)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
