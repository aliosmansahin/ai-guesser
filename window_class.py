"""

2026-07-18
Created by Ali Osman ŞAHİN

@Brief
[EN]
This file stores the window class.

[TR]
Bu dosya pencere sınıfını içerir.

"""

import tkinter as tk
import numpy as np

if __name__ == "__main__":
    print("Run main.py")
    exit()

class Window:
    root: tk.Tk = None
    width, height = 480, 480
    extra = 120 # This space is for buttons, texts, etc...
    canvas: tk.Canvas = None
    grid_x, grid_y = 24, 24
    cells: np.ndarray = None
    painting: bool = False
    clear_button: tk.Button = None
    action_frame: tk.Frame = None

    @staticmethod
    def CreateWindow():
        Window.root = tk.Tk()

        # Calculate initial position of window to center
        center_x = (Window.root.winfo_screenwidth() // 2) - ((Window.width + Window.extra) // 2)
        center_y = (Window.root.winfo_screenheight() // 2) - (Window.height // 2)

        # Configure Window #
        Window.root.title("Number Guesser")
        Window.root.minsize(width=Window.width+Window.extra, height=Window.height)
        Window.root.geometry(newGeometry=f"{Window.width+Window.extra}x{Window.height}+{center_x}+{center_y}")

        # Add Drawing Canvas #
        Window.canvas = tk.Canvas(Window.root, bg="black", width=Window.width, height=Window.height, highlightthickness=0, bd=0)
        Window.canvas.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)

        Window.DrawGridLines()

        # Initialize cells as matrix [x, y] = False #
        Window.cells = np.zeros((Window.grid_x, Window.grid_y), dtype=bool)

        # Bind callback functions to handle painting #
        Window.canvas.bind("<Button-1>", Window.OnClickMouseLeft)
        Window.canvas.bind("<ButtonRelease-1>", Window.OnReleaseMouseLeft)
        Window.canvas.bind("<Motion>", Window.OnDragMouse)

        Window.action_frame = tk.Frame(Window.root, bg="red")
        Window.action_frame.grid(row=0, column=1, sticky="nsew")
        Window.root.columnconfigure(1, weight=1)

        Window.clear_button = tk.Button(Window.action_frame, text="Clear", command=Window.OnClearButtonClicked)
        Window.clear_button.pack(fill="x")

    @staticmethod
    def MainLoop():

        Window.root.mainloop()

    @staticmethod
    def DrawGridLines():
        grid_width = Window.width // Window.grid_x
        for x in range(1, Window.grid_x):
            Window.canvas.create_line(x * grid_width, 0, x * grid_width, Window.height, fill="#505050")

        grid_height = Window.height // Window.grid_y
        for y in range(1, Window.grid_y):
            Window.canvas.create_line(0, y * grid_height, Window.width, y * grid_height, fill="#505050")

    @staticmethod
    def OnClickMouseLeft(event: tk.Event) -> object:
        Window.painting = True

    @staticmethod
    def OnReleaseMouseLeft(event: tk.Event) -> object:
        Window.painting = False

    @staticmethod
    def OnDragMouse(event: tk.Event) -> object:
        if Window.painting == False:
            return

        # Calculate cell position from mouse position, then update cell status #
        click_x, click_y = event.x, event.y

        grid_width, grid_height = Window.width // Window.grid_x, Window.height // Window.grid_y

        x_in_grid, y_in_grid = click_x // grid_width, click_y // grid_height

        if not (x_in_grid < Window.grid_x and y_in_grid < Window.grid_y):
            return

        Window.cells[x_in_grid, y_in_grid] = True

        # Calculate boundries of rectangle #
        x0, y0 = x_in_grid * grid_width, y_in_grid * grid_height
        x1, y1 = x0 + grid_width, y0 + grid_height

        Window.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="white", tags="cell")

    @staticmethod
    def OnClearButtonClicked():
        Window.cells = np.zeros((Window.grid_x, Window.grid_y), dtype=bool)
        Window.canvas.delete("cell")