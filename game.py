"""
Main Game Logic for Top-Down Zombie Shooter
"""
import pygame
import math
import random


class Player:
    """Player character that can move and shoot"""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 20
        self.speed = 300  # pixels per second
        self.color = (0, 200, 50)
        self.health = 100
        self.max_health = 100

    def update(self, dt, keys, width, height):
        """Update player position based on input"""
        # Movement with WASD
        dx = 0
        dy = 0

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= 1
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += 1
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= 1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += 1

        # Normalize diagonal movement
        if dx != 0 and dy != 0:
            dx *= 0.707
            dy *= 0.707

        # Update position
        self.x += dx * self.speed * dt
        self.y += dy * self.speed * dt

        # Keep player on screen
        self.x = max(self.size, min(width - self.size, self.x))
        self.y = max(self.size, min(height - self.size, self.y))

    def draw(self, surface):
        """Draw the player"""
        # Draw health bar
        bar_width = 40
        bar_height = 5
        bar_x = self.x - bar_width // 2
        bar_y = self.y - self.size - 10

        # Background
        pygame.draw.rect(surface, (100, 0, 0), (bar_x, bar_y, bar_width, bar_height))
        # Health
        health_width = int(bar_width * (self.health / self.max_health))
        pygame.draw.rect(surface, (0, 255, 0), (bar_x, bar_y, health_width, bar_height))

        # Draw player body
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)
        # Draw outline
        pygame.draw.circle(surface, (255, 255, 255), (int(self.x), int(self.y)), self.size, 2)

    def get_pos(self):
        """Get player position"""
        return (self.x, self.y)


class Zombie:
    """Basic zombie enemy"""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 18
        self.speed = 100  # pixels per second
        self.color = (100, 200, 100)
        self.health = 30

    def update(self, dt, target_pos):
        """Move towards the target (player)"""
        dx = target_pos[0] - self.x
        dy = target_pos[1] - self.y
        dist = math.sqrt(dx * dx + dy * dy)

        if dist > 0:
            # Normalize and move
            dx /= dist
            dy /= dist
            self.x += dx * self.speed * dt
            self.y += dy * self.speed * dt

    def draw(self, surface):
        """Draw the zombie"""
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)
        # Draw eyes
        eye_offset = 6
        pygame.draw.circle(surface, (255, 0, 0), (int(self.x - eye_offset), int(self.y - 5)), 3)
        pygame.draw.circle(surface, (255, 0, 0), (int(self.x + eye_offset), int(self.y - 5)), 3)

    def get_pos(self):
        """Get zombie position"""
        return (self.x, self.y)


class Bullet:
    """Bullet projectile"""

    def __init__(self, x, y, target_x, target_y):
        self.x = x
        self.y = y
        self.speed = 500
        self.size = 5
        self.color = (255, 255, 0)

        # Calculate direction
        dx = target_x - x
        dy = target_y - y
        dist = math.sqrt(dx * dx + dy * dy)

        if dist > 0:
            self.vx = (dx / dist) * self.speed
            self.vy = (dy / dist) * self.speed
        else:
            self.vx = 0
            self.vy = 0

    def update(self, dt):
        """Update bullet position"""
        self.x += self.vx * dt
        self.y += self.vy * dt

    def draw(self, surface):
        """Draw the bullet"""
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)

    def is_off_screen(self, width, height):
        """Check if bullet is off screen"""
        return self.x < 0 or self.x > width or self.y < 0 or self.y > height


