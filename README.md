# 🏠 House Price Prediction using Machine Learning

## 📌 Overview

This project predicts house prices using a **Random Forest Regressor** trained on the **Ames Housing Dataset**. It provides an interactive **Streamlit web application** where users can enter house details and receive predicted house prices in **USD** and **INR**.

🔗 **Live Demo:** https://house-price-prediction-lohith.streamlit.app/

---

## 🚀 Features

- 🏠 Predict house prices based on user inputs
- 🤖 Machine Learning model using Random Forest Regression
- 📊 Feature Importance Visualization
- 💰 Displays predicted price in both USD and INR
- 🎨 Clean and interactive Streamlit user interface
- 🌐 Deployed on Streamlit Community Cloud

---

## 📊 Machine Learning Model

| Item | Details |
|------|---------|
| Algorithm | Random Forest Regressor |
| Dataset | Ames Housing Dataset |
| Features Used | 10 Most Important Features |
| R² Score | **0.8908** |
| MAE | **18,541** |
| MSE | **837,233,032** |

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
│   ├── house_price_prediction.ipynb
│   └── house_price_prediction_v2.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Lohith-CSE-AIML/House-price-prediction.git
```

### 2️⃣ Navigate to the Project Folder

```bash
cd House-price-prediction
```

### 3️⃣ Install Required Packages

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the Streamlit Application

```bash
streamlit run app/app.py
```

---

## 📋 Input Features

The application uses the following features for prediction:

- Overall Quality
- Ground Living Area
- Second Floor Area
- Total Basement Area
- Finished Basement Area
- First Floor Area
- Lot Area
- Garage Area
- Garage Capacity
- Year Built

---

## 📈 Model Performance

| Metric | Value |
|--------|-------:|
| Mean Absolute Error (MAE) | 18,541 |
| Mean Squared Error (MSE) | 837,233,032 |
| R² Score | 0.8908 |

---

## 💡 Future Improvements

- Add more input features for better prediction.
- Compare multiple Machine Learning models.
- Deploy using Docker.
- Integrate a live currency conversion API.
- Improve UI with custom themes and charts.

---

## 📸 Application Preview

> <img width="1551" height="832" alt="House Price Prediction App" src="https://github.com/user-attachments/assets/1bd50989-6b81-4712-9aef-758993bb02bd" />



## 👨‍💻 Developer

**Lohith**

B.Tech – Computer Science and Engineering (AI & ML)

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

---

## 🔗 Links

- **GitHub Repository:** https://github.com/Lohith-CSE-AIML/House-price-prediction
- **Live Demo:** https://house-price-prediction-lohith.streamlit.app/
