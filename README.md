# XP Leveling Project

This project is a Python mini‑RPG leveling engine that simulates XP gain, leveling, HP scaling, healing, and basic battles. It includes multiple versions showing how the system evolved over time, with each version containing clean code and documented changes. This project demonstrates incremental development, refactoring, and feature expansion.

## ⚔️ Features
- Player leveling system with XP thresholds
- Dynamic HP and stat scaling per level
- Multiple enemy types with unique stats
- Turn-based battle simulation
- Healing and recovery system
- Versioned updates showing project evolution

## 🧪 Example Usage

python
from xp_engine import run_battle

player = {"level": 1, "xp": 0, "hp": 100}
enemy = {"name": "Goblin", "hp": 30, "attack": 5}

result = run_battle(player, enemy)
print(result)

## 🧠 What I Learned
-How to design a leveling system with scalable stats
-How to structure a multi-version Python project
-How to refactor code as features grow
-How to simulate turn-based combat logic
-How to document changes across versions

## 🚀 Future Improvements
-Add critical hit and dodge mechanics
-Add item drops and inventory system
-Add more enemy types with unique abilities
-Add save/load system
-Add CLI menu for selecting battles

## 📦 Version History
-v3.0 — Major combat and stat scaling update
-v2.0 — Added full stat engine and battle system
-v1.0 — Basic XP leveling and progression
