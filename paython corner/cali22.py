import pygame
import math
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Perfect Handstand Pushup - Stick Figure")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

clock = pygame.time.Clock()

def draw_handstand_pushup(surface, x, ground_y, scale=180):
    """
    Stick figure doing a more realistic handstand pushup:
    - Body is straight and stiff
    - Arms bend at elbows
    - Head touches the floor at bottom
    """

    # Animation cycle (0 → 1 → 0)
    t = pygame.time.get_ticks() * 0.004
    motion = (math.sin(t) + 1) / 2  

    # Body keypoints (fixed line from feet → hip → shoulder → head)
    head_clearance = scale * 0.2               # head radius
    push_range = scale * 0.4                   # how much the head lowers
    head_y = ground_y - scale - push_range * motion

    # Body line
    shoulder_y = head_y - scale * 0.3
    hip_y = shoulder_y - scale * 0.6
    foot_y = hip_y - scale * 1.2

    # Horizontal alignment
    head = (x, head_y)
    shoulder = (x, shoulder_y)
    hip = (x, hip_y)
    left_foot = (x - scale * 0.25, foot_y)
    right_foot = (x + scale * 0.25, foot_y)

    # Arms with bending elbows
    arm_len = scale * 0.7
    bend_angle = motion * (math.pi / 3)  # 0° straight → 60° bent

    # Left arm
    left_elbow = (shoulder[0] - arm_len * 0.4 * math.sin(bend_angle),
                  shoulder[1] + arm_len * 0.4 * math.cos(bend_angle))
    left_hand = (left_elbow[0], ground_y)

    # Right arm
    right_elbow = (shoulder[0] + arm_len * 0.4 * math.sin(bend_angle),
                   shoulder[1] + arm_len * 0.4 * math.cos(bend_angle))
    right_hand = (right_elbow[0], ground_y)

    # Draw figure
    pygame.draw.circle(surface, BLACK, head, int(head_clearance), 2)   # Head
    pygame.draw.line(surface, BLACK, shoulder, hip, 3)                 # Torso
    pygame.draw.line(surface, BLACK, hip, left_foot, 3)                # Left leg
    pygame.draw.line(surface, BLACK, hip, right_foot, 3)               # Right leg

    # Arms
    pygame.draw.line(surface, BLACK, shoulder, left_elbow, 3)
    pygame.draw.line(surface, BLACK, left_elbow, left_hand, 3)
    pygame.draw.line(surface, BLACK, shoulder, right_elbow, 3)
    pygame.draw.line(surface, BLACK, right_elbow, right_hand, 3)

    # Ground
    pygame.draw.line(surface, BLACK, (0, ground_y), (WIDTH, ground_y), 2)

def main():
    running = True
    while running:
        screen.fill(WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw figure
        draw_handstand_pushup(screen, WIDTH // 2, 600)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
