"""
train_model.py
--------------
Trains CNN model for Crop Disease Detection.
Uses Transfer Learning with MobileNetV2.
Optimized for 8GB RAM, no GPU.

Run: python train_model.py
Training time: 25-40 minutes
"""

import os
import json
import warnings

# Suppress warnings for clean output
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings('ignore')

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

# ============================================
# CONFIGURATION (Optimized for 8GB RAM)
# ============================================
IMG_SIZE = 160          # Smaller than 224 to save memory
BATCH_SIZE = 8          # Small batch for 8GB RAM
EPOCHS = 15             # Enough for good accuracy
DISEASE_DATASET = os.path.join('static', 'dataset_images', 'diseases')
MODEL_DIR = 'models'


def check_dataset():
    """Check if dataset exists and has images."""
    print("\n" + "=" * 55)
    print("  STEP 1: CHECKING DATASET")
    print("=" * 55)

    if not os.path.exists(DISEASE_DATASET):
        print("ERROR: Dataset folder not found!")
        print(f"Expected: {DISEASE_DATASET}")
        return False

    total_images = 0
    folder_count = 0
    problems = []

    for folder_name in sorted(os.listdir(DISEASE_DATASET)):
        folder_path = os.path.join(DISEASE_DATASET, folder_name)
        if not os.path.isdir(folder_path):
            continue

        images = [f for f in os.listdir(folder_path)
                  if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))]

        count = len(images)
        total_images += count
        folder_count += 1

        status = "OK" if count >= 10 else "LOW"
        if count < 5:
            status = "VERY LOW"
            problems.append(f"{folder_name}: only {count} images")

        print(f"   {folder_name}: {count} images [{status}]")

    print(f"\n   Total: {folder_count} categories, {total_images} images")

    if problems:
        print(f"\n   WARNINGS:")
        for p in problems:
            print(f"   - {p}")

    if total_images < 100:
        print("ERROR: Not enough images for training!")
        return False

    print("\n   Dataset is READY for training!")
    return True


