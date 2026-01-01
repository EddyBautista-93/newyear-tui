#!/usr/bin/env python3
"""
New Year's Terminal Animation - 2025 to 2026
Shows an animated transition with fireworks
"""

import time
import random
import os
import sys

def clear_screen():
    """Clear the terminal screen"""
    os.system('clear' if os.name != 'nt' else 'cls')

def move_cursor(x, y):
    """Move cursor to position (x, y)"""
    print(f"\033[{y};{x}H", end='')

def set_color(color_code):
    """Set text color"""
    print(f"\033[{color_code}m", end='')

def reset_color():
    """Reset to default color"""
    print("\033[0m", end='')

class Firework:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.particles = []
        self.stage = 0
        self.max_stage = 15

    def explode(self):
        """Create explosion particles"""
        for _ in range(30):
            angle = random.uniform(0, 360)
            speed = random.uniform(0.5, 2.0)
            self.particles.append({
                'x': self.x,
                'y': self.y,
                'dx': speed * (1 if random.random() > 0.5 else -1),
                'dy': speed * (1 if random.random() > 0.5 else -1),
                'char': random.choice(['*', '+', '.', 'o', '*'])
            })

    def update(self):
        """Update firework state"""
        if self.stage == 0:
            self.explode()

        for particle in self.particles:
            particle['x'] += particle['dx']
            particle['y'] += particle['dy']
            particle['dy'] += 0.1  # Gravity

        self.stage += 1
        return self.stage < self.max_stage

    def draw(self):
        """Draw firework particles"""
        set_color(self.color)
        for particle in self.particles:
            x, y = int(particle['x']), int(particle['y'])
            if 0 < x < 80 and 0 < y < 24:
                move_cursor(x, y)
                print(particle['char'], end='')
        reset_color()

def draw_large_number(num_str, start_x, start_y, color):
    """Draw large ASCII numbers"""
    digits = {
        '0': [
            " ███ ",
            "█   █",
            "█   █",
            "█   █",
            " ███ "
        ],
        '1': [
            "  █  ",
            " ██  ",
            "  █  ",
            "  █  ",
            "█████"
        ],
        '2': [
            " ███ ",
            "█   █",
            "  ██ ",
            " █   ",
            "█████"
        ],
        '5': [
            "█████",
            "█    ",
            "████ ",
            "    █",
            "████ "
        ],
        '6': [
            " ███ ",
            "█    ",
            "████ ",
            "█   █",
            " ███ "
        ]
    }

    set_color(color)
    x = start_x
    for char in num_str:
        if char in digits:
            for i, line in enumerate(digits[char]):
                move_cursor(x, start_y + i)
                print(line, end='')
            x += 6
    reset_color()

def countdown_animation():
    """Show countdown from 3 to 1"""
    for count in [3, 2, 1]:
        clear_screen()
        move_cursor(35, 10)
        set_color(93)  # Bright yellow
        print(f"  {count}  ", end='')
        reset_color()
        sys.stdout.flush()
        time.sleep(1)

def year_transition():
    """Animate transition from 2025 to 2026"""
    clear_screen()

    # Show 2025 fading out
    for fade in range(5):
        clear_screen()
        if fade % 2 == 0:
            draw_large_number("2025", 28, 10, 90)  # Dark gray
        sys.stdout.flush()
        time.sleep(0.2)

    clear_screen()

    # Show 2026 appearing
    for _ in range(3):
        clear_screen()
        draw_large_number("2026", 28, 10, 92)  # Bright green
        sys.stdout.flush()
        time.sleep(0.3)
        clear_screen()
        time.sleep(0.1)

    # Final reveal
    clear_screen()
    draw_large_number("2026", 28, 10, 92)
    sys.stdout.flush()
    time.sleep(0.5)

def fireworks_show():
    """Display fireworks animation"""
    fireworks = []
    colors = [91, 92, 93, 94, 95, 96]  # Red, Green, Yellow, Blue, Magenta, Cyan

    # Show "HAPPY NEW YEAR!" message
    move_cursor(28, 18)
    set_color(93)
    print("HAPPY NEW YEAR!", end='')
    reset_color()
    sys.stdout.flush()

    # Launch fireworks
    for frame in range(100):
        # Randomly spawn new fireworks
        if random.random() > 0.7:
            x = random.randint(10, 70)
            y = random.randint(5, 15)
            color = random.choice(colors)
            fireworks.append(Firework(x, y, color))

        # Update and draw existing fireworks
        fireworks = [fw for fw in fireworks if fw.update()]

        for fw in fireworks:
            fw.draw()

        # Keep the year visible
        draw_large_number("2026", 28, 10, 92)
        move_cursor(28, 18)
        set_color(93)
        print("HAPPY NEW YEAR!", end='')
        reset_color()

        sys.stdout.flush()
        time.sleep(0.1)

        if frame % 10 != 9:  # Don't clear on every 10th frame for sparkle effect
            clear_screen()

def main():
    """Main animation sequence"""
    try:
        # Hide cursor
        print("\033[?25l", end='')

        # Countdown
        countdown_animation()

        # Year transition
        year_transition()

        # Fireworks
        fireworks_show()

        # Final screen
        clear_screen()
        draw_large_number("2026", 28, 10, 92)
        move_cursor(28, 18)
        set_color(93)
        print("HAPPY NEW YEAR!", end='')
        reset_color()
        move_cursor(1, 23)

    finally:
        # Show cursor again
        print("\033[?25h", end='')
        reset_color()
        print()

if __name__ == "__main__":
    main()
