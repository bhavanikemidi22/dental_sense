import os
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint

# Paths
train_data_dir = 'train/'
img_size = (224, 224)

# Data generator
datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

train_gen = datagen.flow_from_directory(
    train_data_dir,
    target_size=img_size,
    color_mode='grayscale',
    batch_size=16,
    class_mode='binary',
    subset='training'
)

val_gen = datagen.flow_from_directory(
    train_data_dir,
    target_size=img_size,
    color_mode='grayscale',
    batch_size=16,
    class_mode='binary',
    subset='validation'
)

# CNN Model
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(224, 224, 1)),
    MaxPooling2D(2, 2),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),
    Flatten(),
    Dropout(0.5),
    Dense(64, activation='relu'),
    Dense(1, activation='sigmoid')  # Binary classification
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Save model
if not os.path.exists('model/saved_model/'):
    os.makedirs('model/saved_model/')

checkpoint = ModelCheckpoint('model/saved_model/dental_model.h5', save_best_only=True)

# Train
model.fit(train_gen, validation_data=val_gen, epochs=10, callbacks=[checkpoint])
