# 💙 Emotion Analyzer

An AI-powered web application that detects human emotions from text and provides meaningful insights.

---

## 🚀 Features

- 🔍 Emotion Detection (happy, sad, stressed, overwhelmed, etc.)
- 📊 Confidence Score
- ⚖️ Decision Engine (LOW_RISK, HIGH_RISK, REVIEW_NEEDED)
- 💡 Smart Suggestions based on emotion
- 🌐 Web-based UI using Flask

---

## 🧠 How It Works

1. User enters text
2. Text is converted using TF-IDF Vectorizer
3. Machine Learning model predicts emotion
4. Confidence score is calculated
5. Decision engine evaluates risk level
6. Suggestions are provided to the user

---

## 🛠️ Tech Stack

- Python 🐍
- Flask 🌐
- Scikit-learn 🤖
- TF-IDF Vectorizer 📊
- HTML + CSS 🎨

---

## 📁 Project Structure
emotion_app/
│── app.py
│── model.pkl
│── tfidf.pkl
│── requirements.txt
│── templates/
│ └── index.html
