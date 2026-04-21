# 🥕 Veggie AI – Vegetable Detection & Recipe Recommendation

An AI-powered web application that detects vegetables from images and recommends relevant recipe videos using deep learning and YouTube API.

---

## 🚀 Features

* 📷 Upload an image of a vegetable
* 🧠 Detects vegetable using a trained CNN model (TensorFlow)
* 📊 Displays prediction confidence
* 🎥 Recommends real recipe videos using YouTube API
* 💻 Beautiful modern UI with responsive design

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS
* **Backend:** Flask (Python)
* **Machine Learning:** TensorFlow / Keras
* **API:** YouTube Data API v3
* **Others:** NumPy, Pillow

---

## 📂 Project Structure

```
veggie_ai_project/
│
├── app.py
├── veg_model.h5
├── templates/
│   └── index.html
├── static/
│   └── uploads/
├── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/yourusername/veggie-ai-project.git
cd veggie-ai-project
```

### 2️⃣ Install dependencies

```
pip install flask tensorflow numpy pillow requests
```

### 3️⃣ Add YouTube API Key

In `app.py`:

```python
YOUTUBE_API_KEY = "YOUR_API_KEY"
```

---

### 4️⃣ Run the application

```
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## 🧠 How It Works

1. User uploads an image
2. Image is preprocessed and passed to CNN model
3. Model predicts vegetable class
4. Confidence score is calculated
5. YouTube API fetches recipe videos dynamically
6. Results are displayed in UI

---

## 📸 Screenshots

* Upload Image
* Vegetable Detection
* Recipe Video Recommendations

---

## 🔐 Note

* Do not expose your YouTube API key publicly
* Use environment variables for security

---

## 🌟 Future Enhancements

* 📸 Real-time camera detection
* 🎤 Voice input support
* 🌐 Deployment (live web app)
* 📱 Mobile responsive design
* 🗄️ Database integration for user history

---

## 🙌 Author

**Gobburu Harish**
B.Tech Student | Aspiring Software Developer

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share it!
