# 🏠 House Price Prediction using Machine Learning

## 📌 Overview

This project predicts house prices using a **Random Forest Regressor** trained on the **Ames Housing Dataset**. It includes a user-friendly **Streamlit web application** where users can enter house details and receive predicted prices in both **USD** and **INR**.

---

## 🚀 Features

- Predict house prices using Machine Learning
- Interactive Streamlit web application
- Random Forest Regression model
- Feature Importance visualization
- Displays predicted price in **USD** and **INR**
- Clean and responsive user interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib

---

## 🤖 Machine Learning Model

| Item | Details |
|------|---------|
| Algorithm | Random Forest Regressor |
| Dataset | Ames Housing Dataset |
| Features Used | 10 Most Important Features |
| R² Score | **0.8908** |

---

## 📂 Project Structure

```text
House_price_prediction/
│
├── app/
│   └── app.py
│
├── data/
│   └── train.csv
│
├── models/
│   └── house_price_model_v2.pkl
│
├── notebooks/
│   └── house_price_prediction_v2.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ▶️ Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Lohith-CSE-AIML/House-price-prediction.git
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

```bash
streamlit run app/app.py
```

---

## 📊 Model Performance

- Mean Absolute Error (MAE): **18,541**
- Mean Squared Error (MSE): **837,233,032**
- R² Score: **0.8908**

---

## 👨‍💻 Developer

**Lohith**

B.Tech – Computer Science and Engineering (AI & ML)

---

⭐ If you found this project useful, consider giving it a star on GitHub!
