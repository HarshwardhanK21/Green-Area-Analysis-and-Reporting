from backend.database import save_result
from backend.hazard import classify_hazard
import cv2
import numpy as np
from tensorflow.keras.models import load_model
import os
# Load model ONCE
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR,"..","model","green_area_cnn_64.h5")
model = load_model(MODEL_PATH, compile=False)


def calculate_green_percentage(image_path):
    image = cv2.imread(image_path)
    image = cv2.resize(image, (64, 64))

    # Convert to HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define green color range
    lower_green = np.array([35, 40, 40])
    upper_green = np.array([85, 255, 255])

    mask = cv2.inRange(hsv, lower_green, upper_green)

    green_pixels = np.sum(mask > 0)
    total_pixels = mask.size

    green_percentage = (green_pixels / total_pixels) * 100
    return round(green_percentage, 2)


def predict_image(image_path):
    image = cv2.imread(image_path)
    image = cv2.resize(image, (64, 64))
    image = image / 255.0
    image = np.expand_dims(image, axis=0)

    prediction = model.predict(image)[0][0]

    result = "Tree" if prediction > 0.5 else "NoTree"
    confidence = round(float(prediction), 2)

    green_percentage = calculate_green_percentage(image_path)

    hazard_level, message = classify_hazard(green_percentage)

    # ✅ SAVE RESULT TO DATABASE (CORRECT POSITION)
    save_result(
        image_name=image_path.split("/")[-1],
        green_percentage=green_percentage,
        hazard_level=hazard_level,
        confidence=confidence
    )

    return {
        "result": result,
        "confidence": confidence,
        "green_percentage": green_percentage,
        "hazard_level": hazard_level,
        "message": message
    }
