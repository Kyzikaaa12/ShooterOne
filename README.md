# Zombie Shooter - Enhanced Edition 🧟

An action-packed 2D top-down shooter with **procedurally generated maps**, **upgradeable weapons**, **multiple zombie types**, **particle effects**, and **full sound design**! Built with Python and Pygame.

## 🎮 Features

### Core Gameplay
- **Procedurally Generated Maps** - Every game features a unique city layout with buildings
- **Building Collision System** - Navigate around obstacles, use them for cover
- **Random Zombie Spawning** - Zombies appear at random intervals from all directions
- **Multiple Zombie Types**:
  - **Normal Zombies** (Green) - Balanced speed and health
  - **Fast Zombies** (Light Green) - Quick but fragile
  - **Tank Zombies** (Dark Green) - Slow, heavily armored powerhouses
- **Wave-Based Progression** - Increasing difficulty with each wave
- **Dynamic Difficulty Scaling** - Zombies get tougher as waves progress

### Player Systems
- **Money & Economy** - Earn cash from kills and wave completions
- **Merchant Shop** - Press TAB to access upgrades between fights
- **7 Upgrade Types**:
  1. **Weapon Damage** - Increase bullet damage (10 levels)
  2. **Fire Rate** - Shoot faster (8 levels)
  3. **Movement Speed** - Move quicker (7 levels)
  4. **Max Health** - Increase health pool (5 levels)
  5. **Health Regeneration** - Heal over time (5 levels)
  6. **Bullet Speed** - Faster projectiles (6 levels)
  7. **Piercing Rounds** - Bullets pass through enemies (3 levels)

### Visual & Audio
- **Particle Effects**:
  - Muzzle flashes when shooting
  - Blood splatters on zombie death
  - Bullet impact effects
  - Coin pickup effects
- **Procedural Sound Effects**:
  - Weapon firing sounds
  - Zombie death sounds
  - Player hurt sounds
  - Purchase confirmation sounds
  - Wave completion fanfares
- **Enhanced UI** - Money counter, wave progress, kill tracking, shop hints

## 📦 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Navigate to the project directory:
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

Or make it executable:
```bash
chmod +x main.py
./main.py
```

## 🎯 Controls

### Menu
- **Mouse** - Click buttons to navigate
- **ESC** - Quit game

### In-Game
- **W/A/S/D** or **Arrow Keys** - Move player
- **Mouse** - Aim
- **Left Click** - Shoot
- **TAB** - Open shop (purchase upgrades)
- **ESC** - Return to main menu

### Shop
- **Arrow Keys (↑/↓)** - Navigate upgrades
- **Enter/Space** - Purchase selected upgrade
- **ESC/TAB** - Close shop and return to game
- **Mouse** - Click to purchase or continue

## 🎲 Game Mechanics

### Zombies
- **Normal**: Balanced stats, $10 reward
- **Fast**: Appears from Wave 2+, $8 reward
- **Tank**: Appears from Wave 3+, $25 reward, has health bar

### Progression
- Each wave spawns more zombies
- Zombie stats scale with wave number
- Wave completion grants bonus money
- Money persists between deaths (you keep your cash!)

### Buildings
- Generated procedurally each game (25 buildings)
- Player and zombies must navigate around them
- Creates strategic cover and choke points
- Clear spawn zone in center for fair starts

### Combat
- Mouse-aim shooting system
- Fire rate limited by upgrades
- Bullets can pierce multiple enemies with upgrades
- Zombies deal damage on contact
- Player regenerates health with upgrades

## 🏗️ Technical Details

- **Language**: Python 3
- **Framework**: Pygame 2.5.2
- **Audio**: Procedurally generated sound effects
- **Resolution**: 1280x720
- **FPS**: 60
- **Map Generation**: Seeded random generation
- **Collision**: Circle-based collision detection
- **Particle System**: Custom particle physics engine

## 📁 Project Structure

```
ShooterOne/
├── main.py              # Entry point and game state manager
├── menu.py              # Main menu interface
├── game.py              # Core game logic and mechanics
├── map_generator.py     # Procedural map generation
├── particles.py         # Particle effects system
├── sound_manager.py     # Audio and sound effects
├── shop.py              # Upgrade shop interface
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## 🎨 Visual Guide

```
🟢 Player (You)         - Green circle with white outline
🟢 Normal Zombie        - Medium green with red eyes
🟢 Fast Zombie          - Light green, smaller
🟢 Tank Zombie          - Dark green, larger with health bar
🟡 Bullets              - Yellow circles with trails
🟤 Buildings            - Brown rectangles with windows
💰 Money                - Gold particles when zombie dies
```

## 🚀 Tips for Success

1. **Use Buildings as Cover** - Break line of sight with zombies
2. **Prioritize Tanks** - Focus fire on heavily armored enemies
3. **Upgrade Smart** - Balance offense and defense
4. **Save Money** - Expensive upgrades are worth it
5. **Health Regen** - Game-changer for long survival
6. **Piercing Rounds** - Extremely effective against hordes
7. **Keep Moving** - Don't let zombies surround you

## 🏆 Future Enhancements

Potential additions:
- Different weapon types (shotgun, SMG, rifle)
- Power-ups (ammo, health packs, speed boosts)
- Boss zombies with special abilities
- Multiple maps/biomes
- Leaderboards and high scores
- Achievements system
- More enemy varieties
- Multiplayer co-op

## 📝 License

This is an open personal project. Feel free to use, modify, and enhance!

## 👏 Credits

Created as an enhanced top-down zombie shooter with procedural generation, RPG elements, and juice!