class Game:
    """Main game logic and rendering"""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.player = Player(width // 2, height // 2)
        self.zombies = []
        self.bullets = []

        # Game stats
        self.score = 0
        self.wave = 1
        self.zombie_spawn_timer = 0
        self.zombie_spawn_interval = 2.0  # seconds

        # UI fonts
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)

        # Background
        self.bg_color = (30, 40, 30)

    def reset(self):
        """Reset the game state"""
        self.player = Player(self.width // 2, self.height // 2)
        self.zombies = []
        self.bullets = []
        self.score = 0
        self.wave = 1
        self.zombie_spawn_timer = 0

    def spawn_zombie(self):
        """Spawn a zombie at a random edge position"""
        edge = random.randint(0, 3)

        if edge == 0:  # Top
            x = random.randint(0, self.width)
            y = -20
        elif edge == 1:  # Right
            x = self.width + 20
            y = random.randint(0, self.height)
        elif edge == 2:  # Bottom
            x = random.randint(0, self.width)
            y = self.height + 20
        else:  # Left
            x = -20
            y = random.randint(0, self.height)

        self.zombies.append(Zombie(x, y))

    def update(self, events, dt):
        """Update game state"""
        keys = pygame.key.get_pressed()

        # Handle events
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "MENU"

            # Shooting with mouse
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_x, mouse_y = pygame.mouse.get_pos()
                player_pos = self.player.get_pos()
                self.bullets.append(Bullet(player_pos[0], player_pos[1], mouse_x, mouse_y))

        # Update player
        self.player.update(dt, keys, self.width, self.height)

        # Update zombies
        player_pos = self.player.get_pos()
        for zombie in self.zombies:
            zombie.update(dt, player_pos)

        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update(dt)
            if bullet.is_off_screen(self.width, self.height):
                self.bullets.remove(bullet)

        # Check bullet-zombie collisions
        for bullet in self.bullets[:]:
            for zombie in self.zombies[:]:
                dx = bullet.x - zombie.x
                dy = bullet.y - zombie.y
                dist = math.sqrt(dx * dx + dy * dy)

                if dist < bullet.size + zombie.size:
                    zombie.health -= 10
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)

                    if zombie.health <= 0:
                        if zombie in self.zombies:
                            self.zombies.remove(zombie)
                        self.score += 10
                    break

        # Check player-zombie collisions
        for zombie in self.zombies:
            dx = self.player.x - zombie.x
            dy = self.player.y - zombie.y
            dist = math.sqrt(dx * dx + dy * dy)

            if dist < self.player.size + zombie.size:
                self.player.health -= 10 * dt  # Damage over time

        # Spawn zombies
        self.zombie_spawn_timer += dt
        if self.zombie_spawn_timer >= self.zombie_spawn_interval:
            self.zombie_spawn_timer = 0
            self.spawn_zombie()

        # Check game over
        if self.player.health <= 0:
            return "MENU"

        return None

    def draw(self, surface):
        """Draw the game"""
        # Background
        surface.fill(self.bg_color)

        # Draw grid
        grid_color = (40, 50, 40)
        for x in range(0, self.width, 50):
            pygame.draw.line(surface, grid_color, (x, 0), (x, self.height))
        for y in range(0, self.height, 50):
            pygame.draw.line(surface, grid_color, (0, y), (self.width, y))

        # Draw game objects
        self.player.draw(surface)

        for zombie in self.zombies:
            zombie.draw(surface)

        for bullet in self.bullets:
            bullet.draw(surface)

        # Draw UI
        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        surface.blit(score_text, (10, 10))

        wave_text = self.font.render(f"Wave: {self.wave}", True, (255, 255, 255))
        surface.blit(wave_text, (10, 50))

        zombie_count_text = self.font.render(f"Zombies: {len(self.zombies)}", True, (255, 255, 255))
        surface.blit(zombie_count_text, (10, 90))

        # Draw crosshair at mouse position
        mouse_x, mouse_y = pygame.mouse.get_pos()
        pygame.draw.circle(surface, (255, 0, 0), (mouse_x, mouse_y), 10, 2)
        pygame.draw.line(surface, (255, 0, 0), (mouse_x - 15, mouse_y), (mouse_x - 5, mouse_y), 2)
        pygame.draw.line(surface, (255, 0, 0), (mouse_x + 5, mouse_y), (mouse_x + 15, mouse_y), 2)
        pygame.draw.line(surface, (255, 0, 0), (mouse_x, mouse_y - 15), (mouse_x, mouse_y - 5), 2)
        pygame.draw.line(surface, (255, 0, 0), (mouse_x, mouse_y + 5), (mouse_x, mouse_y + 15), 2)
