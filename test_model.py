import os, warnings, json
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
warnings.filterwarnings('ignore')

import numpy as np
import tensorflow as tf
from PIL import Image

# Load soil model
print("Loading soil model...")
model = tf.keras.models.load_model('models/soil_model.h5')
with open('models/soil_classes.json') as f:
    classes = json.load(f)
print(f"Classes: {classes}\n")

def test_image(path, label):
    img = Image.open(path).convert('RGB').resize((160, 160))
    arr = np.expand_dims(np.array(img) / 255.0, axis=0)
    pred = model.predict(arr, verbose=0)
    idx = np.argmax(pred[0])
    conf = float(pred[0][idx]) * 100
    print(f"  {label}")
    print(f"    Predicted: {classes[idx]} ({conf:.1f}%)")
    for i, c in enumerate(classes):
        print(f"    {c}: {float(pred[0][i])*100:.1f}%")
    print()

# Test soil images
print("=" * 50)
print("TEST 1: SOIL IMAGES IN SOIL MODEL")
print("=" * 50)
soil_path = 'static/dataset_images/soil'
for folder in sorted(os.listdir(soil_path)):
    folder_path = os.path.join(soil_path, folder)
    if not os.path.isdir(folder_path):
        continue
    images = [f for f in os.listdir(folder_path)
              if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if images:
        test_image(os.path.join(folder_path, images[0]), f"Soil: {folder}")

# Test disease images
print("=" * 50)
print("TEST 2: DISEASE IMAGES IN SOIL MODEL")
print("=" * 50)
disease_folders = ['wheat_yellow_rust', 'rice_blast', 'cotton_aphid', 'healthy_wheat']
for folder in disease_folders:
    folder_path = os.path.join('static', 'dataset_images', 'diseases', folder)
    if os.path.exists(folder_path):
        images = [f for f in os.listdir(folder_path)
                  if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        if images:
            test_image(os.path.join(folder_path, images[0]), f"Disease: {folder}")

# Load disease model
print("=" * 50)
print("TEST 3: SOIL IMAGES IN DISEASE MODEL")
print("=" * 50)
print("Loading disease model...")
d_model = tf.keras.models.load_model('models/disease_model.h5')
with open('models/disease_classes.json') as f:
    d_classes = json.load(f)

for folder in sorted(os.listdir(soil_path)):
    folder_path = os.path.join(soil_path, folder)
    if not os.path.isdir(folder_path):
        continue
    images = [f for f in os.listdir(folder_path)
              if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if images:
        img_path = os.path.join(folder_path, images[0])
        img = Image.open(img_path).convert('RGB').resize((160, 160))
        arr = np.expand_dims(np.array(img) / 255.0, axis=0)
        pred = d_model.predict(arr, verbose=0)
        idx = np.argmax(pred[0])
        conf = float(pred[0][idx]) * 100
        print(f"  Soil: {folder} -> Disease model says: {d_classes[idx]} ({conf:.1f}%)")

print("\nDONE!")