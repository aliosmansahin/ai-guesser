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
from tkinter import ttk

import numpy as np

from typing import Callable

if __name__ == "__main__":
    print("Run main.py")
    exit()

class Window:
    root: tk.Tk = None
    width, height = 480, 480
    extra = 120 # This space is for buttons, texts, etc...
    canvas: tk.Canvas = None
    grid_x, grid_y = 28, 28
    cells: np.ndarray = None
    painting: bool = False
    action_frame: tk.Frame = None
    clear_button: tk.Button = None
    answer_entry: tk.Entry = None
    save_button: tk.Button = None
    save_canvas_with_answer_func: Callable[[np.ndarray, int], None] = None
    guess_button: tk.Button = None
    guess_number_func: Callable[[np.ndarray], int] = None
    train_button: tk.Button = None
    train_ai_with_data_func: Callable[[], None] = None
    save_train_button: tk.Button = None
    save_train_func: Callable[[], bool] = None
    load_last_train_button: tk.Button = None
    load_last_train_func: Callable[[], bool] = None
    last_selected_grid_x, last_selected_grid_y = None, None

    @staticmethod
    def CreateWindow(save_canvas_with_answer_callback: Callable[[np.ndarray, int, int, int], None], custom_files_list_getter_callback: Callable[[], None], train_ai_with_data_callback: Callable[[], None], guess_number_callback: Callable[[np.ndarray], int], save_train_callback: Callable[[], bool], load_last_train_callback: Callable[[], bool]):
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

        # Container For Actions #
        Window.action_frame = tk.Frame(Window.root)
        Window.action_frame.grid(row=0, column=1, sticky="nsew")
        Window.root.columnconfigure(1, weight=1)

        # Clear Button #
        panel_label = ttk.Label(Window.action_frame, text="Panel")
        panel_label.pack(anchor="w", padx=5)

        Window.clear_button = tk.Button(Window.action_frame, text="Clear", command=Window.OnClearButtonClicked)
        Window.clear_button.pack(fill="x")

        separator_clear = ttk.Separator(Window.action_frame, orient="horizontal")
        separator_clear.pack(fill="x", pady=5)

        # Create Answer Fields #
        answer_label = ttk.Label(Window.action_frame, text="Right Answer")
        answer_label.pack(anchor="w", padx=5)

        entry_vcmd = Window.root.register(Window.ValidateSaveAnswerText)
        Window.answer_entry = tk.Entry(Window.action_frame, bg="gray", validate="key", validatecommand=(entry_vcmd, "%P"))
        Window.answer_entry.pack(fill="x", padx=2)

        Window.save_canvas_with_answer_func = save_canvas_with_answer_callback
        Window.save_button = tk.Button(Window.action_frame, text="Save Answer", command=Window.OnSaveButtonClick, state="disabled")
        Window.save_button.pack(fill="x")

        separator_answer = ttk.Separator(Window.action_frame, orient="horizontal")
        separator_answer.pack(fill="x", pady=5)

        # AI Training Fields #
        training_label = ttk.Label(Window.action_frame, text="Training")
        training_label.pack(anchor="w", padx=5)

        Window.train_ai_with_data_func = train_ai_with_data_callback
        Window.custom_files_list_getter_func = custom_files_list_getter_callback
        Window.train_button = tk.Button(Window.action_frame, text="Train AI", command=Window.OnTrainButtonClick)
        Window.train_button.pack(fill="x")

        Window.save_train_func = save_train_callback
        Window.save_train_button = tk.Button(Window.action_frame, text="Save This Train", command=Window.OnSaveThisTrainButtonClick)
        Window.save_train_button.pack(fill="x")

        Window.load_last_train_func = load_last_train_callback
        Window.load_last_train_button = tk.Button(Window.action_frame, text="Load Last Train", command=Window.OnLoadLastTrainButtonClick)
        Window.load_last_train_button.pack(fill="x")

        separator_training = ttk.Separator(Window.action_frame, orient="horizontal")
        separator_training.pack(fill="x", pady=5)

        # AI Guesser Fields #
        prediction_label = ttk.Label(Window.action_frame, text="Prediction")
        prediction_label.pack(anchor="w", padx=5)

        Window.guess_number_func = guess_number_callback
        Window.guess_button = tk.Button(Window.action_frame, text="Guess Number", command=Window.OnGuessButtonClick)
        Window.guess_button.pack(fill="x")

        Window.guess_result_label = tk.Label(Window.action_frame, text="")
        Window.guess_result_label.pack(anchor="w", padx=5)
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

        Window.HandleFillingCell(event.x, event.y)

    @staticmethod
    def OnReleaseMouseLeft(event: tk.Event) -> object:
        Window.last_selected_grid_x = None
        Window.last_selected_grid_y = None

        Window.painting = False

    @staticmethod
    def OnDragMouse(event: tk.Event) -> object:
        if Window.painting == False:
            return
        
        Window.HandleFillingCell(event.x, event.y)

    @staticmethod
    def HandleFillingCell(mouse_x, mouse_y):
        # Calculate cell position from mouse position, then update cell status #
        grid_width, grid_height = Window.width // Window.grid_x, Window.height // Window.grid_y

        x_in_grid, y_in_grid = mouse_x // grid_width, mouse_y // grid_height

        if not (x_in_grid < Window.grid_x and y_in_grid < Window.grid_y and x_in_grid >= 0 and y_in_grid >= 0):
            return
        
        Window.ApplyBresenham(x_in_grid, y_in_grid, grid_width, grid_height)
    
    @staticmethod
    def AddCell(x_pos_grid: int, y_pos_grid: int, grid_width: int, grid_height: int):
        Window.cells[y_pos_grid, x_pos_grid] = True

        # Calculate boundries of rectangle #
        x0, y0 = x_pos_grid * grid_width, y_pos_grid * grid_height
        x1, y1 = x0 + grid_width, y0 + grid_height

        Window.canvas.create_rectangle(x0, y0, x1, y1, fill="white", outline="white", tags="cell")

    @staticmethod
    def OnClearButtonClicked():
        Window.cells = np.zeros((Window.grid_x, Window.grid_y), dtype=bool)
        Window.canvas.delete("cell")

    @staticmethod
    def OnSaveButtonClick():
        try:
            answerStr = Window.answer_entry.get()
            answer = int(answerStr)

            Window.save_canvas_with_answer_func(Window.cells, answer, Window.grid_x, Window.grid_y)
        except:
            print("Error saving data with answer")

    @staticmethod
    def OnTrainButtonClick():
        Window.train_ai_with_data_func(Window.custom_files_list_getter_func)

    @staticmethod
    def OnGuessButtonClick():
        result: int = Window.guess_number_func(Window.cells)

        if result == -1:
            print("Failed")
            return

        print(f"Guessed: {result}")

        Window.guess_result_label.config(text=f"Guessed: {result}")

    @staticmethod
    def OnSaveThisTrainButtonClick():
        Window.save_train_func()

    @staticmethod
    def OnLoadLastTrainButtonClick():
        Window.load_last_train_func()

    @staticmethod
    def ValidateSaveAnswerText(answerToValidate: str):
        if answerToValidate == "":
            Window.save_button.config(state="disabled")
            return True
        
        if answerToValidate.isdigit() and len(answerToValidate) == 1:
            Window.save_button.config(state="active")
            return True
        
        if len(answerToValidate) <= 1:
            Window.save_button.config(state="disabled")
        
        return False
    
    def ApplyBresenham(current_grid_x: int, current_grid_y: int, grid_width: int, grid_height: int):
        if Window.last_selected_grid_x is None:
            Window.last_selected_grid_x = current_grid_x
            Window.last_selected_grid_y = current_grid_y

        # Bresenham Algorithm #
        x0, y0 = Window.last_selected_grid_x, Window.last_selected_grid_y
        x1, y1 = current_grid_x, current_grid_y

        dx = abs(x1 - x0)
        dy = abs(y1 - y0)

        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy

        while True:
            Window.AddCell(x0, y0, grid_width, grid_height)

            if x0 == x1 and y0 == y1:
                break

            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy
        
        Window.last_selected_grid_x, Window.last_selected_grid_y = current_grid_x, current_grid_y

        