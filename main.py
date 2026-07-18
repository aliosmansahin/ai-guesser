"""

2026-07-18
Created by Ali Osman ŞAHİN

@Brief
[EN]
This file initiates the window and ai model.
Application must be run from this file.

[TR]
Bu dosya pencereyi ve yapay zeka modelini başlatır.
Uygulama bu dosyadan çalıştırılmalıdır.

"""

from app import App

def main():
    print("Application Initializing")
    App.Init()
    
    print("Starting Main Loop")
    App.Run()

    print("Close Application")
    App.Close()

if __name__ == "__main__":
    main()
