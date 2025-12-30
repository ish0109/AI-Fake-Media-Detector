# AI Fake Media Detector

An AI-powered web application that detects whether an image is **real or AI-generated (fake)** using deep learning and computer vision techniques.

---

## 🚀 Project Overview

With the rapid growth of AI-generated media and deepfakes, it has become increasingly difficult to distinguish real images from synthetic ones.  
This project aims to address this challenge by building a **CNN-based image authenticity detection system** integrated into a **Flask web application**.

The system analyzes uploaded images and predicts whether they are:
- **Real**
- **AI-generated (Fake)**
- **Uncertain** (low-confidence predictions)

Each prediction is accompanied by a **confidence score**.

---

## 🧠 How the System Works

1. User uploads an image through the web interface.
2. The image is preprocessed:
   - Resized to 224×224
   - Normalized pixel values
3. A trained **Convolutional Neural Network (CNN)** analyzes the image.
4. The model outputs a probability score.
5. Based on confidence thresholds, the image is classified as:
   - Real
   - Fake
   - Uncertain
6. The result and confidence are displayed on the UI.

---

## 🧪 Dataset Used

- **Real Images:** CelebA dataset (real human face images)
- **Fake Images:** StyleGAN-generated face images

> ⚠️ Datasets are not included in this repository due to size constraints.

---

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Deep Learning:** TensorFlow / Keras
- **Computer Vision:** OpenCV
- **Backend Framework:** Flask
- **Frontend:** HTML, CSS (Modern UI)
- **Model Architecture:** CNN (Binary Classification)

---

## ✨ Features

- Image authenticity detection (Real / Fake / Uncertain)
- Confidence score for predictions
- Modern, clean UI
- Flask-based web deployment
- Threshold-based decision logic to reduce false positives

---



## 👩‍💻 Author

Ishita Ghosh
Final Year IT Student | AI & Web Development Enthusiast
