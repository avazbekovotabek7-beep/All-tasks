import os
os.system("cls")

import math
import os
import random
import time

W, H = 70, 22
COLORS = [31, 32, 33, 34, 35, 36]

class Particle:
    def __init__(self, x, y, color):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(0.3, 1.2)
        self.x, self.y = x, y
        self.vx = math.cos(angle) * speed * 2
        self.vy = math.sin(angle) * speed
        self.life = random.randint(8, 18)
        self.color = color

    def move(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.08      # tortishish kuchi
        self.life -= 1

def explode():
    x = random.randint(12, W - 12)
    y = random.randint(4, H // 2)
    color = random.choice(COLORS)
    return [Particle(x, y, color) for _ in range(40)]

def draw(particles):
    screen = [[" "] * W for _ in range(H)]
    for p in particles:
        x, y = int(p.x), int(p.y)
        if 0 <= x < W and 0 <= y < H:
            char = "*" if p.life > 6 else "."
            screen[y][x] = f"\033[{p.color}m{char}\033[0m"
    print("\033[H" + "\n".join("".join(row) for row in screen))
    print("🎉 YANGI YIL MUBORAK - 2027! 🎉".center(W))

def main():
    os.system("cls" if os.name == "nt" else "clear")
    particles = []
    try:
        while True:
            if random.random() < 0.12:
                particles += explode()
            for p in particles:
                p.move()
            particles = [p for p in particles if p.life > 0]
            draw(particles)
            time.sleep(0.07)
    except KeyboardInterrupt:
        print("\nXayr! 👋")

main()