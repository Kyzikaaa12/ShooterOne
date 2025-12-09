"""
Particle Effects System
"""
import pygame
import random
import math


class Particle:
    """A single particle for effects"""

    def __init__(self, x, y, vx, vy, color, size, lifetime):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.size = size
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.gravity = 200  # pixels per second squared

    def update(self, dt):
        """Update particle physics"""
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt  # Apply gravity
        self.lifetime -= dt
        return self.lifetime > 0

    def draw(self, surface):
        """Draw the particle with fade out"""
        alpha_factor = self.lifetime / self.max_lifetime
        size = max(1, int(self.size * alpha_factor))
        color = tuple(int(c * alpha_factor) for c in self.color)
        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), size)


class ParticleSystem:
    """Manages all particle effects"""

    def __init__(self):
        self.particles = []

    def create_explosion(self, x, y, color=(255, 100, 0), count=20):
        """Create an explosion effect"""
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(50, 200)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            size = random.randint(2, 5)
            lifetime = random.uniform(0.3, 0.8)

            particle = Particle(x, y, vx, vy, color, size, lifetime)
            self.particles.append(particle)

    def create_blood_splatter(self, x, y):
        """Create blood splatter effect"""
        blood_colors = [(150, 0, 0), (180, 0, 0), (120, 0, 0)]
        for _ in range(15):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(30, 150)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            color = random.choice(blood_colors)
            size = random.randint(2, 6)
            lifetime = random.uniform(0.5, 1.0)

            particle = Particle(x, y, vx, vy, color, size, lifetime)
            self.particles.append(particle)

    def create_bullet_impact(self, x, y):
        """Create bullet impact effect"""
        for _ in range(8):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(40, 120)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed
            color = (255, 255, 100)
            size = random.randint(1, 3)
            lifetime = random.uniform(0.2, 0.5)

            particle = Particle(x, y, vx, vy, color, size, lifetime)
            self.particles.append(particle)

    def create_coin_effect(self, x, y):
        """Create coin pickup effect"""
        for _ in range(10):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(30, 100)
            vx = math.cos(angle) * speed
            vy = math.sin(angle) * speed - 100  # Shoot upward
            color = (255, 215, 0)
            size = random.randint(2, 4)
            lifetime = random.uniform(0.4, 0.7)

            particle = Particle(x, y, vx, vy, color, size, lifetime)
            self.particles.append(particle)

    def create_muzzle_flash(self, x, y, angle):
        """Create muzzle flash effect"""
        for _ in range(5):
            spread = 0.3
            particle_angle = angle + random.uniform(-spread, spread)
            speed = random.uniform(100, 200)
            vx = math.cos(particle_angle) * speed
            vy = math.sin(particle_angle) * speed
            color = (255, 255, 200)
            size = random.randint(2, 4)
            lifetime = random.uniform(0.1, 0.3)

            particle = Particle(x, y, vx, vy, color, size, lifetime)
            self.particles.append(particle)

    def update(self, dt):
        """Update all particles"""
        self.particles = [p for p in self.particles if p.update(dt)]

    def draw(self, surface):
        """Draw all particles"""
        for particle in self.particles:
            particle.draw(surface)

    def clear(self):
        """Clear all particles"""
        self.particles.clear()
