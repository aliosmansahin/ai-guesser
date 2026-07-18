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

if __name__ == "__main__":
    print("Run main.py")
    exit()

class Window:
    root: tk.Tk = None
    width, height = 480, 480
    extra = 120 # This space is for buttons, texts, etc...
    canvas: tk.Canvas = None
    grid_x, grid_y = 24, 24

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
        Window.canvas.grid(row=10, column=10, sticky="nsew", padx=0, pady=0)

        Window.DrawGridLines()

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
