# Team Division Placement 🏅

## Overview
Team Division Placement is a **Python console program** that determines how sports teams should move between divisions for a new season based on their previous division and game performance.  

You enter the number of teams, each team’s name, last division, and their season record (wins, losses, ties). The program calculates points and assigns a new division automatically.

- **Language:** Python 3  
- **Interface:** Text-based (console)
- **Status:** Complete  

---

## Features
- 🏆 **Automated team placement** – Determines whether each team moves up, stays, or moves down a division.  
- 🧮 **Validation checks** – Ensures the number of wins, losses, and ties equals the total games played.  
- ⚙ **Dynamic scoring system**  
  - Win all games → +10 points → move up 2 divisions  
  - ≥50% wins or 0 losses → +7 points → move up 1 division  
  - ≤50% losses → +5 points → stay  
  - ≥50% losses → −7 points → move down 1 division  
  - Lose all games → −10 points → move down 2 divisions  
- 📊 **Multiple teams** – Loops through all teams entered and reports their new divisions.

---

## How to Run
1. Install [Python 3](https://www.python.org/downloads/).  
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the program:
   ```bash
   python main.py
  
  ---

## Example Output:
```text
Team division placement for the new season
How many teams to be placed:
2
Enter team name of team 1 :
Eagles
Enter previous division (1-7):
3
How many games did you play this season?
6
How many games did you win this season?
5
How many games did you lose this season?
1
How many games did you tie this season?
0
Assigning points based on wins, losses and ties
Eagles moved up to division 2 for the new season
```

  ---
  
## What I Learned:
- Implementing **input validation loops** in Python  
- Designing a **rule-based logic system** for decisions  
- Using **loops and conditional statements** to simulate league mechanics  
- Organizing user-interactive console applications
