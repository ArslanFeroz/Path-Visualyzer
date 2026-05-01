from pydoc import visiblename
from signal import valid_signals

from Data_Structures.Stack import Stack, sNode
from Data_Structures.Queue import Queue, qNode
from Data_Structures.pQueue import pQueue, pNode

from math import sqrt

def BFS(grid, rows, cols, start, goal):
    queue = Queue()
    visited = set()

    queue.enqueue((start, [start]))

    while queue.head is not None:
        node, path = queue.dequeue()
        if node == goal:
            return path, visited

        visited.add(node)
        r, c = node

        # directions: up, down, right, left
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != 1 and (nr, nc) not in visited:
                    queue.enqueue(((nr, nc), path + [(nr, nc)]))
                    visited.add((nr, nc))  # mark as visited immediately

    return None, visited


def DFS(grid, rows, cols, start, goal):
    stack = Stack()
    visited = set()

    stack.push((start, [start]))

    while stack.head is not None:
        node, path = stack.pop()
        if node == goal:
            return path, visited

        visited.add(node)
        r, c = node

        # directions: up, down, right, left
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc] != 1 and (nr, nc) not in visited:
                    stack.push(((nr, nc), path + [(nr, nc)]))
                    visited.add((nr, nc))  # mark as visited immediately

    return None, visited




 # --------------- Heuristic functions ---------------------

def hero_manhattan(grid, rows, cols, goal):
    for r in range(rows):
        for c in range(cols):
            if grid[r][c][0] == 0:  # not blocked
                grid[r][c][2] = abs(r - goal[0]) + abs(c - goal[1])
            else:
                grid[r][c][2] = 0


def hero_euclidean(grid, rows, cols, goal):
    for r in range(rows):
        for c in range(cols):
            if grid[r][c][0] == 0:
                grid[r][c][2] = sqrt((r - goal[0])**2 + (c - goal[1])**2)
            else:
                grid[r][c][2] = 0


# -------------------- Searches ------------------

def UCS(grid, rows, cols, start, goal):
    pQ = pQueue()
    visited = set()

    # pushing the start node
    pQ.eneque([0, (start, [start])])

    while not pQ.isempty():
        # dequeue
        cost, node_path = pQ.dequeue()
        node, path = node_path



        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            print(path ," ", cost)
            return path, cost, visited

        r, c = node
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        for dr, dc in directions:
            nr , nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc][0] != 1 and (nr, nc) not in visited:
                    new_cost = cost + grid[nr][nc][1]
                    pQ.eneque([new_cost, ((nr, nc), path + [(nr, nc)])])
                    # visited.add((nr, nc))  # mark as visited immediately

    return  None, 0, visited


def A_man(grid, rows, cols, start, goal):
    # calculating the heruistic valus
    hero_manhattan(grid, rows, cols, goal)

    pQ = pQueue()
    visited = set()
    cost_so_far = {}  # track best g(n) for each node
    r, c = start
    pQ.eneque([grid[r][c][1] + grid[r][c][2], [start, grid[r][c][1], [start]]])

    while not pQ.isempty():
        hero_cost, data = pQ.dequeue()
        node, cost, path = data
        r, c = node

        visited.add(node)

        # If we have already a better cost, skip
        if node in cost_so_far and cost >= cost_so_far[node]:
            continue
        cost_so_far[node] = cost

        if node == goal:
            return path, cost, visited


        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc][0] != 1:
                    new_cost = cost + grid[nr][nc][1]
                    pQ.eneque([new_cost + grid[nr][nc][2], [(nr,nc), new_cost, path + [(nr,nc)]]])

    return None, 0, visited


def A_Euc(grid, rows, cols, start, goal):
    # calculating the heruistic valus
    hero_euclidean(grid, rows, cols, goal)

    pQ = pQueue()
    visited = set()
    cost_so_far = {}  # track best g(n) for each node
    r, c = start
    pQ.eneque([grid[r][c][1] + grid[r][c][2], [start, grid[r][c][1], [start]]])

    while not pQ.isempty():
        hero_cost, data = pQ.dequeue()
        node, cost, path = data
        r, c = node
        visited.add(node)
        # If we have already a better cost, skip
        if node in cost_so_far and cost >= cost_so_far[node]:
            continue
        cost_so_far[node] = cost

        if node == goal:
            return path, cost, visited


        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if grid[nr][nc][0] != 1:
                    new_cost = cost + grid[nr][nc][1]
                    pQ.eneque([new_cost + grid[nr][nc][2], [(nr,nc), new_cost, path + [(nr,nc)]]])

    return None, 0, visited





