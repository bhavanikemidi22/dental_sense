import os
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np

MODEL_PATH = os.path.join(os.path.dirname(__file__), "../saved_models/dental_model.h5")

def predict_dental_condition(img_path):
    model = load_model(MODEL_PATH)
    print("✅ Model loaded successfully!")

    img = image.load_img(img_path, target_size=(224, 224), color_mode='grayscale')
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    prediction = model.predict(img_array)[0]
    cavity_prob = prediction[0]
    print("Raw cavity probability:", cavity_prob)
    result = {
    "cavity": "Yes" if cavity_prob > 0.5 else "No"
}
    return result

if __name__ == "__main__":
    # 👇 Change this if you saved your image with another name
    test_img_path = os.path.join(os.path.dirname(__file__), "test.jpg")
    output = predict_dental_condition(test_img_path)
    print("🦷 Prediction:", output)
