"""
Main Menu for the Zombie Shooter Game
"""
import pygame


class Button:
    """A clickable button with hover effects"""

    def __init__(self, x, y, width, height, text, font_size=48):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.font = pygame.font.Font(None, font_size)
        self.hovered = False
        self.color_normal = (60, 60, 60)
        self.color_hover = (100, 100, 100)
        self.color_text = (255, 255, 255)
        self.color_text_hover = (255, 200, 0)

    def update(self, mouse_pos):
        """Update button state based on mouse position"""
        self.hovered = self.rect.collidepoint(mouse_pos)

    def draw(self, surface):
        """Draw the button"""
        color = self.color_hover if self.hovered else self.color_normal
        text_color = self.color_text_hover if self.hovered else self.color_text

        # Draw button background
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, (255, 255, 255), self.rect, 3, border_radius=10)

        # Draw text
        text_surface = self.font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, event):
        """Check if button was clicked"""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.hovered
        return False


class MainMenu:
    """Main menu screen with title and buttons"""

    def __init__(self, width, height):
        self.width = width
        self.height = height

        # Title font
        self.title_font = pygame.font.Font(None, 96)
        self.subtitle_font = pygame.font.Font(None, 36)

        # Create buttons
        button_width = 300
        button_height = 70
        button_x = (width - button_width) // 2
        start_y = height // 2

        self.buttons = {
            "start": Button(button_x, start_y, button_width, button_height, "START GAME"),
            "options": Button(button_x, start_y + 100, button_width, button_height, "OPTIONS"),
            "quit": Button(button_x, start_y + 200, button_width, button_height, "QUIT")
        }

        # Background color
        self.bg_color = (20, 20, 30)

        # Blood splatter effect positions (decorative)
        self.blood_splatters = [
            (100, 100), (width - 150, 150), (200, height - 200), (width - 250, height - 150)
        ]

    def update(self, events):
        """Update menu state and handle input"""
        mouse_pos = pygame.mouse.get_pos()

        # Update all buttons
        for button in self.buttons.values():
            button.update(mouse_pos)

        # Check for button clicks
        for event in events:
            if self.buttons["start"].is_clicked(event):
                return "START"
            elif self.buttons["options"].is_clicked(event):
                return "OPTIONS"  # TODO: Implement options menu
            elif self.buttons["quit"].is_clicked(event):
                return "QUIT"

            # ESC key to quit
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "QUIT"

        return None

    def draw(self, surface):
        """Draw the main menu"""
        # Background
        surface.fill(self.bg_color)

        # Draw decorative blood splatters
        for x, y in self.blood_splatters:
            pygame.draw.circle(surface, (80, 0, 0), (x, y), 30, 0)
            pygame.draw.circle(surface, (100, 0, 0), (x - 10, y + 10), 20, 0)
            pygame.draw.circle(surface, (60, 0, 0), (x + 15, y - 5), 15, 0)

        # Draw title
        title_text = self.title_font.render("ZOMBIE SHOOTER", True, (200, 0, 0))
        title_rect = title_text.get_rect(center=(self.width // 2, 150))

        # Title shadow
        shadow_text = self.title_font.render("ZOMBIE SHOOTER", True, (50, 0, 0))
        shadow_rect = shadow_text.get_rect(center=(self.width // 2 + 4, 154))
        surface.blit(shadow_text, shadow_rect)
        surface.blit(title_text, title_rect)

        # Draw subtitle
        subtitle_text = self.subtitle_font.render("Survive the Horde!", True, (150, 150, 150))
        subtitle_rect = subtitle_text.get_rect(center=(self.width // 2, 220))
        surface.blit(subtitle_text, subtitle_rect)

        # Draw all buttons
        for button in self.buttons.values():
            button.draw(surface)

        # Draw controls hint at bottom
        hint_font = pygame.font.Font(None, 24)
        hint_text = hint_font.render("Use WASD to move | Mouse to aim and shoot | ESC to pause", True, (100, 100, 100))
        hint_rect = hint_text.get_rect(center=(self.width // 2, self.height - 40))
        surface.blit(hint_text, hint_rect)
