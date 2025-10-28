import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import numpy as np
import os
import csv

# Load and preprocess dataset
def load_data(data_dir, label_file_path):
    images, labels = [], []
    with open(label_file_path, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            # Skip malformed or empty rows
            if len(row) < 10 or not row[1]:
                continue

            usage = row[0]
            img_name = row[1]

            # Determine if the image belongs to the current data split
            current_dir_usage = None
            if "FER2013Train" in data_dir:
                current_dir_usage = "Training"
            elif "FER2013Valid" in data_dir:
                current_dir_usage = "PublicTest"

            # If the row's usage matches the directory we're processing, load the image
            if usage == current_dir_usage:
                img_path = os.path.join(data_dir, img_name)

                if os.path.exists(img_path):
                    emotions = np.array([float(x) for x in row[2:10]])
                    label = np.argmax(emotions)
                    
                    img = tf.keras.utils.load_img(img_path, target_size=(48, 48), color_mode='grayscale')
                    img_array = tf.keras.utils.img_to_array(img)
                    images.append(img_array)
                    labels.append(label)
            
    return np.array(images), np.array(labels)

# Define the model architecture
def create_model():
    model = Sequential([
        Conv2D(32, (3, 3), activation='relu', input_shape=(48, 48, 1)),
        MaxPooling2D((2, 2)),
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D((2, 2)),
        Flatten(),
        Dense(128, activation='relu'),
        Dropout(0.5),
        Dense(8, activation='softmax')  # 8 classes for emotions
    ])
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

# Main training function
def train_model(base_dir, output_model_path):
    train_dir = os.path.join(base_dir, 'FER2013Train')
    val_dir = os.path.join(base_dir, 'FER2013Valid')
    label_file = os.path.join(base_dir, 'fer2013new.csv')

    X_train, y_train = load_data(train_dir, label_file)
    X_val, y_val = load_data(val_dir, label_file)

    X_train = X_train / 255.0
    X_val = X_val / 255.0

    datagen = ImageDataGenerator(
        rotation_range=10,
        width_shift_range=0.1,
        height_shift_range=0.1,
        horizontal_flip=True
    )
    datagen.fit(X_train)

    model = create_model()
    model.fit(datagen.flow(X_train, y_train, batch_size=32),
              validation_data=(X_val, y_val),
              epochs=20)

    model.save(output_model_path)
    print(f"Model saved to {output_model_path}")

if __name__ == "__main__":
    # Get the absolute path to the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_directory = os.path.join(script_dir, "dataset")
    output_model = "emotion_model.h5"
    train_model(data_directory, output_model)
