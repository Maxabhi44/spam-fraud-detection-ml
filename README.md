# Spam & Fraud Detection using Machine Learning

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Flask](https://img.shields.io/badge/Flask-2.3.0-green)
![ML](https://img.shields.io/badge/ML-Scikit--learn-orange)

## 📌 About

B.Tech Major Project — An integrated web-based application for detecting SMS spam and credit card fraud using Machine Learning models.

**Team:** Priyanshu Ranjan, Meet Kumar, Abhishek Kumar, Shruti Agnihotri  
**Guide:** Ms. Rinki Pakshwar, Asst. Professor, ITM University Gwalior  
**Session:** Jan – May 2024

---

## 🎯 Results

| Model                           | Accuracy | Precision | Recall |
| ------------------------------- | -------- | --------- | ------ |
| Spam Detection (Naive Bayes)    | 98%      | 0.99      | 0.99   |
| Fraud Detection (Random Forest) | 87%      | 0.90      | 0.92   |

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **ML Models:** Naive Bayes, Random Forest, SVM
- **Feature Extraction:** TF-IDF Vectorization
- **Frontend:** HTML, CSS, JavaScript
- **Datasets:** UCI SMS Spam Collection, Kaggle Credit Card Fraud Detection

---

## 📁 Project Structure

spam-fraud-detection-ml/
├── app.py # Flask application
├── templates/
│ ├── index.html # Main UI
│ └── result.html # Prediction result page
├── models/ # Trained ML models (pickle files)
├── requirements.txt # Dependencies
└── README.md

---

## 🚀 How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Open browser: `http://localhost:5000`

---

## 📊 Datasets

- [UCI SMS Spam Collection](https://archive.ics.uci.edu/ml/datasets/SMS+Spam+Collection)
- [Kaggle Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
