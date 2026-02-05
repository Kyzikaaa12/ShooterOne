"""
Enhanced Game Logic for Top-Down Zombie Shooter
With buildings, particles, sounds, upgrades, and more!
"""
import pygame
import math
import random
from map_generator import MapGenerator
from particles import ParticleSystem
from sound_manager import SoundManager
from shop import Shop


class Player:
    """Enhanced player character with upgrades"""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 20
        self.base_speed = 250
        self.speed = self.base_speed
        self.color = (0, 200, 50)
        self.base_max_health = 100
        self.max_health = self.base_max_health
        self.health = self.max_health

        # Shooting stats
        self.bullet_damage = 10
        self.fire_rate = 0.2  # seconds between shots
        self.fire_timer = 0
        self.bullet_speed = 500
        self.piercing_level = 0

        # Money
        self.money = 0

        # Health regen
        self.health_regen = 0

    def apply_upgrades(self, shop):
        """Apply upgrades from the shop"""
        # Damage
        damage_level = shop.get_upgrade_value("damage")
        self.bullet_damage = 10 + (damage_level * 5)

        # Fire rate (lower is better)
        fire_rate_level = shop.get_upgrade_value("fire_rate")
        self.fire_rate = max(0.05, 0.2 - (fire_rate_level * 0.02))

        # Speed
        speed_level = shop.get_upgrade_value("speed")
        self.speed = self.base_speed + (speed_level * 30)

        # Max health
        max_health_level = shop.get_upgrade_value("max_health")
        old_max = self.max_health
        self.max_health = self.base_max_health + (max_health_level * 25)
        # Heal proportionally when max health increases
        if self.max_health > old_max:
            self.health += (self.max_health - old_max)

        # Health regen
        regen_level = shop.get_upgrade_value("health_regen")
        self.health_regen = regen_level * 2  # HP per second

        # Bullet speed
        bullet_speed_level = shop.get_upgrade_value("bullet_speed")
        self.bullet_speed = 500 + (bullet_speed_level * 50)

        # Piercing
        self.piercing_level = shop.get_upgrade_value("piercing")

    def update(self, dt, keys, width, height, buildings):
        """Update player position with collision"""
        # Health regeneration
        if self.health_regen > 0:
            self.health = min(self.max_health, self.health + self.health_regen * dt)

        # Fire rate timer
        self.fire_timer = max(0, self.fire_timer - dt)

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

        # Try to move with collision detection
        new_x = self.x + dx * self.speed * dt
        new_y = self.y + dy * self.speed * dt

        # Check building collisions
        can_move_x = True
        can_move_y = True

        for building in buildings:
            if building.collides_with_point(new_x, self.y, self.size):
                can_move_x = False
            if building.collides_with_point(self.x, new_y, self.size):
                can_move_y = False

        if can_move_x:
            self.x = new_x
        if can_move_y:
            self.y = new_y

        # Keep player on screen
        self.x = max(self.size, min(width - self.size, self.x))
        self.y = max(self.size, min(height - self.size, self.y))

    def can_shoot(self):
        """Check if player can shoot"""
        return self.fire_timer <= 0

    def shoot(self):
        """Mark that player has shot"""
        self.fire_timer = self.fire_rate

    def add_money(self, amount):
        """Add money to player"""
        self.money += amount

    def spend_money(self, amount):
        """Spend money"""
        if self.money >= amount:
            self.money -= amount
            return True
        return False

    def draw(self, surface):
        """Draw the player"""
        # Draw health bar
        bar_width = 50
        bar_height = 6
        bar_x = self.x - bar_width // 2
        bar_y = self.y - self.size - 12

        # Background
        pygame.draw.rect(surface, (60, 0, 0), (bar_x, bar_y, bar_width, bar_height))
        # Health
        health_width = int(bar_width * (self.health / self.max_health))
        health_color = (0, 255, 0) if self.health > 50 else (255, 200, 0) if self.health > 25 else (255, 0, 0)
        pygame.draw.rect(surface, health_color, (bar_x, bar_y, health_width, bar_height))
        pygame.draw.rect(surface, (255, 255, 255), (bar_x, bar_y, bar_width, bar_height), 1)

        # Draw player body with glow
        glow_size = self.size + 4
        glow_color = (0, 150, 30, 100)
        pygame.draw.circle(surface, (0, 100, 30), (int(self.x), int(self.y)), glow_size)
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)
        # Draw outline
        pygame.draw.circle(surface, (255, 255, 255), (int(self.x), int(self.y)), self.size, 2)

        # Draw direction indicator
        mouse_x, mouse_y = pygame.mouse.get_pos()
        dx = mouse_x - self.x
        dy = mouse_y - self.y
        dist = math.sqrt(dx * dx + dy * dy)
        if dist > 0:
            dx /= dist
            dy /= dist
            indicator_x = self.x + dx * (self.size + 5)
            indicator_y = self.y + dy * (self.size + 5)
            pygame.draw.circle(surface, (255, 255, 100), (int(indicator_x), int(indicator_y)), 4)

    def get_pos(self):
        """Get player position"""
        return (self.x, self.y)


