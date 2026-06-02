from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load models
spam_model = pickle.load(open("models/spam_model.pkl", "rb"))
spam_vectorizer = pickle.load(open("models/spam_vectorizer.pkl", "rb"))
fraud_model = pickle.load(open("models/fraud_model.pkl", "rb"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict_spam", methods=["POST"])
def predict_spam():
    message = request.form["message"]
    data = spam_vectorizer.transform([message])
    prediction = spam_model.predict(data)[0]
    result = "SPAM" if prediction == 1 else "NOT SPAM"
    return render_template(
        "result.html", result=result, input_data=message, type="Spam Detection"
    )


@app.route("/predict_fraud", methods=["POST"])
def predict_fraud():
    amount = float(request.form["amount"])
    transaction_type = int(request.form["transaction_type"])
    time_of_day = int(request.form["time_of_day"])
    location = int(request.form["location"])
    frequency = float(request.form["frequency"])

    features = np.array([[amount, transaction_type, time_of_day, location, frequency]])
    prediction = fraud_model.predict(features)[0]
    result = "FRAUDULENT" if prediction == 1 else "LEGITIMATE"
    return render_template(
        "result.html",
        result=result,
        input_data=f"Amount: {amount}",
        type="Fraud Detection",
    )


if __name__ == "__main__":
    app.run(debug=True)
