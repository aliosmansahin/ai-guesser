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

[TR]
Fonksiyon 2 parametre alacak: cells ve answer,
cells hücrelerin boyalı olması veya olmaması durumunu tutuyor,
eğer boyalısa True, değilse False yani.

Bir hücrenin durumuna cells[y, x] diyerek erişebilirsin
(x: x koordinatında tam sayı, y: y koordinatında tam sayı).
Ben kodda x ve y de 28 kare olacak şekilde gösteriyorum,
yani max 27 diyerek alabilirsin. 28 yaparsan hata alırsın.

--------

answer ise o verinin hangi sayı olduğunu tutuyor.
Bunu da dosyanın en başına koyabilirsin.

--------

Senden kaydetmeyi 'answers' klasörü içine yapmanı istiyorum.
Dosya isimleri çok önemli değil ama 'case_[index].txt' diyebilirsin.
Buradaki index uygun bir dosya ismi olması için yani:

index_0.txt
index_1.txt

gibi. Buradaki uygun ismi while içinde dosyanın olup olmaması
durumunu kontrol ederek halledebilirsin.

---------

Dosyaya verileri şu şekilde kaydetmeni istiyorum:
En başa answer= şeklinde yazabilirsin.

Sonrasında ise y,x=(1 veya 0) şeklinde yazabilirsin.
x ve y ise koordinatlar olacak.

Örnek olarak:

answer=3
0,0=1
0,1=1
0,2=1

diye devam eder.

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