class Zombie:
    """Enhanced zombie enemy with better AI"""

    def __init__(self, x, y, zombie_type="normal", wave=1):
        self.x = x
        self.y = y
        self.size = 18
        self.type = zombie_type
        self.wave = wave

        # Stats based on type and wave
        if zombie_type == "fast":
            self.speed = 150 + (wave * 5)
            self.health = 20 + (wave * 2)
            self.max_health = self.health
            self.color = (150, 255, 150)
            self.money_value = 8
        elif zombie_type == "tank":
            self.speed = 60 + (wave * 2)
            self.health = 80 + (wave * 10)
            self.max_health = self.health
            self.color = (80, 150, 80)
            self.size = 24
            self.money_value = 25
        else:  # normal
            self.speed = 100 + (wave * 3)
            self.health = 30 + (wave * 3)
            self.max_health = self.health
            self.color = (100, 200, 100)
            self.money_value = 10

        self.damage = 15

    def update(self, dt, target_pos, buildings):
        """Move towards target with simple obstacle avoidance"""
        dx = target_pos[0] - self.x
        dy = target_pos[1] - self.y
        dist = math.sqrt(dx * dx + dy * dy)

        if dist > 0:
            # Normalize
            dx /= dist
            dy /= dist

            # Try to move
            new_x = self.x + dx * self.speed * dt
            new_y = self.y + dy * self.speed * dt

            # Check building collisions
            blocked = False
            for building in buildings:
                if building.collides_with_point(new_x, new_y, self.size):
                    blocked = True
                    break

            if not blocked:
                self.x = new_x
                self.y = new_y
            else:
                # Try moving around obstacle
                alt_x = self.x - dy * self.speed * dt
                alt_y = self.y + dx * self.speed * dt
                can_move_alt = True
                for building in buildings:
                    if building.collides_with_point(alt_x, alt_y, self.size):
                        can_move_alt = False
                        break
                if can_move_alt:
                    self.x = alt_x
                    self.y = alt_y

    def take_damage(self, damage):
        """Take damage and return True if died"""
        self.health -= damage
        return self.health <= 0

    def draw(self, surface):
        """Draw the zombie with health bar"""
        # Health bar for tanks
        if self.type == "tank":
            bar_width = 40
            bar_height = 4
            bar_x = self.x - bar_width // 2
            bar_y = self.y - self.size - 8
            pygame.draw.rect(surface, (60, 0, 0), (bar_x, bar_y, bar_width, bar_height))
            health_width = int(bar_width * (self.health / self.max_health))
            pygame.draw.rect(surface, (0, 255, 0), (bar_x, bar_y, health_width, bar_height))

        # Draw zombie body
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)

        # Draw eyes
        eye_offset = self.size // 3
        eye_size = 3 if self.type != "tank" else 4
        pygame.draw.circle(surface, (255, 0, 0), (int(self.x - eye_offset), int(self.y - 5)), eye_size)
        pygame.draw.circle(surface, (255, 0, 0), (int(self.x + eye_offset), int(self.y - 5)), eye_size)

        # Draw mouth for tank zombies
        if self.type == "tank":
            pygame.draw.arc(surface, (200, 0, 0), (int(self.x - 8), int(self.y), 16, 10), math.pi, 2 * math.pi, 2)

    def get_pos(self):
        """Get zombie position"""
        return (self.x, self.y)


