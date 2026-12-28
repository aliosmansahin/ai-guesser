"""

2026-07-19
Created by Ali Osman ŞAHİN

@Brief
[EN]
This file stores the function for saving canvas grid with answer to train AI in the future.

[TR]
Bu dosya, tuvaldeki çizimi cevabıyla beraber gelecekte yapay zekayı eğitmek için kaydedecek fonksiyonu içerir.

"""

"""

File Format:

<answer>(first line)
<x> <y> <state>(all pixels)
3
0 0 1
0 1 1
0 2 1

"""

import numpy as np
from pathlib import Path

if __name__ == "__main__":
    print("Run main.py")
    exit()

def GetAvailableFileName():
    id = 0

    while True:
        filePath = Path("answers/case_" + str(id) + ".txt")

        # Checks if the path exists AND is a regular file (not a directory)
        if filePath.is_file():
            id += 1
        else:
            break

    return "answers/case_" + str(id) + ".txt"

def SaveDataWithAnswer(cells: np.ndarray, answer: int, x_grid_size: int, y_grid_size: int):
    # Ensure folder existance
    Path("answers/").mkdir(parents=True, exist_ok=True)

    with open(GetAvailableFileName(), "w") as file:
        file.write(f"{answer}\n")

        for y in range(y_grid_size):
            for x in range(x_grid_size):
                state = int(cells[y, x])
                file.write(f"{x} {y} {state}\n")

def GetAnswerFilesList():
    folder = Path("answers/")

    if not folder.exists():
        return []

    files = [(folder.name + "/" + f.name) for f in folder.iterdir() if f.is_file()]

    return files