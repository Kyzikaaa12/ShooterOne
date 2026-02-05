#!/usr/bin/env python3
"""
Top-Down Zombie Shooter - Enhanced Edition
A 2D top-down shooter with procedural maps, upgrades, and more!
"""
import pygame
import sys
from menu import MainMenu, OptionsMenu
from game import Game
from sound_manager import SoundManager

# Game constants
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

class ShooterGame:
    """Main game controller that manages different game states"""

    def __init__(self):
        pygame.init()
        pygame.mixer.init()  # Initialize audio mixer
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Zombie Shooter - Survive the Horde!")
        self.clock = pygame.time.Clock()
        self.running = True

        # Game states
        self.state = "MENU"  # MENU, PLAYING, SHOP, OPTIONS

        # Initialize game components
        self.sound_manager = SoundManager()
        self.menu = MainMenu(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.options_menu = OptionsMenu(SCREEN_WIDTH, SCREEN_HEIGHT, self.sound_manager)
        self.game = Game(SCREEN_WIDTH, SCREEN_HEIGHT, self.sound_manager)

    def run(self):
        """Main game loop"""
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0  # Delta time in seconds

            # Handle events
            events = pygame.event.get()
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False

            # Update and render based on current state
            if self.state == "MENU":
                action = self.menu.update(events)

                if action == "START":
                    self.state = "PLAYING"
                    self.game.reset()
                elif action == "OPTIONS":
                    self.state = "OPTIONS"
                elif action == "QUIT":
                    self.running = False

                self.menu.draw(self.screen)

            elif self.state == "OPTIONS":
                action = self.options_menu.update(events)

                if action == "BACK":
                    self.state = "MENU"

                self.options_menu.draw(self.screen)

            elif self.state == "PLAYING":
                action = self.game.update(events, dt)

                if action == "MENU":
                    self.state = "MENU"
                elif action == "SHOP":
                    self.state = "SHOP"
                elif action == "QUIT":
                    self.running = False

                self.game.draw(self.screen)

            pygame.display.flip()

        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = ShooterGame()
    game.run()
