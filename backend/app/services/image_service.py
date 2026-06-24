import random


def predict_image():

    diseases = [
        "Normal",
        "Pneumonia",
        "Tuberculosis"
    ]

    prediction = random.choice(diseases)

    confidence = round(random.uniform(90, 99), 2)

    return {
        "prediction": prediction,
        "confidence": confidence
    }