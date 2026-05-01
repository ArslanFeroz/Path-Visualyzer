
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
        self.visited_nodes = set()
        self.costs_generated = False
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
                    color = "#ffd600"  # final path
                elif (r, c) in self.visited_nodes:
                    color = "#3a4452"  # soft visited tone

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

        self.visited_nodes = set()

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
        self.visited_nodes = set()
        if algo in ["BFS", "DFS"]:

            if algo == "BFS":
                path, self.visited_nodes = BFS(self.grid_data, self.rows, self.cols,
                           self.start_node, self.goal_node)
            else:
                path, self.visited_nodes = DFS(self.grid_data, self.rows, self.cols,
                           self.start_node, self.goal_node)

        else:

            # self.generate_weighted_grid()
            if not self.costs_generated:
                self.generate_weighted_grid()
                self.costs_generated = True

            else:
                # Ask user if they want new costs
                answer = messagebox.askyesno(
                    "Generate Costs",
                    "Do you want to generate new random costs?"
                )

                if answer:
                    self.generate_weighted_grid()

            if algo == "UCS":
                from Searches.Searches import UCS
                path, self.cost_weight, self.visited_nodes = UCS(self.weighted_grid, self.rows, self.cols,
                           self.start_node, self.goal_node)

            elif algo == "A*_Manhattan":
                from Searches.Searches import A_man
                path, self.cost_weight, self.visited_nodes = A_man(self.weighted_grid, self.rows, self.cols, self.start_node, self.goal_node)

            elif algo == "A*_Euclidean":
                from Searches.Searches import A_man
                path, self.cost_weight, self.visited_nodes = A_man(self.weighted_grid, self.rows, self.cols, self.start_node, self.goal_node)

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
        self.visited_nodes = set()

    def clear_grid(self):
        self.grid_data = [[0]*self.cols for _ in range(self.rows)]
        self.weighted_grid = [[[0,1,0] for _ in range(self.cols)] for _ in range(self.rows)]
        self.selection_mode.set("Block")
        self.selected_algo.set("BFS")
        self.visited_nodes = set()
        self.costs_generated = False
        self.start_node = None
        self.goal_node = None
        self.path = []
        self.draw_grid()


# =========================================================
if __name__ == "__main__":
    root = tk.Tk()
    PathfindingGUI(root)
    root.mainloop()
