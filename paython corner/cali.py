"""
Handstand pushup animation (single-file) for running in VSCode.

Requirements:
    pip install pygame

Save as handstand_pushup.py and run with:
    python handstand_pushup.py

Controls:
    Space  - pause / resume
    Up     - increase speed
    Down   - decrease speed
    R      - reset
    Esc/Q  - quit

This draws a simplified human as: hands (fixed), arms (upper+forearm), torso+legs (single rigid segment), and head.
The torso+legs pivot around the shoulder joint to simulate lowering & pressing up in a handstand pushup.
"""

import math
import sys
import pygame

# ---------- Config ----------
WIDTH, HEIGHT = 800, 600
FPS = 60
BG = (30, 30, 30)
GROUND_COLOR = (50, 50, 50)
HUMAN_COLOR = (235, 235, 220)

# geometry (in pixels)
HAND_SPREAD = 120  # distance between hands
SHOULDER_Y = HEIGHT - 160  # vertical position of shoulders (where hands contact)
ARM_UPPER = 60
ARM_LOWER = 40
TORSO_LEGS = 220
HEAD_RADIUS = 18

# animation parameters
ANGLE_TOP = -90  # degrees (perfect vertical handstand)
ANGLE_BOTTOM = -30  # degrees (lowered position)
CYCLE_DURATION = 1.6  # seconds for one down+up cycle (default)

# physics-like easing (smooth motion)
import itertools

# ---------- Helper functions ----------

def deg2rad(d):
    return d * math.pi / 180.0


def lerp(a, b, t):
    return a + (b - a) * t


def ease_in_out_sine(t):
    # t in [0,1]
    return 0.5 * (1 - math.cos(math.pi * t))

# ---------- Human model ----------

class HandstandHuman:
    def __init__(self, cx, shoulder_y):
        # center x between hands
        self.cx = cx
        self.shoulder_y = shoulder_y
        # fixed hand positions
        half = HAND_SPREAD // 2
        self.left_hand = (cx - half, HEIGHT - 40)
        self.right_hand = (cx + half, HEIGHT - 40)
        # shoulder positions are a little above hands (simulate wrists)
        self.left_shoulder = (self.left_hand[0], shoulder_y)
        self.right_shoulder = (self.right_hand[0], shoulder_y)
        # initial animation state
        self.angle = ANGLE_TOP
        self.progress = 0.0  # 0..1 across half-cycle (down or up)
        self.direction = 1  # 1 = lowering (top->bottom), -1 = rising (bottom->top)

    def update(self, t_normalized):
        """t_normalized: progress through full cycle [0,1). We'll map to angle using sine easing"""
        # We'll make a full cycle: 0..1 maps to top -> bottom -> top
        # Map t into a triangle wave 0->1->0
        if t_normalized < 0.5:
            phase = t_normalized * 2.0  # 0->1 lowering
        else:
            phase = 2.0 - t_normalized * 2.0  # 1->0 rising
        eased = ease_in_out_sine(phase)
        self.angle = lerp(ANGLE_TOP, ANGLE_BOTTOM, eased)

    def draw(self, surf):
        # draw hands (small circles)
        pygame.draw.circle(surf, HUMAN_COLOR, (int(self.left_hand[0]), int(self.left_hand[1])), 8)
        pygame.draw.circle(surf, HUMAN_COLOR, (int(self.right_hand[0]), int(self.right_hand[1])), 8)

        # draw arms: shoulder to hand via two segments (upper arm vertical-ish + forearm)
        # left arm
        lsx, lsy = self.left_shoulder
        lhx, lhy = self.left_hand
        # simple elbow point: a weighted point between shoulder and hand, offset to look natural
        l_elbow = (lsx, lerp(lsy, lhy, 0.45))
        pygame.draw.line(surf, HUMAN_COLOR, (lsx, lsy), l_elbow, 6)
        pygame.draw.line(surf, HUMAN_COLOR, l_elbow, (lhx, lhy), 6)

        # right arm
        rsx, rsy = self.right_shoulder
        rhx, rhy = self.right_hand
        r_elbow = (rsx, lerp(rsy, rhy, 0.45))
        pygame.draw.line(surf, HUMAN_COLOR, (rsx, rsy), r_elbow, 6)
        pygame.draw.line(surf, HUMAN_COLOR, r_elbow, (rhx, rhy), 6)

        # torso+legs: a single long segment pivoting at midpoint between shoulders
        mid_shoulder_x = (lsx + rsx) / 2.0
        mid_shoulder_y = (lsy + rsy) / 2.0

        angle_rad = deg2rad(self.angle)
        # the body extends 'upward' from the shoulders by TORSO_LEGS when in handstand (angle = -90)
        dx = math.cos(angle_rad) * TORSO_LEGS
        dy = math.sin(angle_rad) * TORSO_LEGS
        # the segment endpoint (head/feet end)
        end_x = mid_shoulder_x + dx
        end_y = mid_shoulder_y + dy

        # draw body line
        pygame.draw.line(surf, HUMAN_COLOR, (mid_shoulder_x, mid_shoulder_y), (end_x, end_y), 8)

        # draw head near end of segment (small circle)
        head_x = end_x + math.cos(angle_rad) * (HEAD_RADIUS + 6)
        head_y = end_y + math.sin(angle_rad) * (HEAD_RADIUS + 6)
        pygame.draw.circle(surf, HUMAN_COLOR, (int(head_x), int(head_y)), HEAD_RADIUS)

        # tiny shadow on the ground
        shadow_w = 140
        shadow_rect = pygame.Rect(mid_shoulder_x - shadow_w / 2, HEIGHT - 28, shadow_w, 12)
        pygame.draw.ellipse(surf, (20, 20, 20), shadow_rect)

# ---------- Main ----------

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Handstand Pushup Animation")
    clock = pygame.time.Clock()

    human = HandstandHuman(WIDTH // 2, SHOULDER_Y)

    running = True
    paused = False
    time_elapsed = 0.0
    cycle_duration = CYCLE_DURATION

    font = pygame.font.SysFont(None, 20)

    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    running = False
                elif event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_UP:
                    cycle_duration = max(0.2, cycle_duration * 0.8)
                elif event.key == pygame.K_DOWN:
                    cycle_duration = cycle_duration * 1.2
                elif event.key == pygame.K_r:
                    time_elapsed = 0.0

        if not paused:
            time_elapsed += dt

        # full cycle t in [0,1)
        t_norm = (time_elapsed % cycle_duration) / cycle_duration
        human.update(t_norm)

        # --- draw ---
        screen.fill(BG)

        # ground
        pygame.draw.rect(screen, GROUND_COLOR, (0, HEIGHT - 50, WIDTH, 50))

        # draw human
        human.draw(screen)

        # HUD
        info = f"Speed: {1.0/cycle_duration:.2f} cycles/sec  |  Press Space to pause  |  Up/Down change speed"
        img = font.render(info, True, (200, 200, 200))
        screen.blit(img, (12, 12))

        # show angle (for debugging/visual)
        angle_text = font.render(f"Angle: {human.angle:.1f}°", True, (200, 200, 200))
        screen.blit(angle_text, (12, 34))

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()
