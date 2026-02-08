from flask import Flask, render_template, request, jsonify
from backend.predict import predict_image
import os

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

# Folder to store uploaded images
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    image = request.files["image"]

    if image.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # Save image safely
    image_path = os.path.join(UPLOAD_FOLDER, image.filename)
    image.save(image_path)

    # 🔥 Call your CNN logic
    result = predict_image(image_path)

    return jsonify(result)





if __name__ == "__main__":
    app.run(
            debug=True,
            use_reloader=False,
            threaded=False
        )