class Bullet:
    """Enhanced bullet with piercing"""

    def __init__(self, x, y, target_x, target_y, speed=500, damage=10, piercing=0):
        self.x = x
        self.y = y
        self.speed = speed
        self.size = 5
        self.color = (255, 255, 0)
        self.damage = damage
        self.piercing = piercing
        self.hit_zombies = set()  # Track which zombies were already hit

        # Calculate direction
        dx = target_x - x
        dy = target_y - y
        dist = math.sqrt(dx * dx + dy * dy)

        if dist > 0:
            self.vx = (dx / dist) * self.speed
            self.vy = (dy / dist) * self.speed
            self.angle = math.atan2(dy, dx)
        else:
            self.vx = 0
            self.vy = 0
            self.angle = 0

    def update(self, dt):
        """Update bullet position"""
        self.x += self.vx * dt
        self.y += self.vy * dt

    def draw(self, surface):
        """Draw the bullet with trail"""
        # Trail
        trail_length = 10
        trail_x = self.x - math.cos(self.angle) * trail_length
        trail_y = self.y - math.sin(self.angle) * trail_length
        pygame.draw.line(surface, (255, 255, 100), (int(trail_x), int(trail_y)), (int(self.x), int(self.y)), 2)

        # Bullet
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)

    def is_off_screen(self, width, height):
        """Check if bullet is off screen"""
        return self.x < -50 or self.x > width + 50 or self.y < -50 or self.y > height + 50


