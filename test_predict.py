from model.prediction import predict

# Provide the path to your test image
img_path = "test_images/sample.jpg"

# Run prediction
label, confidence = predict.predict_image(img_path)

# Print the result
print(f"Prediction: {label} ({confidence}%)")
