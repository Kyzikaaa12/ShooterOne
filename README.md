# Zombie Shooter - Top-Down 2D Shooter Game

A fast-paced 2D top-down shooter where you fight off waves of zombies! Built with Python and Pygame.

## Features

- **Main Menu** - Clean menu interface with Start, Options, and Quit buttons
- **Player Movement** - Smooth WASD/Arrow key controls
- **Shooting System** - Mouse-aim shooting mechanics
- **Zombie Enemies** - Zombies spawn from screen edges and hunt the player
- **Health System** - Player health bar and damage mechanics
- **Score Tracking** - Earn points for eliminating zombies
- **Wave System** - Progressive difficulty (ready for expansion)

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository (or ensure you're in the project directory):
```bash
cd ShooterOne
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Game

```bash
python main.py
```

Or make it executable and run directly:
```bash
chmod +x main.py
./main.py
```

## Controls

### Menu
- **Mouse** - Click buttons to navigate
- **ESC** - Quit game

### In-Game
- **W/A/S/D** or **Arrow Keys** - Move player
- **Mouse** - Aim
- **Left Click** - Shoot
- **ESC** - Return to main menu

## Game Mechanics

- **Player (Green Circle)** - You! Move around and survive
- **Zombies (Light Green with Red Eyes)** - Chase and damage the player
- **Bullets (Yellow)** - Your projectiles to eliminate zombies
- **Health Bar** - Shows above player, game over when it reaches zero
- **Score** - Displayed in top-left corner, +10 points per zombie eliminated

## Development Roadmap

Future enhancements could include:
- Different weapon types
- Power-ups and upgrades
- More enemy varieties
- Boss battles
- Sound effects and music
- Particle effects
- Multiple levels/arenas
- High score tracking
- Pause menu

## Technical Details

- **Language**: Python 3
- **Framework**: Pygame 2.5.2
- **Resolution**: 1280x720
- **FPS**: 60

## Project Structure

```
ShooterOne/
├── main.py           # Entry point and game state manager
├── menu.py           # Main menu system
├── game.py           # Game logic, player, zombies, bullets
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## License

This is a personal project. Feel free to use and modify as needed!

## Credits

Created as a top-down zombie shooter game project.
