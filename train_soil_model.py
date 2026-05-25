"""
train_soil_model.py
-------------------
Trains CNN model for Soil Type Classification.
Uses Transfer Learning with MobileNetV2.
Optimized for 8GB RAM, no GPU.

Run: python train_soil_model.py
Training time: 5-10 minutes (small dataset)
"""

import os
import json
import warnings

os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings('ignore')

import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

IMG_SIZE = 160
BATCH_SIZE = 8
EPOCHS = 20
SOIL_DATASET = os.path.join('static', 'dataset_images', 'soil')
MODEL_DIR = 'models'


def train_soil_model():
    """Train soil classification model."""

    print("\n" + "=" * 55)
    print("  SOIL TYPE CLASSIFICATION - AI MODEL TRAINING")
    print("=" * 55)

    if not os.path.exists(SOIL_DATASET):
        print("ERROR: Soil dataset not found!")
        return

    # Check dataset
    print("\n  Checking dataset...")
    total = 0
    for folder in sorted(os.listdir(SOIL_DATASET)):
        folder_path = os.path.join(SOIL_DATASET, folder)
        if os.path.isdir(folder_path):
            count = len([f for f in os.listdir(folder_path)
                        if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))])
            total += count
            print(f"   {folder}: {count} images")
    print(f"   Total: {total} images\n")

    # Data augmentation (extra augmentation for small dataset)
    train_datagen = ImageDataGenerator(
        rescale=1.0 / 255,
        rotation_range=30,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.25,
        horizontal_flip=True,
        vertical_flip=True,
        brightness_range=[0.7, 1.3],
        fill_mode='nearest',
        validation_split=0.2
    )

    print("  Loading training images...")
    train_generator = train_datagen.flow_from_directory(
        SOIL_DATASET,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training',
        shuffle=True
    )

    print("  Loading validation images...")
    val_generator = train_datagen.flow_from_directory(
        SOIL_DATASET,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation',
        shuffle=False
    )

    num_classes = train_generator.num_classes
    class_names = list(train_generator.class_indices.keys())

    print(f"\n  Classes: {num_classes}")
    print(f"  Training images: {train_generator.samples}")
    print(f"  Validation images: {val_generator.samples}")

    # Build model
    print("\n  Building model...")
    base_model = MobileNetV2(
        weights='imagenet',
        include_top=False,
        input_shape=(IMG_SIZE, IMG_SIZE, 3)
    )
    base_model.trainable = False

    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(64, activation='relu')(x)
    x = Dropout(0.4)(x)
    predictions = Dense(num_classes, activation='softmax')(x)

    model = Model(inputs=base_model.input, outputs=predictions)
    model.compile(
        optimizer=Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    callbacks = [
        EarlyStopping(
            monitor='val_accuracy',
            patience=5,
            restore_best_weights=True,
            verbose=1
        ),
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=3,
            verbose=1,
            min_lr=0.00001
        )
    ]

    # Train
    print("\n  Training started...")
    print("  This will take 5-10 minutes...\n")

    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=val_generator,
        callbacks=callbacks,
        verbose=1
    )

    # Save model
    os.makedirs(MODEL_DIR, exist_ok=True)

    model_path = os.path.join(MODEL_DIR, 'soil_model.h5')
    model.save(model_path)
    model_size = os.path.getsize(model_path) / (1024 * 1024)
    print(f"\n  Model saved: {model_path} ({model_size:.1f} MB)")

    class_file = os.path.join(MODEL_DIR, 'soil_classes.json')
    with open(class_file, 'w') as f:
        json.dump(class_names, f, indent=2)
    print(f"  Classes saved: {class_file}")

    # Results
    best_train = max(history.history['accuracy']) * 100
    best_val = max(history.history['val_accuracy']) * 100

    print(f"\n" + "=" * 55)
    print(f"  TRAINING RESULTS")
    print(f"=" * 55)
    print(f"  Training Accuracy: {best_train:.1f}%")
    print(f"  Validation Accuracy: {best_val:.1f}%")
    print(f"  Classes: {class_names}")
    print(f"\n  DONE! Now restart app.py")
    print(f"=" * 55 + "\n")


if __name__ == '__main__':
    print("\n" + "#" * 55)
    print("#    KRISHI SAHAYAK - SOIL MODEL TRAINING" + " " * 12 + "#")
    print("#" * 55)

    confirm = input("\n  Start soil model training? (yes/no): ").strip().lower()
    if confirm in ['yes', 'y']:
        train_soil_model()
    else:
        print("  Cancelled.\n")