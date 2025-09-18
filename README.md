# 🐍 AI Snake Game – Pathfinding with Search Algorithms  

This project is a **Snake Game powered by AI search algorithms**, built with **Python and Pygame**.  
Instead of manual control, the snake automatically finds the best path to food using algorithms like **BFS, DFS, UCS, IDS, Greedy BFS, and A\*** while avoiding obstacles.  

---

## 🚀 Features  
- Multiple **AI pathfinding algorithms**:  
  - Random Movement  
  - Breadth-First Search (BFS)  
  - Depth-First Search (DFS)  
  - Iterative Deepening Search (IDS)  
  - Uniform Cost Search (UCS)  
  - Greedy Best-First Search  
  - A\* Search  
- Adjustable **difficulty levels** with increasing obstacle density  
- Countdown **timer (30 seconds)** per game  
- Dynamic **score tracking**  
- Built with **Pygame** for visualization  

---

## 📂 Project Structure  
├── search_algorithms.py # Pathfinding algorithms
├── snake.py # Main Snake game with AI integration
├── README.md # Project documentation


---

## 🛠️ Installation & Run  

1. Clone this repository:  
   ```bash
   git clone https://github.com/your-username/ai-snake-game.git
   cd ai-snake-game
2. Install dependencies:
    pip install pygame


3. Run the game:
  python snake.py <level> <search_algorithm>


Levels:

level0 → no obstacles
level1 → 5% obstacles
level2 → 10% obstacles
level3 → 15% obstacles

Algorithms:
bfs, dfs, ucs, ids, a*, random, greedy_bfs

✅ Example:
python snake.py level2 astar

🎮 Gameplay
Snake automatically finds the path to food.
Obstacles appear depending on level difficulty.
Game ends if the snake hits a wall, obstacle, or timer runs out.
Score increases when food is collected.

📊 Applications

Understanding AI search algorithms in a fun, interactive way
Comparing algorithm efficiency and behavior in dynamic environments
Educational tool for AI + Game Development
