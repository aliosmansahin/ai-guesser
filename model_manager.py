"""

2026-07-20
Created by Ali Osman ŞAHİN

@Brief
[EN]
This file stores the model.

[TR]
Bu dosya yapay zeka modelini barındırır.

"""

import tensorflow as tf
from keras import layers, models, datasets
import keras
import numpy as np
import os

if __name__ == "__main__":
    print("Run main.py")
    exit()

class ModelManager:
    model = None
    GRID_SIZE: int = 28
    MODEL_PATH = "mnist_model.keras"

    @staticmethod
    def BuildAndTrain(custom_files_list_getter_callback):
        print("Building model...")

        data_augmentation = keras.Sequential([
            layers.RandomRotation(0.05, fill_mode="constant", fill_value=0.0),
            layers.RandomTranslation(height_factor=0.08, width_factor=0.08, fill_mode="constant", fill_value=0.0),
            layers.RandomZoom(height_factor=(-0.05, 0.05), width_factor=(-0.05, 0.05), fill_mode="constant", fill_value=0.0)
        ])

        ModelManager.model = models.Sequential([
            layers.Input(shape=(ModelManager.GRID_SIZE, ModelManager.GRID_SIZE, 1)),

            data_augmentation,

            layers.Conv2D(32, (3, 3), padding="same", activation="relu"),
            layers.BatchNormalization(),
            layers.Conv2D(32, (3, 3), padding="same", activation="relu"),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Dropout(0.25),
            
            layers.Conv2D(64, (3, 3), padding="same", activation="relu"),
            layers.BatchNormalization(),
            layers.Conv2D(64, (3, 3), padding="same", activation="relu"),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Dropout(0.25),
            
            layers.Conv2D(128, (3, 3), padding="same", activation="relu"),
            layers.BatchNormalization(),
            layers.MaxPooling2D((2, 2)),
            layers.Dropout(0.3),

            layers.Flatten(),
            layers.Dense(128, activation="relu"),
            layers.BatchNormalization(),
            layers.Dropout(0.5),
            layers.Dense(10, activation="softmax")
        ])

        ModelManager.model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss="sparse_categorical_crossentropy",
            metrics=["accuracy"]
        )

        print("Downloading MINST dataset")

        # Load dataset #
        mnist = datasets.mnist
        (x_train, y_train), (x_test, y_test) = mnist.load_data()

        # Load own dataset #
        x_custom, y_custom = ModelManager.LoadCustomDataset(custom_files_list_getter_callback)

        if len(x_custom) > 0:
            print(f"Including custom dataset with {len(x_custom)} drawings")

            x_train = np.concatenate((x_train, x_custom), axis=0)
            y_train = np.concatenate((y_train, y_custom), axis=0)

        x_train = x_train.reshape(-1, ModelManager.GRID_SIZE, ModelManager.GRID_SIZE, 1).astype("float32") / 255.0
        x_test = x_test.reshape(-1, ModelManager.GRID_SIZE, ModelManager.GRID_SIZE, 1).astype("float32") / 255.0

        print("Training model...")

        early_stopping = tf.keras.callbacks.EarlyStopping(
            monitor="val_loss",
            patience=3,
            restore_best_weights=True
        )
        
        ModelManager.model.fit(
            x_train, y_train,
            epochs=15,
            batch_size=64,
            validation_data=(x_test, y_test),
            callbacks=[early_stopping]
        )
        
        print("Training done")

    def LoadLastTrain() -> bool:
        if os.path.exists(ModelManager.MODEL_PATH):
            print(f"Loading last saved train from {ModelManager.MODEL_PATH}")
            try:
                ModelManager.model = models.load_model(ModelManager.MODEL_PATH)
                print("Loaded last saved train")
                
                return True

            except Exception as e:
                print(f"Error: Failed to load last saved train -> {e}")
        else:
            print(f"Error: No last saved train found")

        return False
    
    def SaveTrain() -> bool:
        if ModelManager.model == None:
            print("Error: The model is not trained")
            return False

        try:
            ModelManager.model.save(ModelManager.MODEL_PATH)
            print(f"Model train saved to path: {ModelManager.MODEL_PATH}")

            return True
        except Exception as e:
            print(f"Failed to save model train: {e}")

        return False

    @staticmethod
    def Predict(matrix: np.ndarray) -> int:
        if ModelManager.model is None:
            print("Error: the model is not trained")
            return -1
        
        input_data = matrix.astype("float32")

        input_data = np.expand_dims(input_data, axis=0)
        input_data = np.expand_dims(input_data, axis=-1)

        predictions = ModelManager.model.predict(input_data, verbose=0)

        return int(np.argmax(predictions[0]))

    @staticmethod
    def LoadCustomDataset(custom_files_list_getter_callback):
        files = custom_files_list_getter_callback()

        x_custom = []
        y_custom = []

        for filePath in files:
            print(f"Loading custom answer file {filePath}")
            try:
                with open(filePath, "r") as file:
                    answerStr = file.readline()

                    if len(answerStr) == 0:
                        continue

                    answer = int(answerStr)

                    sample = np.zeros((ModelManager.GRID_SIZE, ModelManager.GRID_SIZE), dtype=np.uint8)

                    lineStr = file.readline()
                    while len(lineStr) != 0:
                        separated = lineStr.split(" ")
                        x = int(separated[0])
                        y = int(separated[1])
                        state = int(separated[2])

                        sample[y, x] = state * 255

                        lineStr = file.readline()

                    x_custom.append(sample)
                    y_custom.append(answer)

                    print(f"Custom file {filePath} loaded")
            except:
                print(f"{filePath} loading error")
                continue

        return np.array(x_custom, dtype=np.uint8), np.array(y_custom, dtype=np.uint8)