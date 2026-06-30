# 🐍 Snake, Water, Gun Game (Python)

A simple command-line implementation of the classic **Snake, Water, Gun** game using Python. This project demonstrates the use of Python dictionaries, conditional statements, random number generation, and user input to create an interactive game.

## 📌 Features

- 🎮 Play Snake, Water, Gun against the computer.
- 🎲 Computer randomly selects its move.
- 👤 User selects a move using simple keyboard inputs.
- ⚖️ Automatically determines the winner based on game rules.
- 💻 Beginner-friendly Python project for learning programming concepts.

## 🛠️ Technologies Used

- Python 3
- `random` module

## 📚 Concepts Covered

- Dictionaries
- User Input (`input()`)
- Random Choice (`random.choice()`)
- Conditional Statements (`if`, `elif`, `else`)
- Variables
- Basic Game Logic

## 🎯 Game Rules

| Player | Computer | Result |
|---------|----------|--------|
| Snake | Water | ✅ Player Wins |
| Water | Gun | ✅ Player Wins |
| Gun | Snake | ✅ Player Wins |
| Same Choice | Same Choice | 🤝 Draw |
| Otherwise | | ❌ Computer Wins |

## ▶️ How to Run

1. Clone this repository.

```bash
git clone https://github.com/your-username/snake-water-gun.git
```

2. Navigate to the project folder.

```bash
cd snake-water-gun
```

3. Run the Python file.

```bash
python snake_water_gun.py
```

## 🎮 Controls

Enter one of the following characters when prompted:

| Input | Meaning |
|-------|---------|
| `s` | Snake 🐍 |
| `w` | Water 💧 |
| `g` | Gun 🔫 |

## 📂 Project Structure

```
snake-water-gun/
│
├── snake_water_gun.py
├── README.md