def build_model(num_classes):
    """
    Build CNN model using MobileNetV2 Transfer Learning.

    MobileNetV2 is pre-trained on ImageNet (14 million images).
    We freeze its layers and add our own classification head.
    This gives us high accuracy even with small dataset.
    """
    print("\n" + "=" * 55)
    print("  STEP 3: BUILDING AI MODEL")
    print("=" * 55)

    print("   Loading MobileNetV2 (pre-trained on ImageNet)...")

    # Load MobileNetV2 without top classification layer
    base_model = MobileNetV2(
        weights='imagenet',
        include_top=False,
        input_shape=(IMG_SIZE, IMG_SIZE, 3)
    )

    # Freeze base model (don't retrain these layers)
    base_model.trainable = False

    print("   Adding custom classification layers...")

    # Add our classification layers
    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dense(128, activation='relu')(x)
    x = Dropout(0.3)(x)          # Prevents overfitting
    predictions = Dense(num_classes, activation='softmax')(x)

    # Create final model
    model = Model(inputs=base_model.input, outputs=predictions)

    # Compile model
    model.compile(
        optimizer=Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    # Count parameters
    total_params = model.count_params()
    trainable_params = sum(
        [tf.keras.backend.count_params(w)
         for w in model.trainable_weights]
    )

    print(f"   Total parameters: {total_params:,}")
    print(f"   Trainable parameters: {trainable_params:,}")
    print(f"   Output classes: {num_classes}")
    print("   Model built successfully!")

    return model


def train_disease_model():
    """Main training function for crop disease detection."""

    print("\n" + "=" * 55)
    print("  STEP 2: PREPARING DATA")
    print("=" * 55)

    # Data Augmentation - creates variations of images
    # This helps the model learn better with limited data
    print("   Setting up data augmentation...")

    train_datagen = ImageDataGenerator(
        rescale=1.0 / 255,              # Normalize pixel values 0-1
        rotation_range=20,               # Rotate images randomly
        width_shift_range=0.15,          # Shift horizontally
        height_shift_range=0.15,         # Shift vertically
        shear_range=0.1,                 # Shear transformation
        zoom_range=0.15,                 # Zoom in/out
        horizontal_flip=True,            # Flip horizontally
        fill_mode='nearest',             # Fill empty pixels
        validation_split=0.2             # 80% train, 20% validation
    )

    print("   Loading training images...")

    # Training data (80% of images)
    train_generator = train_datagen.flow_from_directory(
        DISEASE_DATASET,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training',
        shuffle=True,
        interpolation='bilinear'
    )

    print("   Loading validation images...")

    # Validation data (20% of images)
    val_generator = train_datagen.flow_from_directory(
        DISEASE_DATASET,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation',
        shuffle=False,
        interpolation='bilinear'
    )

    num_classes = train_generator.num_classes
    class_names = list(train_generator.class_indices.keys())

    print(f"\n   Dataset Summary:")
    print(f"   - Classes: {num_classes}")
    print(f"   - Training images: {train_generator.samples}")
    print(f"   - Validation images: {val_generator.samples}")
    print(f"   - Image size: {IMG_SIZE}x{IMG_SIZE}")
    print(f"   - Batch size: {BATCH_SIZE}")

    # Build the model
    model = build_model(num_classes)

    # Set up callbacks
    print("\n" + "=" * 55)
    print("  STEP 4: TRAINING MODEL")
    print("=" * 55)
    print("   This will take 25-40 minutes...")
    print("   Please do NOT close this window!\n")

    callbacks = [
        # Stop early if validation accuracy stops improving
        EarlyStopping(
            monitor='val_accuracy',
            patience=5,
            restore_best_weights=True,
            verbose=1
        ),
        # Reduce learning rate when stuck
        ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=3,
            verbose=1,
            min_lr=0.00001
        )
    ]

    # TRAIN THE MODEL
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=val_generator,
        callbacks=callbacks,
        verbose=1
    )

    # ============================================
    # SAVE MODEL AND CLASS NAMES
    # ============================================
    print("\n" + "=" * 55)
    print("  STEP 5: SAVING MODEL")
    print("=" * 55)

    # Create models directory
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Save the trained model
    model_path = os.path.join(MODEL_DIR, 'disease_model.h5')
    model.save(model_path)
    print(f"   Model saved: {model_path}")

    # Get file size
    model_size = os.path.getsize(model_path) / (1024 * 1024)
    print(f"   Model size: {model_size:.1f} MB")

    # Save class names (folder names in order)
    class_file = os.path.join(MODEL_DIR, 'disease_classes.json')
    with open(class_file, 'w') as f:
        json.dump(class_names, f, indent=2)
    print(f"   Class names saved: {class_file}")

    # Save training summary
    summary_file = os.path.join(MODEL_DIR, 'training_summary.json')
    summary = {
        'total_classes': num_classes,
        'class_names': class_names,
        'training_images': train_generator.samples,
        'validation_images': val_generator.samples,
        'image_size': IMG_SIZE,
        'batch_size': BATCH_SIZE,
        'epochs_trained': len(history.history['accuracy']),
        'best_train_accuracy': round(
            max(history.history['accuracy']) * 100, 2
        ),
        'best_val_accuracy': round(
            max(history.history['val_accuracy']) * 100, 2
        ),
        'final_train_loss': round(
            history.history['loss'][-1], 4
        ),
        'final_val_loss': round(
            history.history['val_loss'][-1], 4
        ),
    }

    with open(summary_file, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"   Training summary saved: {summary_file}")

    # ============================================
    # PRINT RESULTS
    # ============================================
    print("\n" + "=" * 55)
    print("  TRAINING RESULTS")
    print("=" * 55)

    best_train = max(history.history['accuracy']) * 100
    best_val = max(history.history['val_accuracy']) * 100
    epochs_done = len(history.history['accuracy'])

    print(f"   Epochs completed: {epochs_done}/{EPOCHS}")
    print(f"   Best Training Accuracy: {best_train:.1f}%")
    print(f"   Best Validation Accuracy: {best_val:.1f}%")
    print(f"   Model file: models/disease_model.h5")
    print(f"   Model size: {model_size:.1f} MB")
    print(f"   Classes: {num_classes}")

    if best_val >= 80:
        print("\n   EXCELLENT! Model accuracy is very good!")
    elif best_val >= 65:
        print("\n   GOOD! Model accuracy is acceptable.")
    elif best_val >= 50:
        print("\n   OK. Model needs more data for better accuracy.")
    else:
        print("\n   Model needs improvement. Try adding more images.")

    print("\n" + "=" * 55)
    print("  ALL DONE!")
    print("=" * 55)
    print(f"\n   Files created in 'models/' folder:")
    print(f"   1. disease_model.h5 ({model_size:.1f} MB)")
    print(f"   2. disease_classes.json")
    print(f"   3. training_summary.json")
    print(f"\n   NEXT STEP:")
    print(f"   Tell the AI assistant: 'Training complete'")
    print(f"   It will give you updated scanner.py")
    print("")

    return model, class_names, history


# ============================================
# MAIN
# ============================================
if __name__ == '__main__':
    print("\n" + "#" * 55)
    print("#" + " " * 53 + "#")
    print("#    KRISHI SAHAYAK - AI MODEL TRAINING" + " " * 14 + "#")
    print("#    Crop Disease Detection Model" + " " * 20 + "#")
    print("#" + " " * 53 + "#")
    print("#" * 55)

    # Step 1: Check dataset
    if not check_dataset():
        print("\nFix the dataset issues above and run again.")
        exit(1)

    # Ask confirmation
    print("\n" + "-" * 55)
    print("   Ready to start training!")
    print("   Estimated time: 25-40 minutes")
    print("   DO NOT close this window during training!")
    print("-" * 55)

    confirm = input("\n   Start training? (yes/no): ").strip().lower()

    if confirm in ['yes', 'y']:
        train_disease_model()
    else:
        print("\n   Training cancelled. Run again when ready.\n")