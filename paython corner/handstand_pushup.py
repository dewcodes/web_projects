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

def draw_handstand_pushup(surface, x, y_offset, scale=100):
    """
    Draw a stick figure doing handstand pushups with bending arms.
    """

    # Animation time
    t = pygame.time.get_ticks() * 0.005
    pushup_motion = math.sin(t)  # oscillates between -1 and 1

    # Vertical movement
    y_move = pushup_motion * 25  

    # Arm bend angle (0 = straight, positive = bend)
    arm_angle = (pushup_motion + 1) * math.pi / 6  # ranges 0 → 60 degrees

    # Key body points
    head = (x, y_offset + y_move)
    shoulder = (x, y_offset + scale * 0.4 + y_move)
    hip = (x, y_offset + scale * 1.0 + y_move)

    # Arms bending from shoulder
    arm_len = scale * 0.7
    left_elbow = (shoulder[0] - arm_len * math.sin(arm_angle/2),
                  shoulder[1] + arm_len * math.cos(arm_angle/2))
    right_elbow = (shoulder[0] + arm_len * math.sin(arm_angle/2),
                   shoulder[1] + arm_len * math.cos(arm_angle/2))

    left_hand = (left_elbow[0], left_elbow[1] + scale * 0.5)
    right_hand = (right_elbow[0], right_elbow[1] + scale * 0.5)

    # Legs straight up
    left_foot = (x - scale * 0.3, hip[1] + scale * 1.0)
    right_foot = (x + scale * 0.3, hip[1] + scale * 1.0)

    # Draw stick figure
    pygame.draw.circle(surface, BLACK, head, int(scale * 0.25), 2)      # Head
    pygame.draw.line(surface, BLACK, shoulder, hip, 3)                  # Body
    pygame.draw.line(surface, BLACK, shoulder, left_elbow, 3)           # Left upper arm
    pygame.draw.line(surface, BLACK, left_elbow, left_hand, 3)          # Left forearm
    pygame.draw.line(surface, BLACK, shoulder, right_elbow, 3)          # Right upper arm
    pygame.draw.line(surface, BLACK, right_elbow, right_hand, 3)        # Right forearm
    pygame.draw.line(surface, BLACK, hip, left_foot, 3)                 # Left leg
    pygame.draw.line(surface, BLACK, hip, right_foot, 3)                # Right leg

# Main loop
def main():
    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw figure
        draw_handstand_pushup(screen, WIDTH // 2, 100)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
