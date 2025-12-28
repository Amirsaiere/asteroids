# Asteroids

A Python recreation of the classic 1979 arcade game "Asteroids" built to explore PyGame and object-oriented programming principles.

## Overview

This project reimplements the iconic space shooter where players navigate a spaceship through an asteroid field, destroying asteroids and avoiding collisions. Built from scratch using PyGame, it demonstrates core game development concepts including collision detection, sprite management, and game loop architecture.

## Demo

![asteroids](https://github.com/user-attachments/assets/5d770279-fce1-49ad-b582-610175fab023)


## Features

- **Classic gameplay mechanics**: Rotate, thrust, and shoot to survive
- **Physics simulation**: Realistic momentum and inertia
- **Progressive difficulty**: Asteroids break into smaller pieces when hit
- **Score tracking**: Points awarded for destroying asteroids
- **Collision detection**: Accurate hitbox calculations
- **Smooth animations**: 60 FPS gameplay

## Controls

- **Arrow Keys / WASD**: Rotate ship and thrust
- **Spacebar**: Fire projectiles
- **ESC**: Pause/Exit game

## Installation

### Prerequisites
- Python 3.8+
- PyGame

### Setup
```sh
# Clone the repository
git clone https://github.com/Amirsaiere/asteroids.git
cd asteroids

# Install dependencies
pip install pygame

# Run the game
python main.py
```

## Technical Implementation

### Object-Oriented Design

The project uses OOP principles with distinct classes:
- **Player**: Spaceship with rotation, movement, and shooting capabilities
- **Asteroid**: Destructible objects with varying sizes and velocities
- **Projectile**: Bullets fired by the player
- **Game**: Main game loop and state management

### Key Concepts Explored

- **Inheritance**: Base `CircleShape` class extended by game objects
- **Encapsulation**: Self-contained object behaviors and properties
- **Collision Detection**: Circle-to-circle intersection algorithms
- **Game Loop Pattern**: Update and render cycle at fixed framerate
- **Vector Mathematics**: 2D movement and rotation calculations

## Project Structure
```
asteroids/
├── main.py              # Entry point and game loop
├── player.py            # Player spaceship class
├── asteroid.py          # Asteroid object class
├── shot.py              # Projectile class
├── circleshape.py       # Base class for circular objects
├── asteroidfield.py     # Asteroid spawning logic
└── constants.py         # Game configuration values
```

## Learning Outcomes

This project reinforced:
1. **PyGame fundamentals**: Sprite rendering, event handling, and game loops
2. **Object-oriented design**: Class inheritance, polymorphism, and composition
3. **Game physics**: Velocity, acceleration, and collision systems
4. **Code organization**: Modular structure for maintainability

## Challenges & Solutions

**Challenge**: Implementing realistic asteroid fragmentation
- **Solution**: Recursive splitting with velocity inheritance and randomized trajectories

**Challenge**: Smooth ship rotation and thrust mechanics
- **Solution**: Vector-based movement with trigonometric calculations

## Future Enhancements

- [ ] Sound effects and background music
- [ ] Power-ups (shields, rapid fire, extra lives)
- [ ] High score persistence
- [ ] Multiple levels with increasing difficulty
- [ ] Enemy UFOs
- [ ] Particle effects for explosions

## Acknowledgments

Based on the original Asteroids arcade game by Atari (1979). Created as a learning project to understand game development fundamentals.

## License

[Your License Here]
