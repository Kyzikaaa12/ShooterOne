"""
Procedural Map Generator with Buildings
"""
import random
import pygame


class Building:
    """A building obstacle on the map"""

    def __init__(self, x, y, width, height, building_type="house"):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.type = building_type
        self.rect = pygame.Rect(x, y, width, height)

        # Building colors based on type
        self.colors = {
            "house": (80, 60, 40),
            "shop": (100, 80, 60),
            "warehouse": (70, 70, 70),
            "office": (90, 90, 100)
        }
        self.color = self.colors.get(building_type, (80, 60, 40))
        self.outline_color = (40, 30, 20)

    def draw(self, surface):
        """Draw the building"""
        # Main building body
        pygame.draw.rect(surface, self.color, self.rect)
        # Darker outline
        pygame.draw.rect(surface, self.outline_color, self.rect, 3)

        # Add windows for detail
        if self.width > 60 and self.height > 60:
            window_color = (200, 200, 100) if random.random() > 0.5 else (50, 50, 60)
            # Draw 2x2 windows
            for i in range(2):
                for j in range(2):
                    window_x = self.x + 15 + i * (self.width - 45)
                    window_y = self.y + 15 + j * (self.height - 45)
                    pygame.draw.rect(surface, window_color, (window_x, window_y, 20, 20))
                    pygame.draw.rect(surface, (0, 0, 0), (window_x, window_y, 20, 20), 2)

    def collides_with_point(self, x, y, radius):
        """Check if a point with radius collides with this building"""
        # Expand rect by radius for circle collision
        expanded_rect = pygame.Rect(
            self.x - radius,
            self.y - radius,
            self.width + 2 * radius,
            self.height + 2 * radius
        )
        return expanded_rect.collidepoint(x, y)

    def collides_with_rect(self, rect):
        """Check if another rect collides with this building"""
        return self.rect.colliderect(rect)


class MapGenerator:
    """Generates procedural maps with buildings"""

    def __init__(self, width, height, seed=None):
        self.width = width
        self.height = height
        self.seed = seed if seed else random.randint(0, 1000000)
        random.seed(self.seed)
        self.buildings = []

    def generate_city_map(self, num_buildings=20):
        """Generate a city-style map with buildings"""
        self.buildings = []
        attempts = 0
        max_attempts = num_buildings * 10

        while len(self.buildings) < num_buildings and attempts < max_attempts:
            attempts += 1

            # Random building size
            width = random.randint(80, 200)
            height = random.randint(80, 200)

            # Random position (with margins)
            x = random.randint(50, self.width - width - 50)
            y = random.randint(50, self.height - height - 50)

            # Random building type
            building_type = random.choice(["house", "shop", "warehouse", "office"])

            new_building = Building(x, y, width, height, building_type)

            # Check if it overlaps with existing buildings (with spacing)
            valid = True
            for existing in self.buildings:
                spacing = 40  # Minimum space between buildings
                expanded_rect = pygame.Rect(
                    existing.x - spacing,
                    existing.y - spacing,
                    existing.width + 2 * spacing,
                    existing.height + 2 * spacing
                )
                if new_building.collides_with_rect(expanded_rect):
                    valid = False
                    break

            # Make sure there's a clear spawn area in the center
            center_x, center_y = self.width // 2, self.height // 2
            center_clearance = 150
            center_rect = pygame.Rect(
                center_x - center_clearance,
                center_y - center_clearance,
                center_clearance * 2,
                center_clearance * 2
            )
            if new_building.collides_with_rect(center_rect):
                valid = False

            if valid:
                self.buildings.append(new_building)

        return self.buildings

    def check_collision(self, x, y, radius):
        """Check if a position collides with any building"""
        for building in self.buildings:
            if building.collides_with_point(x, y, radius):
                return True
        return False

    def get_valid_spawn_position(self, margin=50):
        """Get a random spawn position that doesn't intersect buildings"""
        max_attempts = 100
        for _ in range(max_attempts):
            x = random.randint(margin, self.width - margin)
            y = random.randint(margin, self.height - margin)

            if not self.check_collision(x, y, 20):
                return x, y

        # Fallback to center if can't find valid position
        return self.width // 2, self.height // 2

    def draw(self, surface):
        """Draw all buildings on the map"""
        for building in self.buildings:
            building.draw(surface)
