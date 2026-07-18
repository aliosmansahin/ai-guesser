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

Bir hücrenin durumuna cells[x, y] diyerek erişebilirsin
(x: x koordinatında tam sayı, y: y koordinatında tam sayı).
Ben kodda x ve y de 24 kare olacak şekilde gösteriyorum,
yani max 23 diyerek alabilirsin. 24 yaparsan hata alırsın.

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

Sonrasında ise x,y=(1 veya 0) şeklinde yazabilirsin.
x ve y ise koordinatlar olacak.

Örnek olarak:

answer=3
0,0=1
1,0=1
2,0=1

diye devam eder.

"""



import numpy as np

if __name__ == "__main__":
    print("Run main.py")
    exit()

def SaveDataWithAnswer(cells: np.ndarray, answer: int):
    #TODO: Fonksiyonu yukarıdaki şekilde tamamla
    pass