import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

MODEL_PATH = "model/fake_detector.h5"
IMG_SIZE = 224
THRESHOLD = 0.7   # less aggressive fake detection

model = tf.keras.models.load_model(MODEL_PATH)

def predict_image(img_path):
    img = image.load_img(img_path, target_size=(IMG_SIZE, IMG_SIZE))
    img_array = image.img_to_array(img)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)[0][0]

    # 🔍 Debug (shows in terminal)
    print("Raw prediction value:", prediction)

    if prediction >= THRESHOLD:
        label = "AI Generated (Fake)"
        confidence = prediction * 100

    elif prediction <= (1 - THRESHOLD):
        label = "Real Image"
        confidence = (1 - prediction) * 100

    else:
        label = "Uncertain (Needs further analysis)"
        confidence = (1 - abs(prediction - 0.5) * 2) * 100

    return label, round(confidence, 2)
