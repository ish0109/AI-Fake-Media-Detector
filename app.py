from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename
from utils.image_predict import predict_image

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ✅ Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["file"]

    if file.filename == "":
        return "No file uploaded"

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(filepath)

    label, confidence = predict_image(filepath)

    return render_template(
        "result.html",
        label=label,
        confidence=confidence,
        filename=filename
    )

if __name__ == "__main__":
    app.run(debug=True)
