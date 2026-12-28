"""

2026-07-18
Created by Ali Osman ŞAHİN

@Brief
[EN]
This file stores the application class that manages all logic.

[TR]
Bu dosya tüm işlemleri yöneten uygulama sınıfını içerir.

"""

from window_class import Window
from answer_saver import SaveDataWithAnswer, GetAnswerFilesList
from model_manager import ModelManager

if __name__ == "__main__":
    print("Run main.py")
    exit()

class App:
    @staticmethod
    def Init():
        Window.CreateWindow(SaveDataWithAnswer, GetAnswerFilesList, ModelManager.BuildAndTrain, ModelManager.Predict, ModelManager.SaveTrain, ModelManager.LoadLastTrain)

    @staticmethod
    def Run():
        Window.MainLoop()

    @staticmethod
    def Close():
        #TODO: Add close logic
        pass