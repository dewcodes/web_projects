import pygame
import math
import sys

# Initialize
pygame.init()
WIDTH, HEIGHT = 500, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Handstand Pushup Animation (Wall-assisted)")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()

def draw_hspu(surface, x, ground_y, wall_x, scale=200, t=0.0):
    """
    Draw a wall-assisted handstand push-up animation:
    - Body and legs against wall
    - Arms bend properly
    - Head touches ground in bottom position
    - Smooth motion up/down
    """

    # Normalize motion between 0 (top) and 1 (bottom)
    # Use sine or smooth function
    motion = (math.sin(t) + 1) / 2  # 0 → 1 → 0 cycle

    # Body against wall: feet & legs fixed at wall_x
    # The wall is vertical at x = wall_x

    # Key points:
    # Head position: moves between slightly above ground → ground
    head_radius = scale * 0.12
    head_y_top = ground_y - scale - 20
    head_y_bottom = ground_y - head_radius
    head_y = head_y_top + (head_y_bottom - head_y_top) * motion

    # Shoulder and hip stays in line with body plank
    # Build line from feet to hip to shoulder to head
    feet_y = ground_y - scale - 80  # high up
    feet = (wall_x, feet_y)  
    hip = (wall_x, feet_y + scale * 0.8)  
    shoulder = (wall_x, hip[1] + (head_y - hip[1]) * 0.4)  

    head = (wall_x, head_y)

    # Arms: shoulder → elbow → hands
    arm_upper = scale * 0.5
    arm_lower = scale * 0.5

    # Arm bend: from straight (top) to bent (bottom)
    max_bend_angle = math.pi * 0.6  # ~108 degrees total at elbows
    bend = motion * max_bend_angle

    # Left arm
    left_elbow = (shoulder[0] - arm_upper * math.sin(bend),
                  shoulder[1] + arm_upper * math.cos(bend))
    left_hand = (left_elbow[0], ground_y)

    # Right arm
    right_elbow = (shoulder[0] + arm_upper * math.sin(bend),
                   shoulder[1] + arm_upper * math.cos(bend))
    right_hand = (right_elbow[0], ground_y)

    # Draw wall
    pygame.draw.line(surface, BLACK, (wall_x + 30, 0), (wall_x + 30, HEIGHT), 3)

    # Draw ground
    pygame.draw.line(surface, BLACK, (0, ground_y), (WIDTH, ground_y), 3)

    # Draw legs (plank against wall)
    pygame.draw.line(surface, BLACK, feet, hip, 3)
    pygame.draw.line(surface, BLACK, hip, shoulder, 3)

    # Head
    pygame.draw.circle(surface, BLACK, (int(head[0]), int(head[1])), int(head_radius), 2)

    # Arms
    pygame.draw.line(surface, BLACK, shoulder, left_elbow, 3)
    pygame.draw.line(surface, BLACK, left_elbow, left_hand, 3)
    pygame.draw.line(surface, BLACK, shoulder, right_elbow, 3)
    pygame.draw.line(surface, BLACK, right_elbow, right_hand, 3)

def main():
    running = True
    t = 0.0
    dt = 0.03  # speed of motion

    # parameters
    wall_x = WIDTH // 2 + 50

    while running:
        screen.fill(WHITE)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_hspu(screen, x=wall_x, ground_y=600, wall_x=wall_x, scale=180, t=t)

        pygame.display.flip()
        clock.tick(60)
        t += dt

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
