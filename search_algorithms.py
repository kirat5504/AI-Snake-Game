import random
from collections import deque
import heapq

# Directions (Up, Down, Left, Right)
DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]

# Random movement algorithm 
def random_move(start, goal, obstacles, rows, cols):
    path = []
    current = start

    for _ in range(1000):  
        direction = random.choice(DIRECTIONS)
        new_pos = (current[0] + direction[0], current[1] + direction[1])

        if (
            0 <= new_pos[0] < rows and 0 <= new_pos[1] < cols and
            new_pos not in obstacles
        ):
            path.append(direction)
            current = new_pos

        if current == goal:
            return path

    return []  

# BFS Algorithm
def bfs(start, goal, obstacles, rows, cols):
    queue = deque([start])
    visited = set([start])
    parent_map = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            path = []
            while current:
                if parent_map[current] is not None:
                    direction = (current[0] - parent_map[current][0], current[1] - parent_map[current][1])
                    path.append(direction)
                current = parent_map[current]
            path.reverse()
            return path

        for direction in DIRECTIONS:
            new_pos = (current[0] + direction[0], current[1] + direction[1])

            if (
                0 <= new_pos[0] < rows and 
                0 <= new_pos[1] < cols and 
                new_pos not in obstacles and 
                new_pos not in visited
            ):
                queue.append(new_pos)
                visited.add(new_pos)
                parent_map[new_pos] = current

    return [] 

# DFS Algorithm
def dfs(start, goal, obstacles, rows, cols):
    stack = [start]
    visited = set([start])
    parent_map = {start: None}

    while stack:
        current = stack.pop()

        if current == goal:
            path = []
            while current:
                if parent_map[current] is not None:
                    direction = (current[0] - parent_map[current][0], current[1] - parent_map[current][1])
                    path.append(direction)
                current = parent_map[current]
            path.reverse()
            return path

        for direction in DIRECTIONS:
            new_pos = (current[0] + direction[0], current[1] + direction[1])

            if (
                0 <= new_pos[0] < rows and 
                0 <= new_pos[1] < cols and 
                new_pos not in obstacles and 
                new_pos not in visited
            ):
                stack.append(new_pos)
                visited.add(new_pos)
                parent_map[new_pos] = current

    return []  

# IDS Algorithm
def ids(start, goal, obstacles, rows, cols):
    def dls(node, depth, visited, parent_map):
        if depth == 0:
            return [] if node != goal else [goal]
        if node in visited:
            return []
        visited.add(node)

        for direction in DIRECTIONS:
            new_pos = (node[0] + direction[0], node[1] + direction[1])

            if (
                0 <= new_pos[0] < rows and 
                0 <= new_pos[1] < cols and 
                new_pos not in obstacles
            ):
                parent_map[new_pos] = node
                path = dls(new_pos, depth - 1, visited, parent_map)
                if path:
                    return [node] + path
        visited.remove(node)
        return []

    depth = 0
    while True:
        path = dls(start, depth, set(), {start: None})
        if path:
            path = [(path[i][0] - path[i-1][0], path[i][1] - path[i-1][1]) for i in range(1, len(path))]
            return path
        depth += 1

# UCS Algorithm
def ucs(start, goal, obstacles, rows, cols):
    pq = [(0, start)]
    visited = set([start])
    parent_map = {start: None}
    cost = {start: 0}

    while pq:
        current_cost, current = heapq.heappop(pq)

        if current == goal:
            path = []
            while current:
                if parent_map[current] is not None:
                    direction = (current[0] - parent_map[current][0], current[1] - parent_map[current][1])
                    path.append(direction)
                current = parent_map[current]
            path.reverse()
            return path

        for direction in DIRECTIONS:
            new_pos = (current[0] + direction[0], current[1] + direction[1])
            new_cost = current_cost + 1

            if (
                0 <= new_pos[0] < rows and 
                0 <= new_pos[1] < cols and 
                new_pos not in obstacles and 
                (new_pos not in cost or new_cost < cost[new_pos])
            ):
                heapq.heappush(pq, (new_cost, new_pos))
                cost[new_pos] = new_cost
                parent_map[new_pos] = current
                visited.add(new_pos)

    return []  

# Greedy Best First Search Algorithm
def greedy_bfs(start, goal, obstacles, rows, cols):
    def heuristic(pos, goal):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    pq = [(heuristic(start, goal), start)]
    visited = set([start])
    parent_map = {start: None}

    while pq:
        _, current = heapq.heappop(pq)

        if current == goal:
            path = []
            while current:
                if parent_map[current] is not None:
                    direction = (current[0] - parent_map[current][0], current[1] - parent_map[current][1])
                    path.append(direction)
                current = parent_map[current]
            path.reverse()
            return path

        for direction in DIRECTIONS:
            new_pos = (current[0] + direction[0], current[1] + direction[1])

            if (
                0 <= new_pos[0] < rows and 
                0 <= new_pos[1] < cols and 
                new_pos not in obstacles and 
                new_pos not in visited
            ):
                heapq.heappush(pq, (heuristic(new_pos, goal), new_pos))
                parent_map[new_pos] = current
                visited.add(new_pos)

    return []  

# A* Search Algorithm
def astar(start, goal, obstacles, rows, cols):
    def heuristic(pos, goal):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    pq = [(heuristic(start, goal), 0, start)]
    visited = set([start])
    parent_map = {start: None}
    cost = {start: 0}

    while pq:
        _, current_cost, current = heapq.heappop(pq)

        if current == goal:
            path = []
            while current:
                if parent_map[current] is not None:
                    direction = (current[0] - parent_map[current][0], current[1] - parent_map[current][1])
                    path.append(direction)
                current = parent_map[current]
            path.reverse()
            return path

        for direction in DIRECTIONS:
            new_pos = (current[0] + direction[0], current[1] + direction[1])
            new_cost = current_cost + 1

            if (
                0 <= new_pos[0] < rows and 
                0 <= new_pos[1] < cols and 
                new_pos not in obstacles and 
                (new_pos not in cost or new_cost < cost[new_pos])
            ):
                heapq.heappush(pq, (new_cost + heuristic(new_pos, goal), new_cost, new_pos))
                cost[new_pos] = new_cost
                parent_map[new_pos] = current
                visited.add(new_pos)

    return []  
