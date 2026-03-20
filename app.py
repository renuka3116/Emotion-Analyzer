from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load model & tfidf
model = pickle.load(open('model.pkl', 'rb'))
tfidf = pickle.load(open('tfidf.pkl', 'rb'))


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    # User input
    text = request.form['text']

    # Convert text → TF-IDF
    X_text = tfidf.transform([text])

    # Prediction
    pred = model.predict(X_text)[0]
    prob = model.predict_proba(X_text).max()

    pred = str(pred).lower()

    # ======================
    # 🎯 Decision Engine
    # ======================
    if prob < 0.3:
        decision = "REVIEW_NEEDED"
    elif pred in ["sad", "overwhelmed", "stressed", "anxious"]:
        decision = "HIGH_RISK"
    else:
        decision = "LOW_RISK"

    # ======================
    # 💡 Suggestion System
    # ======================
    if "happy" in pred:
        suggestion = "Keep it up! 😊"
    elif "sad" in pred:
        suggestion = "Talk to someone you trust ❤️"
    elif "stress" in pred:
        suggestion = "Take a break 🧘"
    elif "overwhelm" in pred:
        suggestion = "Break tasks into small steps 🧠"
    elif "focus" in pred:
        suggestion = "Great focus! Keep going 🎯"
    else:
        suggestion = "Stay balanced 👍"

    # ======================
    # FINAL OUTPUT
    # ======================
    return render_template(
        'index.html',
        prediction=pred,
        confidence=round(prob, 2),
        decision=decision,
        suggestion=suggestion
    )


if __name__ == "__main__":
    app.run(debug=True)