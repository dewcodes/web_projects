import pygame
import math
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Handstand Pushup - Stick Figure")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

clock = pygame.time.Clock()

def draw_handstand_pushup(surface, x, y_base, scale=150):
    """
    Realistic stick figure handstand pushup animation.
    """

    # Animation time
    t = pygame.time.get_ticks() * 0.004
    motion = (math.sin(t) + 1) / 2  # 0 → 1

    # Head moves from shoulder height down to floor
    head_y = y_base + motion * 50  

    # Shoulder and hips stay almost fixed, just shift slightly with motion
    shoulder_y = y_base - scale * 0.2 + motion * 10
    hip_y = y_base - scale * 0.8 + motion * 10

    # Main points
    head = (x, head_y)
    shoulder = (x, shoulder_y)
    hip = (x, hip_y)

    # Arm geometry (arms bend at bottom, straight at top)
    arm_len = scale * 0.6
    bend_angle = motion * (math.pi / 4)  # 0° (straight) → 45° (bent)

    # Left arm
    left_elbow = (shoulder[0] - arm_len * 0.4 * math.sin(bend_angle),
                  shoulder[1] + arm_len * 0.4 * math.cos(bend_angle))
    left_hand = (left_elbow[0], y_base + 60)  # hands on ground

    # Right arm
    right_elbow = (shoulder[0] + arm_len * 0.4 * math.sin(bend_angle),
                   shoulder[1] + arm_len * 0.4 * math.cos(bend_angle))
    right_hand = (right_elbow[0], y_base + 60)

    # Legs straight up
    left_foot = (x - scale * 0.2, hip[1] - scale * 1.1)
    right_foot = (x + scale * 0.2, hip[1] - scale * 1.1)

    # Draw stick figure
    pygame.draw.circle(surface, BLACK, head, int(scale * 0.15), 2)      # Head
    pygame.draw.line(surface, BLACK, shoulder, hip, 3)                  # Body
    pygame.draw.line(surface, BLACK, shoulder, left_elbow, 3)           # Left upper arm
    pygame.draw.line(surface, BLACK, left_elbow, left_hand, 3)          # Left forearm
    pygame.draw.line(surface, BLACK, shoulder, right_elbow, 3)          # Right upper arm
    pygame.draw.line(surface, BLACK, right_elbow, right_hand, 3)        # Right forearm
    pygame.draw.line(surface, BLACK, hip, left_foot, 3)                 # Left leg
    pygame.draw.line(surface, BLACK, hip, right_foot, 3)                # Right leg

    # Ground line
    pygame.draw.line(surface, BLACK, (0, y_base + 60), (WIDTH, y_base + 60), 2)


def main():
    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw one stickman centered
        draw_handstand_pushup(screen, WIDTH // 2, 400)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
