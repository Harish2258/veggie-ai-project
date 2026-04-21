from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
import os
from tensorflow.keras.preprocessing import image

app = Flask(__name__)

print("🔥 APP STARTED")

# Load model
model = tf.keras.models.load_model("veg_model.h5")

# Classes
classes = [
    "Bean","Bitter_Gourd","Bottle_Gourd","Brinjal","Broccoli",
    "Cabbage","Capsicum","Carrot","Cauliflower","Cucumber",
    "Papaya","Potato","Pumpkin","Radish","Tomato"
]

# Recipes with YouTube links
recipes_dict = {
    "Tomato": [
        ("Tomato Soup", "https://www.youtube.com/watch?v=1-SJGQ2HLp8"),
        ("Tomato Curry", "https://www.youtube.com/watch?v=0aYt3Yt8Hc8")
    ],
    "Potato": [
        ("French Fries", "https://www.youtube.com/watch?v=Zgh9L6r9l4w"),
        ("Aloo Curry", "https://www.youtube.com/watch?v=7CkZ8zvP1fU")
    ],
    "Carrot": [
        ("Carrot Halwa", "https://www.youtube.com/watch?v=DLjG6JzYq8k"),
        ("Carrot Salad", "https://www.youtube.com/watch?v=Vv4H6pH6z5A")
    ],
    "Cabbage": [("Cabbage Curry", "#")],
    "Brinjal": [("Baingan Bharta", "#")],
    "Bean": [("Beans Fry", "#")],
    "Pumpkin": [("Pumpkin Curry", "#")],
    "Radish": [("Radish Paratha", "#")],
    "Cauliflower": [("Gobi Manchurian", "#")],
    "Capsicum": [("Capsicum Curry", "#")],
    "Broccoli": [("Broccoli Stir Fry", "#")],
    "Cucumber": [("Cucumber Salad", "#")],
    "Papaya": [("Papaya Juice", "#")],
    "Bottle_Gourd": [("Bottle Gourd Curry", "#")],
    "Bitter_Gourd": [("Karela Fry", "#")]
}

@app.route("/", methods=["GET", "POST"])
def index():
    image_file = None
    result = None
    recipes = []

    if request.method == "POST":
        file = request.files["image"]

        # Validate file
        if file.filename == "":
            return "No file selected"

        if not file.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            return "❌ Upload only JPG/PNG images"

        os.makedirs("static/uploads", exist_ok=True)

        filepath = os.path.join("static/uploads", file.filename)
        file.save(filepath)

        # Process image
        img = image.load_img(filepath, target_size=(150,150))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0

        prediction = model.predict(img_array)
        class_index = np.argmax(prediction)
        result = classes[class_index]

        recipes = recipes_dict.get(result, [])
        image_file = filepath

    return render_template("index.html",
                           image_file=image_file,
                           result=result,
                           recipes=recipes)

if __name__ == "__main__":
    app.run(debug=True)