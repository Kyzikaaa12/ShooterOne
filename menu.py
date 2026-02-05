"""
Main Menu for the Zombie Shooter Game
"""
import pygame
import math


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
                return "OPTIONS"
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


class Slider:
    """A horizontal slider control for adjusting values between 0.0 and 1.0"""

    def __init__(self, x, y, width, height, label, value=0.5):
        self.rect = pygame.Rect(x, y, width, height)
        self.label = label
        self.value = value
        self.dragging = False
        self.font = pygame.font.Font(None, 32)
        self.label_font = pygame.font.Font(None, 36)
        self.knob_radius = height // 2 + 4
        self.track_color = (80, 80, 80)
        self.fill_color = (200, 50, 50)
        self.knob_color = (255, 255, 255)
        self.knob_hover_color = (255, 200, 0)
        self.hovered = False

    def _knob_x(self):
        return self.rect.x + int(self.value * self.rect.width)

    def _knob_rect(self):
        kx = self._knob_x()
        ky = self.rect.centery
        return pygame.Rect(kx - self.knob_radius, ky - self.knob_radius,
                           self.knob_radius * 2, self.knob_radius * 2)

    def update(self, mouse_pos, events):
        """Update slider, return True if value changed"""
        knob_rect = self._knob_rect()
        self.hovered = knob_rect.collidepoint(mouse_pos)
        old_value = self.value

        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if knob_rect.collidepoint(event.pos):
                    self.dragging = True
                elif self.rect.collidepoint(event.pos):
                    # Click on track to jump
                    self.value = (event.pos[0] - self.rect.x) / self.rect.width
                    self.value = max(0.0, min(1.0, self.value))
                    self.dragging = True
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.dragging = False

        if self.dragging:
            self.value = (mouse_pos[0] - self.rect.x) / self.rect.width
            self.value = max(0.0, min(1.0, self.value))

        return self.value != old_value

    def draw(self, surface):
        """Draw the slider"""
        # Label
        label_surface = self.label_font.render(self.label, True, (255, 255, 255))
        label_rect = label_surface.get_rect(midright=(self.rect.x - 20, self.rect.centery))
        surface.blit(label_surface, label_rect)

        # Track background
        pygame.draw.rect(surface, self.track_color, self.rect, border_radius=4)

        # Filled portion
        fill_rect = pygame.Rect(self.rect.x, self.rect.y,
                                int(self.value * self.rect.width), self.rect.height)
        if fill_rect.width > 0:
            pygame.draw.rect(surface, self.fill_color, fill_rect, border_radius=4)

        # Knob
        kx = self._knob_x()
        ky = self.rect.centery
        color = self.knob_hover_color if (self.hovered or self.dragging) else self.knob_color
        pygame.draw.circle(surface, color, (kx, ky), self.knob_radius)
        pygame.draw.circle(surface, (100, 100, 100), (kx, ky), self.knob_radius, 2)

        # Value text
        pct_text = self.font.render(f"{int(self.value * 100)}%", True, (200, 200, 200))
        pct_rect = pct_text.get_rect(midleft=(self.rect.right + 15, self.rect.centery))
        surface.blit(pct_text, pct_rect)


class OptionsMenu:
    """Options menu with volume sliders and controls display"""

    def __init__(self, width, height, sound_manager):
        self.width = width
        self.height = height
        self.sound_manager = sound_manager

        # Fonts
        self.title_font = pygame.font.Font(None, 72)
        self.section_font = pygame.font.Font(None, 42)
        self.info_font = pygame.font.Font(None, 28)

        # Background
        self.bg_color = (20, 20, 30)

        # Volume sliders
        slider_x = width // 2 - 80
        slider_width = 300
        slider_height = 12
        slider_start_y = 190

        self.sliders = {
            "master": Slider(slider_x, slider_start_y, slider_width, slider_height,
                             "Master", sound_manager.master_volume),
            "sfx": Slider(slider_x, slider_start_y + 60, slider_width, slider_height,
                          "SFX", sound_manager.sfx_volume),
            "music": Slider(slider_x, slider_start_y + 120, slider_width, slider_height,
                            "Music", sound_manager.music_volume),
        }

        # Back button
        button_width = 200
        button_height = 60
        self.back_button = Button(
            (width - button_width) // 2, height - 100,
            button_width, button_height, "BACK", font_size=42
        )

        # Controls info
        self.controls = [
            ("WASD / Arrow Keys", "Move"),
            ("Mouse", "Aim"),
            ("Left Click", "Shoot"),
            ("TAB", "Open Shop"),
            ("ESC", "Pause / Menu"),
        ]

    def update(self, events):
        """Update options menu, return 'BACK' to return to main menu"""
        mouse_pos = pygame.mouse.get_pos()

        # Update sliders
        for name, slider in self.sliders.items():
            changed = slider.update(mouse_pos, events)
            if changed:
                if name == "master":
                    self.sound_manager.master_volume = slider.value
                elif name == "sfx":
                    self.sound_manager.sfx_volume = slider.value
                elif name == "music":
                    self.sound_manager.music_volume = slider.value

        # Update back button
        self.back_button.update(mouse_pos)
        for event in events:
            if self.back_button.is_clicked(event):
                return "BACK"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "BACK"

        return None

    def draw(self, surface):
        """Draw the options menu"""
        surface.fill(self.bg_color)

        # Title
        title_surface = self.title_font.render("OPTIONS", True, (200, 0, 0))
        title_rect = title_surface.get_rect(center=(self.width // 2, 60))
        shadow_surface = self.title_font.render("OPTIONS", True, (50, 0, 0))
        shadow_rect = shadow_surface.get_rect(center=(self.width // 2 + 3, 63))
        surface.blit(shadow_surface, shadow_rect)
        surface.blit(title_surface, title_rect)

        # Audio section header
        audio_header = self.section_font.render("- Audio -", True, (180, 180, 180))
        audio_rect = audio_header.get_rect(center=(self.width // 2, 140))
        surface.blit(audio_header, audio_rect)

        # Draw sliders
        for slider in self.sliders.values():
            slider.draw(surface)

        # Controls section header
        controls_y = 400
        controls_header = self.section_font.render("- Controls -", True, (180, 180, 180))
        controls_rect = controls_header.get_rect(center=(self.width // 2, controls_y))
        surface.blit(controls_header, controls_rect)

        # Draw controls list
        for i, (key, action) in enumerate(self.controls):
            y = controls_y + 45 + i * 35

            key_surface = self.info_font.render(key, True, (255, 200, 0))
            key_rect = key_surface.get_rect(midright=(self.width // 2 - 20, y))
            surface.blit(key_surface, key_rect)

            sep_surface = self.info_font.render(" - ", True, (120, 120, 120))
            sep_rect = sep_surface.get_rect(center=(self.width // 2, y))
            surface.blit(sep_surface, sep_rect)

            action_surface = self.info_font.render(action, True, (200, 200, 200))
            action_rect = action_surface.get_rect(midleft=(self.width // 2 + 20, y))
            surface.blit(action_surface, action_rect)

        # Back button
        self.back_button.draw(surface)
