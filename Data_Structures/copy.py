import tkinter as tk
from random import randint
from tkinter import messagebox
from Searches.Searches import BFS  # your BFS function
from Searches.Searches import DFS  # your BFS function

class PathfindingGUI:
    def __init__(self, root, rows=20, cols=20):
        self.root = root
        self.root.title("Path Finder")

        # Grid Constraints
        self.rows = max(10, min(rows, 50))
        self.cols = max(10, min(cols, 50))
        self.cell_size = 25

        # Internal Representation: 0=free, 1=blocked
        self.grid_data = [[0 for _ in range(self.cols)] for _ in range(self.rows)]

        self.start_node = None
        self.goal_node = None
        self.selection_mode = tk.StringVar(value="Block")
        self.selected_algo = tk.StringVar(value="BFS")

        # Path overlay
        self.path = []

        # Mouse drag state
        self.mouse_held = False

        self.setup_widgets()
        self.draw_grid()

    # ---------------- WIDGETS ----------------
    def setup_widgets(self):
        # Sidebar
        self.sidebar = tk.Frame(self.root, padx=10, pady=10)
        self.sidebar.pack(side=tk.RIGHT, fill=tk.Y)

        # Configuration
        tk.Label(self.sidebar, text="Configuration", font=('Arial', 10, 'bold')).pack()
        for mode in ["Block", "Start", "Goal"]:
            tk.Radiobutton(self.sidebar, text=mode, variable=self.selection_mode, value=mode).pack(anchor=tk.W)

        # Algorithms
        tk.Label(self.sidebar, text="\nAlgorithms", font=('Arial', 10, 'bold')).pack()
        for algo in ["BFS", "DFS", "UCS", "A*"]:  # extend DFS/UCS/A* later
            tk.Radiobutton(self.sidebar, text=algo, variable=self.selected_algo, value=algo).pack(anchor=tk.W)

        # Buttons
        tk.Button(self.sidebar, text="RUN SEARCH", command=self.run_search, bg="green", fg="white", width=15).pack(
            pady=10)
        tk.Button(self.sidebar, text="RESET PATH", command=self.reset_path, width=15).pack()
        tk.Button(self.sidebar, text="CLEAR GRID", command=self.clear_grid, width=15).pack(pady=5)

        self.cost_label = tk.Label(self.sidebar, text="\nPath Cost: 0", fg="blue")
        self.cost_label.pack()

        # Canvas
        self.canvas = tk.Canvas(self.root, width=self.cols * self.cell_size, height=self.rows * self.cell_size,
                                bg="white")
        self.canvas.pack(side=tk.LEFT, padx=10, pady=10)

        # Mouse bindings
        self.canvas.bind("<ButtonPress-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.draw_drag)
        self.canvas.bind("<ButtonRelease-1>", self.stop_draw)

    # ---------------- DRAWING ----------------
    def start_draw(self, event):
        self.mouse_held = True
        self.handle_click(event)

    def draw_drag(self, event):
        if self.mouse_held:
            self.handle_click(event)

    def stop_draw(self, event):
        self.mouse_held = False

    def draw_grid(self):
        self.canvas.delete("all")
        for r in range(self.rows):
            for c in range(self.cols):
                x1, y1 = c * self.cell_size, r * self.cell_size
                x2, y2 = x1 + self.cell_size, y1 + self.cell_size

                color = "white"
                if self.grid_data[r][c] == 1:
                    color = "black"
                if (r, c) == self.start_node:
                    color = "green"
                elif (r, c) == self.goal_node:
                    color = "red"
                elif (r, c) in self.path:
                    color = "yellow"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#d3d3d3")
    # def draw_grid(self):
    #     self.canvas.delete("all")
    #     for r in range(self.rows):
    #         for c in range(self.cols):
    #             x1, y1 = c * self.cell_size, r * self.cell_size
    #             x2, y2 = x1 + self.cell_size, y1 + self.cell_size
    #
    #             # Unpack cell: (value, cost)
    #             cell_value, cell_cost = self.grid_data[r][c]
    #
    #             # Determine rectangle color
    #             if (r, c) == self.start_node:
    #                 color = "green"
    #             elif (r, c) == self.goal_node:
    #                 color = "red"
    #             elif (r, c) in self.path:
    #                 color = "yellow"
    #             elif cell_value == 1:  # blocked
    #                 color = "black"
    #             else:
    #                 # Free cell: color gradient based oan cost
    #                 shade = 255 - (cell_cost * 20)  # adjust multiplier as needed
    #                 shade = max(0, min(255, shade))
    #                 color = f'#{shade:02x}{shade:02x}ff'  # bluish gradient
    #
    #             # Draw rectangle
    #             self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#d3d3d3")
    #
    #             # Draw cost only for free cells
    #             if cell_value == 0:
    #                 self.canvas.create_text(
    #                     x1 + self.cell_size / 2,
    #                     y1 + self.cell_size / 2,
    #                     text=str(cell_cost),
    #                     fill="black"
    #                 )

    def handle_click(self, event):
        col = event.x // self.cell_size
        row = event.y // self.cell_size

        if 0 <= row < self.rows and 0 <= col < self.cols:
            mode = self.selection_mode.get()

            if mode == "Block":
                if (row, col) != self.start_node and (row, col) != self.goal_node:
                    if self.grid_data[row][col] == 0:
                        self.grid_data[row][col] = 1

            elif mode == "Start":
                self.start_node = (row, col)
                self.grid_data[row][col] = 0

            elif mode == "Goal":
                self.goal_node = (row, col)
                self.grid_data[row][col] = 0

            self.path = []  # clear old path on editing
            self.draw_grid()

    # ---------------- BUTTONS ----------------
    def reset_path(self):
        self.path = []
        self.draw_grid()
        self.cost_label.config(text="Path Cost: 0")

    def clear_grid(self):
        self.grid_data = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.start_node = None
        self.goal_node = None
        self.path = []
        self.draw_grid()
        self.cost_label.config(text="Path Cost: 0")

    # ---------------- SEARCH ----------------
    def run_search(self):
        if not self.start_node or not self.goal_node:
            messagebox.showwarning("Error", "Please set both a Start and a Goal node.")
            return

        algo = self.selected_algo.get()
        start = self.start_node
        goal = self.goal_node

        print("Select algo ", algo)

        if algo == "BFS":
            path = BFS(self.grid_data, self.rows, self.cols, start, goal)
        elif algo == "DFS":
            path = DFS(self.grid_data, self.rows, self.cols, start, goal)
        else:
            path = None

        if path:
            self.path = path
            self.cost_label.config(text=f"Path Cost: {len(path)-1}")
            print("Path found:", path)
        else:
            self.path = []
            self.cost_label.config(text="Path Cost: 0")
            print("No path found")

        self.draw_grid()


# ------------------- RUN -------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = PathfindingGUI(root)
    root.mainloop()











import tkinter as tk
from random import randint
from tkinter import messagebox
from math import sqrt

from Searches.Searches import BFS, DFS



class PathfindingGUI:
    def __init__(self, root, rows=20, cols=20):
        self.root = root
        self.root.title("AI Pathfinding Visualizer")

        self.rows = rows
        self.cols = cols
        self.cell_size = 28

        # NORMAL GRID (for BFS & DFS)
        self.grid_data = [[0 for _ in range(cols)] for _ in range(rows)]

        # WEIGHTED GRID [blocked, cost, heuristic]
        self.weighted_grid = [[[0, 1, 0] for _ in range(cols)] for _ in range(rows)]

        self.start_node = None
        self.goal_node = None
        self.path = []
        self.cost_weight = 0
        self.selection_mode = tk.StringVar(value="Block")
        self.selected_algo = tk.StringVar(value="BFS")

        self.setup_widgets()
        self.draw_grid()

    # =========================================================
    def setup_widgets(self):

        self.root.configure(bg="#121417")

        sidebar = tk.Frame(self.root, bg="#1b1f24", padx=12, pady=12)
        sidebar.pack(side=tk.RIGHT, fill=tk.Y)

        tk.Label(sidebar, text="PATHFINDER", fg="#00ffe1",
                 bg="#1b1f24", font=("Consolas", 16, "bold")).pack(pady=10)

        tk.Label(sidebar, text="Draw Mode", fg="white", bg="#1b1f24").pack(anchor=tk.W)

        for mode in ["Block", "Start", "Goal"]:
            tk.Radiobutton(sidebar, text=mode, variable=self.selection_mode,
                           value=mode, bg="#1b1f24", fg="white",
                           selectcolor="#2a3138").pack(anchor=tk.W)

        tk.Label(sidebar, text="\nAlgorithms", fg="white", bg="#1b1f24").pack(anchor=tk.W)

        algos = ["BFS", "DFS", "UCS", "A*_Manhattan", "A*_Euclidean"]
        for a in algos:
            tk.Radiobutton(sidebar, text=a, variable=self.selected_algo, value=a,
                           bg="#1b1f24", fg="#00d9ff",
                           selectcolor="#2a3138").pack(anchor=tk.W)

        tk.Button(sidebar, text="RUN", command=self.run_search,
                  bg="#00c853", fg="black", width=18).pack(pady=15)

        tk.Button(sidebar, text="RESET PATH", command=self.reset_path,
                  bg="#ff9800", width=18).pack()

        tk.Button(sidebar, text="CLEAR GRID", command=self.clear_grid,
                  bg="#e53935", fg="white", width=18).pack(pady=5)

        self.cost_label = tk.Label(sidebar, text="Cost: 0",
                                   fg="#00ffe1", bg="#1b1f24",
                                   font=("Consolas", 11))
        self.cost_label.pack(pady=15)

        self.canvas = tk.Canvas(self.root,
                                width=self.cols * self.cell_size,
                                height=self.rows * self.cell_size,
                                bg="#0e1114",
                                highlightthickness=0)

        self.canvas.pack(side=tk.LEFT, padx=12, pady=12)

        self.canvas.bind("<Button-1>", self.handle_click)
        self.canvas.bind("<B1-Motion>", self.handle_drag)  # smooth block drawing

    # =========================================================
    # COST GENERATION
    # =========================================================
    def generate_weighted_grid(self):

        for r in range(self.rows):
            for c in range(self.cols):

                if self.grid_data[r][c] == 1:
                    self.weighted_grid[r][c] = [1, 0, 0]
                else:
                    # heuristic always reset to 0 here
                    self.weighted_grid[r][c] = [0, randint(1, 9), 0]

        if self.start_node:
            r, c = self.start_node
            self.weighted_grid[r][c][1] = 0

    # =========================================================
    # DRAW
    # =========================================================
    def draw_grid(self):

        self.canvas.delete("all")

        weighted = self.selected_algo.get() not in ["BFS", "DFS"]

        for r in range(self.rows):
            for c in range(self.cols):

                x1 = c * self.cell_size
                y1 = r * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                color = "#1e252b"

                if not weighted:
                    if self.grid_data[r][c] == 1:
                        color = "#2b0f0f"
                else:
                    blocked, cost, h = self.weighted_grid[r][c]
                    if blocked:
                        color = "#2b0f0f"
                    else:
                        color = "#162d3d"

                if (r, c) == self.start_node:
                    color = "#00e676"
                elif (r, c) == self.goal_node:
                    color = "#ff1744"
                elif (r, c) in self.path:
                    color = "#ffd600"

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=color,
                    outline="#0e1114"
                )

                if weighted and self.weighted_grid[r][c][0] == 0:
                    cost = self.weighted_grid[r][c][1]
                    h = self.weighted_grid[r][c][2]
                    self.canvas.create_text(
                        x1 + 14,
                        y1 + 14,
                        text=f"{cost}|{round(h,1)}",
                        fill="white",
                        font=("Consolas", 7)
                    )

    # =========================================================
    def handle_click(self, event):
        self.modify_cell(event)

    def handle_drag(self, event):
        if self.selection_mode.get() == "Block":
            self.modify_cell(event)

    def modify_cell(self, event):

        c = event.x // self.cell_size
        r = event.y // self.cell_size

        if not (0 <= r < self.rows and 0 <= c < self.cols):
            return

        mode = self.selection_mode.get()

        if mode == "Block":
            self.grid_data[r][c] = 1

        elif mode == "Start":
            self.start_node = (r, c)
            self.grid_data[r][c] = 0

        elif mode == "Goal":
            self.goal_node = (r, c)
            self.grid_data[r][c] = 0

        self.path = []
        self.draw_grid()

    # =========================================================
    def run_search(self):

        if not self.start_node or not self.goal_node:
            messagebox.showwarning("Error", "Set start and goal")
            return

        algo = self.selected_algo.get()

        if algo in ["BFS", "DFS"]:

            if algo == "BFS":
                path = BFS(self.grid_data, self.rows, self.cols,
                           self.start_node, self.goal_node)
            else:
                path = DFS(self.grid_data, self.rows, self.cols,
                           self.start_node, self.goal_node)

        else:

            self.generate_weighted_grid()

            if algo == "UCS":
                from Searches.Searches import UCS
                path, self.cost_weight = UCS(self.weighted_grid, self.rows, self.cols,
                           self.start_node, self.goal_node)
                print(path)
                print(self.cost_weight)
            # elif algo == "A*_Manhattan":
            #     fill_manhattan(self.weighted_grid, self.rows,
            #                    self.cols, self.goal_node)
            #     from Searches.Searches import Astar_M
            #     path = Astar_M(self.weighted_grid, self.rows,
            #                    self.cols, self.start_node, self.goal_node)
            #
            # elif algo == "A*_Euclidean":
            #     fill_euclidean(self.weighted_grid, self.rows,
            #                    self.cols, self.goal_node)
            #     from Searches.Searches import Astar_E
            #     path = Astar_E(self.weighted_grid, self.rows,
            #                    self.cols, self.start_node, self.goal_node)

        if path:
            self.path = path
            algo = self.selected_algo.get()
            if algo in ["UCS", "A*_Manhattan", "A*_Euclidean"] and self.cost_weight != 0:

                self.cost_label.config(text=f"Cost: {self.cost_weight}")
            else:
                self.cost_label.config(text=f"Cost: {len(path) - 1}")
        else:
            self.path = []
            self.cost_label.config(text="No Path")

        self.draw_grid()

    # =========================================================
    def reset_path(self):
        self.path = []
        self.cost_weight = 0
        self.draw_grid()

    def clear_grid(self):
        self.grid_data = [[0]*self.cols for _ in range(self.rows)]
        self.weighted_grid = [[[0,1,0] for _ in range(self.cols)] for _ in range(self.rows)]
        self.start_node = None
        self.goal_node = None
        self.path = []
        self.draw_grid()


# =========================================================
if __name__ == "__main__":
    root = tk.Tk()
    PathfindingGUI(root)
    root.mainloop()
