"""
Merchant Shop System with Upgrades
"""
import pygame


class Upgrade:
    """Represents an upgrade that can be purchased"""

    def __init__(self, name, description, cost, max_level=5, cost_multiplier=1.5):
        self.name = name
        self.description = description
        self.base_cost = cost
        self.cost = cost
        self.level = 0
        self.max_level = max_level
        self.cost_multiplier = cost_multiplier

    def can_afford(self, money):
        """Check if player can afford this upgrade"""
        return money >= self.cost and self.level < self.max_level

    def purchase(self):
        """Purchase/upgrade this upgrade"""
        if self.level < self.max_level:
            self.level += 1
            self.cost = int(self.base_cost * (self.cost_multiplier ** self.level))
            return True
        return False

    def is_maxed(self):
        """Check if upgrade is at max level"""
        return self.level >= self.max_level


class Shop:
    """Merchant shop for purchasing upgrades"""

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.visible = False

        # Fonts
        self.title_font = pygame.font.Font(None, 64)
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 28)

        # Background
        self.bg_color = (20, 20, 30)
        self.panel_color = (40, 40, 50)

        # Define upgrades
        self.upgrades = {
            "damage": Upgrade(
                "Weapon Damage",
                "Increase bullet damage",
                cost=50,
                max_level=10
            ),
            "fire_rate": Upgrade(
                "Fire Rate",
                "Shoot faster",
                cost=75,
                max_level=8
            ),
            "speed": Upgrade(
                "Movement Speed",
                "Move faster",
                cost=60,
                max_level=7
            ),
            "max_health": Upgrade(
                "Max Health",
                "Increase maximum health",
                cost=100,
                max_level=5
            ),
            "health_regen": Upgrade(
                "Health Regen",
                "Regenerate health over time",
                cost=120,
                max_level=5
            ),
            "bullet_speed": Upgrade(
                "Bullet Speed",
                "Faster bullets",
                cost=40,
                max_level=6
            ),
            "piercing": Upgrade(
                "Piercing Rounds",
                "Bullets pierce through enemies",
                cost=200,
                max_level=3
            ),
        }

        # Selected upgrade
        self.selected_index = 0
        self.upgrade_keys = list(self.upgrades.keys())

        # Continue button
        self.continue_button = pygame.Rect(width // 2 - 150, height - 100, 300, 60)

    def show(self):
        """Show the shop"""
        self.visible = True

    def hide(self):
        """Hide the shop"""
        self.visible = False

    def update(self, events, player_money):
        """Update shop state"""
        if not self.visible:
            return None

        mouse_pos = pygame.mouse.get_pos()

        for event in events:
            if event.type == pygame.KEYDOWN:
                # Navigate with arrow keys
                if event.key == pygame.K_UP:
                    self.selected_index = (self.selected_index - 1) % len(self.upgrade_keys)
                elif event.key == pygame.K_DOWN:
                    self.selected_index = (self.selected_index + 1) % len(self.upgrade_keys)

                # Purchase with Enter or Space
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    upgrade_key = self.upgrade_keys[self.selected_index]
                    upgrade = self.upgrades[upgrade_key]
                    if upgrade.can_afford(player_money):
                        upgrade.purchase()
                        return ("PURCHASE", upgrade_key, upgrade.cost // upgrade.cost_multiplier)

                # Exit shop with ESC or TAB
                elif event.key in (pygame.K_ESCAPE, pygame.K_TAB):
                    self.hide()
                    return "CLOSE"

            # Mouse click
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Check continue button
                if self.continue_button.collidepoint(mouse_pos):
                    self.hide()
                    return "CLOSE"

                # Check upgrade buttons
                start_y = 150
                for i, key in enumerate(self.upgrade_keys):
                    upgrade = self.upgrades[key]
                    button_rect = pygame.Rect(100, start_y + i * 70, self.width - 200, 60)
                    if button_rect.collidepoint(mouse_pos):
                        if upgrade.can_afford(player_money):
                            old_cost = int(upgrade.cost // upgrade.cost_multiplier) if upgrade.level > 0 else upgrade.cost
                            upgrade.purchase()
                            return ("PURCHASE", key, old_cost)

        return None

    def draw(self, surface, player_money):
        """Draw the shop interface"""
        if not self.visible:
            return

        # Semi-transparent background
        overlay = pygame.Surface((self.width, self.height))
        overlay.set_alpha(230)
        overlay.fill(self.bg_color)
        surface.blit(overlay, (0, 0))

        # Title
        title = self.title_font.render("MERCHANT SHOP", True, (255, 215, 0))
        title_rect = title.get_rect(center=(self.width // 2, 50))
        surface.blit(title, title_rect)

        # Money display
        money_text = self.font.render(f"Money: ${player_money}", True, (0, 255, 0))
        surface.blit(money_text, (self.width - 250, 20))

        # Instructions
        instructions = self.small_font.render(
            "Arrow Keys to Navigate | Enter/Space to Purchase | ESC to Close",
            True, (150, 150, 150)
        )
        inst_rect = instructions.get_rect(center=(self.width // 2, 100))
        surface.blit(inst_rect, inst_rect)

        # Draw upgrades
        start_y = 150
        for i, key in enumerate(self.upgrade_keys):
            upgrade = self.upgrades[key]
            y_pos = start_y + i * 70

            # Button background
            button_rect = pygame.Rect(100, y_pos, self.width - 200, 60)
            is_selected = (i == self.selected_index)
            is_affordable = upgrade.can_afford(player_money)
            is_maxed = upgrade.is_maxed()

            # Color based on state
            if is_maxed:
                bg_color = (50, 80, 50)
            elif is_selected and is_affordable:
                bg_color = (80, 120, 80)
            elif is_selected:
                bg_color = (120, 60, 60)
            elif is_affordable:
                bg_color = (60, 60, 80)
            else:
                bg_color = (50, 50, 50)

            pygame.draw.rect(surface, bg_color, button_rect, border_radius=5)
            pygame.draw.rect(surface, (200, 200, 200), button_rect, 2, border_radius=5)

            # Upgrade name
            name_text = self.font.render(
                f"{upgrade.name} [Lv {upgrade.level}/{upgrade.max_level}]",
                True, (255, 255, 255)
            )
            surface.blit(name_text, (button_rect.x + 20, button_rect.y + 10))

            # Description and cost
            if is_maxed:
                desc_text = self.small_font.render("MAX LEVEL", True, (100, 255, 100))
            else:
                cost_color = (0, 255, 0) if is_affordable else (255, 100, 100)
                desc_text = self.small_font.render(
                    f"{upgrade.description} - ${upgrade.cost}",
                    True, cost_color
                )
            surface.blit(desc_text, (button_rect.x + 20, button_rect.y + 35))

        # Continue button
        mouse_pos = pygame.mouse.get_pos()
        continue_hover = self.continue_button.collidepoint(mouse_pos)
        continue_color = (100, 150, 100) if continue_hover else (60, 100, 60)

        pygame.draw.rect(surface, continue_color, self.continue_button, border_radius=8)
        pygame.draw.rect(surface, (200, 200, 200), self.continue_button, 3, border_radius=8)

        continue_text = self.font.render("CONTINUE", True, (255, 255, 255))
        continue_rect = continue_text.get_rect(center=self.continue_button.center)
        surface.blit(continue_text, continue_rect)

    def get_upgrade_value(self, upgrade_key):
        """Get the current level of an upgrade"""
        if upgrade_key in self.upgrades:
            return self.upgrades[upgrade_key].level
        return 0
