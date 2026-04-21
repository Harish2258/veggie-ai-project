from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
import os
import requests
from tensorflow.keras.preprocessing import image

app = Flask(__name__)

print("🔥 APP STARTED")

# 🔑 PUT YOUR YOUTUBE API KEY HERE
YOUTUBE_API_KEY = "YOUR_API_KEY_HERE"

# Load model
model = tf.keras.models.load_model("veg_model.h5")

classes = [
    "Bean","Bitter_Gourd","Bottle_Gourd","Brinjal","Broccoli",
    "Cabbage","Capsicum","Carrot","Cauliflower","Cucumber",
    "Papaya","Potato","Pumpkin","Radish","Tomato"
]

# 🎥 FUNCTION: Get YouTube Videos (with fallback)
def get_youtube_videos(query):
    videos = []

    try:
        url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={query}&type=video&key={YOUTUBE_API_KEY}&maxResults=2"
        response = requests.get(url)
        data = response.json()

        for item in data.get("items", []):
            video_id = item["id"]["videoId"]
            title = item["snippet"]["title"]

            videos.append({
                "title": title,
                "embed": f"https://www.youtube.com/embed/{video_id}"
            })

    except Exception as e:
        print("API ERROR:", e)

    # 🔥 Fallback (always show something)
    if not videos:
        videos = [
            {
                "title": f"{query} Recipe",
                "embed": "https://www.youtube.com/embed/1-SJGQ2HLp8"
            }
        ]

    return videos


@app.route("/", methods=["GET", "POST"])
def index():
    image_file = None
    result = None
    confidence = None
    videos = []

    if request.method == "POST":
        file = request.files.get("image")

        if not file or file.filename == "":
            return "❌ No file selected"

        if not file.filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            return "❌ Upload JPG/PNG only"

        upload_folder = "static/uploads"
        os.makedirs(upload_folder, exist_ok=True)

        filepath = os.path.join(upload_folder, file.filename)
        file.save(filepath)

        try:
            # Process image
            img = image.load_img(filepath, target_size=(150,150))
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0) / 255.0

            prediction = model.predict(img_array)

            class_index = np.argmax(prediction)
            result = classes[class_index]

            confidence = round(np.max(prediction) * 100, 2)

            # 🎥 Fetch videos
            query = result.replace("_", " ") + " recipe"
            videos = get_youtube_videos(query)

            print("VIDEOS:", videos)  # debug

            image_file = filepath

        except Exception as e:
            return f"Error: {str(e)}"

    return render_template("index.html",
                           image_file=image_file,
                           result=result,
                           confidence=confidence,
                           videos=videos)


if __name__ == "__main__":
    app.run(debug=True)