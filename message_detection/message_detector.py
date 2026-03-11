import joblib
import re

model = joblib.load("model/scam_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")


def clean_text(text):

    text = text.lower()

    text = re.sub(r"http\S+", "", text)

    text = re.sub(r"[^a-zA-Z ]", "", text)

    return text


def detect_message(message):

    text = clean_text(message)

    vec = vectorizer.transform([text])

    pred = model.predict(vec)[0]

    if pred == 1:
        return "Scam"

    return "Legitimate"