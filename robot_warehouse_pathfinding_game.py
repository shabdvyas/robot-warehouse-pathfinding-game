"""Robot Warehouse Pathfinding Game

Route delivery robots through warehouse aisles using BFS pathfinding to fulfil orders.
Stdlib only. Run directly for a seeded autoplay demo.
"""
import math, random
from dataclasses import dataclass, field


W, H = 18, 10
HERO, GOAL, HAZARD, COLLECT = "R", "G", "#", "o"

def make_board(rng):
    board = [["."] * W for _ in range(H)]
    for _ in range(22):
        board[rng.randrange(H)][rng.randrange(W)] = HAZARD
    for _ in range(8):
        board[rng.randrange(H)][rng.randrange(W)] = COLLECT
    board[0][0] = HERO; board[H-1][W-1] = GOAL
    return board

def neighbours(x, y):
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        nx, ny = x + dx, y + dy
        if 0 <= nx < W and 0 <= ny < H: yield nx, ny

def find_path(board):
    """BFS autoplay solver that avoids hazards."""
    from collections import deque
    start, goal = (0, 0), (W-1, H-1)
    queue, seen = deque([start]), {start: None}
    while queue:
        x, y = queue.popleft()
        if (x, y) == goal: break
        for nx, ny in neighbours(x, y):
            if (nx, ny) not in seen and board[ny][nx] != HAZARD:
                seen[(nx, ny)] = (x, y); queue.append((nx, ny))
    if goal not in seen: return []
    path, cur = [], goal
    while cur: path.append(cur); cur = seen[cur]
    return path[::-1]

def render(board, pos, trail):
    for y in range(H):
        row = ""
        for x in range(W):
            if (x, y) == pos: row += HERO
            elif (x, y) in trail: row += "+"
            else: row += board[y][x]
        print(row)

def main():
    print("Robot Warehouse Pathfinding Game - autoplay demo\n")
    for attempt in range(1, 6):
        rng = random.Random(100 + attempt)
        board = make_board(rng)
        path = find_path(board)
        if path: break
        print(f"Board {attempt} had no safe route, regenerating...")
    if not path:
        print("No safe route found."); return
    collected = sum(1 for x, y in path if board[y][x] == COLLECT)
    print(f"Safe route found: {len(path)-1} steps, collects {collected} bonus items.\n")
    render(board, path[-1], set(path))
    score = max(0, 500 - (len(path)-1) * 8 + collected * 40)
    print(f"\nReached the goal! Steps {len(path)-1}, bonus {collected}, score {score}")


STRATEGY_TIPS = [
    "Watch the trend, not just one round: patterns beat luck.",
    "Keep a reserve for emergencies instead of spending everything.",
    "Upgrade early when you can afford it; small gains compound.",
    "When pressure rises, protect safety before chasing score.",
    "Review the final report and change one decision next run.",
]

def difficulty_curve(rounds=10):
    """Return a simple rising difficulty curve for planning."""
    curve = []
    for r in range(1, rounds + 1):
        curve.append(round(1.0 + 0.18 * r + 0.012 * r * r, 2))
    return curve

def print_strategy_tips():
    print("\nStrategy tips:")
    for i, tip in enumerate(STRATEGY_TIPS, 1):
        print(f"  {i}. {tip}")
    print("Difficulty curve:", difficulty_curve())

if __name__ == "__main__":
    main()
    print_strategy_tips()