class Game:
    """Enhanced game with all new features"""

    def __init__(self, width, height, sound_manager=None):
        self.width = width
        self.height = height

        # Systems
        self.sound_manager = sound_manager if sound_manager else SoundManager()
        self.particle_system = ParticleSystem()
        self.map_generator = MapGenerator(width, height)
        self.shop = Shop(width, height)

        # Game objects
        self.player = None
        self.zombies = []
        self.bullets = []
        self.buildings = []

        # Game stats
        self.score = 0
        self.wave = 1
        self.zombies_this_wave = 0
        self.zombies_killed_this_wave = 0
        self.wave_complete = False
        self.wave_timer = 0

        # Spawn settings
        self.min_spawn_interval = 0.5
        self.max_spawn_interval = 2.0
        self.next_spawn_time = random.uniform(self.min_spawn_interval, self.max_spawn_interval)
        self.spawn_timer = 0

        # UI
        self.font = pygame.font.Font(None, 32)
        self.big_font = pygame.font.Font(None, 64)
        self.small_font = pygame.font.Font(None, 24)

        # Background
        self.bg_color = (25, 35, 25)

        # Wave notification
        self.show_wave_notification = False
        self.wave_notification_timer = 0

        # Last hurt time for sound
        self.last_hurt_time = 0

    def reset(self):
        """Reset the game state"""
        # Generate new map
        self.buildings = self.map_generator.generate_city_map(num_buildings=25)

        # Reset player at valid position
        spawn_x, spawn_y = self.map_generator.get_valid_spawn_position()
        self.player = Player(spawn_x, spawn_y)
        self.player.apply_upgrades(self.shop)

        # Clear entities
        self.zombies = []
        self.bullets = []
        self.particle_system.clear()

        # Reset stats (keep money across runs)
        # self.score = 0  # Keep score
        self.wave = 1
        self.zombies_this_wave = 0
        self.zombies_killed_this_wave = 0
        self.wave_complete = False
        self.spawn_timer = 0
        self.wave_timer = 0

        self.start_wave()

    def start_wave(self):
        """Start a new wave"""
        self.wave_complete = False
        self.zombies_killed_this_wave = 0

        # Calculate zombies for this wave
        self.zombies_this_wave = 5 + (self.wave * 3)

        # Show notification
        self.show_wave_notification = True
        self.wave_notification_timer = 3.0

        # Play sound
        self.sound_manager.play_levelup()

    def spawn_zombie(self):
        """Spawn a random zombie"""
        if self.zombies_killed_this_wave >= self.zombies_this_wave:
            return

        # Random edge position
        edge = random.randint(0, 3)
        margin = 50

        if edge == 0:  # Top
            x = random.randint(margin, self.width - margin)
            y = -30
        elif edge == 1:  # Right
            x = self.width + 30
            y = random.randint(margin, self.height - margin)
        elif edge == 2:  # Bottom
            x = random.randint(margin, self.width - margin)
            y = self.height + 30
        else:  # Left
            x = -30
            y = random.randint(margin, self.height - margin)

        # Determine zombie type based on wave
        rand = random.random()
        if self.wave >= 3 and rand < 0.15:
            zombie_type = "tank"
        elif self.wave >= 2 and rand < 0.4:
            zombie_type = "fast"
        else:
            zombie_type = "normal"

        self.zombies.append(Zombie(x, y, zombie_type, self.wave))

    def update(self, events, dt):
        """Update game state"""
        # Update shop if visible
        if self.shop.visible:
            result = self.shop.update(events, self.player.money)
            if result:
                if result == "CLOSE":
                    self.player.apply_upgrades(self.shop)
                elif result[0] == "PURCHASE":
                    _, upgrade_key, cost = result
                    self.player.spend_money(cost)
                    self.player.apply_upgrades(self.shop)
                    self.sound_manager.play_purchase()

            # Draw shop on top
            return None

        keys = pygame.key.get_pressed()

        # Handle events
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "MENU"
                elif event.key == pygame.K_TAB:
                    self.shop.show()

            # Shooting with mouse
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.player.can_shoot():
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    player_pos = self.player.get_pos()

                    # Create bullet with upgrades
                    bullet = Bullet(
                        player_pos[0], player_pos[1],
                        mouse_x, mouse_y,
                        speed=self.player.bullet_speed,
                        damage=self.player.bullet_damage,
                        piercing=self.player.piercing_level
                    )
                    self.bullets.append(bullet)
                    self.player.shoot()

                    # Sound and particle effects
                    self.sound_manager.play_shoot()
                    self.particle_system.create_muzzle_flash(player_pos[0], player_pos[1], bullet.angle)

        # Update player
        self.player.update(dt, keys, self.width, self.height, self.buildings)

        # Update zombies
        player_pos = self.player.get_pos()
        for zombie in self.zombies:
            zombie.update(dt, player_pos, self.buildings)

        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update(dt)
            if bullet.is_off_screen(self.width, self.height):
                self.bullets.remove(bullet)

        # Check bullet-zombie collisions
        bullets_to_remove = set()
        for bullet in self.bullets:
            if bullet in bullets_to_remove:
                continue

            for zombie in self.zombies[:]:
                # Skip if bullet already hit this zombie
                if id(zombie) in bullet.hit_zombies:
                    continue

                dx = bullet.x - zombie.x
                dy = bullet.y - zombie.y
                dist = math.sqrt(dx * dx + dy * dy)

                if dist < bullet.size + zombie.size:
                    # Mark zombie as hit
                    bullet.hit_zombies.add(id(zombie))

                    # Damage zombie
                    if zombie.take_damage(bullet.damage):
                        # Zombie died
                        self.zombies.remove(zombie)
                        self.score += zombie.money_value
                        self.player.add_money(zombie.money_value)
                        self.zombies_killed_this_wave += 1

                        # Effects
                        self.sound_manager.play_zombie_death()
                        self.particle_system.create_blood_splatter(zombie.x, zombie.y)
                        self.particle_system.create_coin_effect(zombie.x, zombie.y)
                    else:
                        # Just hit
                        self.sound_manager.play_hit()
                        self.particle_system.create_bullet_impact(bullet.x, bullet.y)

                    # Remove bullet if no piercing left
                    if bullet.piercing <= 0:
                        bullets_to_remove.add(bullet)
                        break

        # Remove bullets that should be removed
        for bullet in bullets_to_remove:
            if bullet in self.bullets:
                self.bullets.remove(bullet)

        # Check player-zombie collisions
        current_time = pygame.time.get_ticks() / 1000.0
        for zombie in self.zombies:
            dx = self.player.x - zombie.x
            dy = self.player.y - zombie.y
            dist = math.sqrt(dx * dx + dy * dy)

            if dist < self.player.size + zombie.size:
                self.player.health -= zombie.damage * dt

                # Play hurt sound occasionally
                if current_time - self.last_hurt_time > 0.5:
                    self.sound_manager.play_player_hurt()
                    self.last_hurt_time = current_time

        # Spawn zombies randomly
        if self.zombies_killed_this_wave < self.zombies_this_wave:
            self.spawn_timer += dt
            if self.spawn_timer >= self.next_spawn_time:
                self.spawn_zombie()
                self.spawn_timer = 0
                # Randomize next spawn time
                self.next_spawn_time = random.uniform(self.min_spawn_interval, self.max_spawn_interval)

        # Check wave completion
        if self.zombies_killed_this_wave >= self.zombies_this_wave and len(self.zombies) == 0:
            if not self.wave_complete:
                self.wave_complete = True
                self.wave_timer = 5.0  # 5 seconds between waves
                # Bonus money for completing wave
                bonus = 50 + (self.wave * 10)
                self.player.add_money(bonus)
                self.sound_manager.play_levelup()

        # Handle wave transition
        if self.wave_complete:
            self.wave_timer -= dt
            if self.wave_timer <= 0:
                self.wave += 1
                self.start_wave()

        # Update particles
        self.particle_system.update(dt)

        # Update wave notification
        if self.show_wave_notification:
            self.wave_notification_timer -= dt
            if self.wave_notification_timer <= 0:
                self.show_wave_notification = False

        # Check game over
        if self.player.health <= 0:
            return "MENU"

        return None

    def draw(self, surface):
        """Draw the game"""
        # Background
        surface.fill(self.bg_color)

        # Draw grid
        grid_color = (35, 45, 35)
        for x in range(0, self.width, 50):
            pygame.draw.line(surface, grid_color, (x, 0), (x, self.height), 1)
        for y in range(0, self.height, 50):
            pygame.draw.line(surface, grid_color, (0, y), (self.width, y), 1)

        # Draw buildings
        self.map_generator.draw(surface)

        # Draw game objects
        for bullet in self.bullets:
            bullet.draw(surface)

        for zombie in self.zombies:
            zombie.draw(surface)

        self.player.draw(surface)

        # Draw particles
        self.particle_system.draw(surface)

        # Draw UI
        self.draw_ui(surface)

        # Draw shop if visible
        if self.shop.visible:
            self.shop.draw(surface, self.player.money)

        # Draw crosshair at mouse position
        if not self.shop.visible:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            pygame.draw.circle(surface, (255, 0, 0), (mouse_x, mouse_y), 12, 2)
            pygame.draw.line(surface, (255, 0, 0), (mouse_x - 18, mouse_y), (mouse_x - 6, mouse_y), 2)
            pygame.draw.line(surface, (255, 0, 0), (mouse_x + 6, mouse_y), (mouse_x + 18, mouse_y), 2)
            pygame.draw.line(surface, (255, 0, 0), (mouse_x, mouse_y - 18), (mouse_x, mouse_y - 6), 2)
            pygame.draw.line(surface, (255, 0, 0), (mouse_x, mouse_y + 6), (mouse_x, mouse_y + 18), 2)

    def draw_ui(self, surface):
        """Draw UI elements"""
        # Top-left stats
        y_offset = 10

        money_text = self.font.render(f"Money: ${self.player.money}", True, (255, 215, 0))
        surface.blit(money_text, (10, y_offset))
        y_offset += 35

        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        surface.blit(score_text, (10, y_offset))
        y_offset += 35

        wave_text = self.font.render(f"Wave: {self.wave}", True, (255, 150, 150))
        surface.blit(wave_text, (10, y_offset))
        y_offset += 35

        kills_text = self.font.render(
            f"Kills: {self.zombies_killed_this_wave}/{self.zombies_this_wave}",
            True, (150, 255, 150)
        )
        surface.blit(kills_text, (10, y_offset))
        y_offset += 35

        zombies_text = self.font.render(f"Active: {len(self.zombies)}", True, (200, 200, 200))
        surface.blit(zombies_text, (10, y_offset))

        # Wave complete message
        if self.wave_complete:
            complete_text = self.big_font.render("WAVE COMPLETE!", True, (0, 255, 0))
            complete_rect = complete_text.get_rect(center=(self.width // 2, self.height // 2 - 50))
            # Shadow
            shadow_text = self.big_font.render("WAVE COMPLETE!", True, (0, 100, 0))
            shadow_rect = shadow_text.get_rect(center=(self.width // 2 + 3, self.height // 2 - 47))
            surface.blit(shadow_text, shadow_rect)
            surface.blit(complete_text, complete_rect)

            timer_text = self.font.render(f"Next wave in {int(self.wave_timer) + 1}...", True, (255, 255, 255))
            timer_rect = timer_text.get_rect(center=(self.width // 2, self.height // 2 + 10))
            surface.blit(timer_text, timer_rect)

        # Wave notification
        if self.show_wave_notification:
            alpha = min(255, int(255 * (self.wave_notification_timer / 3.0)))
            wave_notif = self.big_font.render(f"WAVE {self.wave}", True, (255, 100, 100))
            notif_rect = wave_notif.get_rect(center=(self.width // 2, 100))
            surface.blit(wave_notif, notif_rect)

        # Shop hint
        shop_hint = self.small_font.render("Press TAB to open shop", True, (150, 150, 200))
        surface.blit(shop_hint, (self.width - 220, self.height - 30))

        # Controls hint
        controls_hint = self.small_font.render("WASD: Move | Mouse: Aim & Shoot | ESC: Menu", True, (120, 120, 120))
        surface.blit(controls_hint, (10, self.height - 30))
