import tensorflow as tf
from keras.models import Sequential
from keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from keras.preprocessing.image import ImageDataGenerator
from sklearn.model_selection import train_test_split # pyright: ignore[reportMissingModuleSource]
import numpy as np
import os

# Load and preprocess dataset (FER-2013 or custom dataset)
def load_data(data_dir):
    images, labels = [], []
    for label, emotion in enumerate(os.listdir(data_dir)):
        emotion_dir = os.path.join(data_dir, emotion)
        for img_file in os.listdir(emotion_dir):
            img_path = os.path.join(emotion_dir, img_file)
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
        Dense(7, activation='softmax')  # 7 classes for emotions
    ])
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

# Main training function
def train_model(data_dir, output_model_path):
    images, labels = load_data(data_dir)
    images = images / 255.0  # Normalize pixel values

    X_train, X_val, y_train, y_val = train_test_split(images, labels, test_size=0.2, random_state=42)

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
    data_directory = "path_to_dataset"  # Replace with the path to your dataset
    output_model = "emotion_model.h5"
    train_model(data_directory, output_model)