# 🏦 Loan Approval Predictor (Random Forest)

## 📌 Overview

This project is a Machine Learning application that predicts whether a loan will be approved based on applicant details.

It uses a **Random Forest Classifier** trained on a synthetic dataset and deployed using **Streamlit**.

---

## 🚀 Features

* Predict loan approval in real-time
* Uses Random Forest (150 trees)
* Displays probability of approval
* Clean Streamlit interface
* Model saved using `.pkl` file

---

## 🧠 Machine Learning Workflow

1. Dataset generated and stored as CSV (`loan_data.csv`)
2. Model trained using Random Forest
3. Model saved as `model.pkl`
4. Streamlit app loads model and makes predictions

---

## 📊 Input Features

* Income
* Credit Score
* Age
* Loan Amount
* Employment Status

---

## ⚙️ Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit

---

## 📁 Project Structure

```
Loan Approval Predictor/
│
├── generate_data.py
├── train_model.py
├── app.py
├── loan_data.csv
├── model.pkl
├── README.md
```

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install pandas numpy scikit-learn streamlit
```

### 2. Generate dataset

```
python generate_data.py
```

### 3. Train model

```
python train_model.py
```

### 4. Run app

```
streamlit run app.py
```

---

## 🎯 Key Concepts Used

* Random Forest (Ensemble Learning)
* Train-Test Split
* Feature Importance
* Model Serialization (Pickle)



## 📌 Note

The dataset is synthetically generated with multiple conditions and noise to simulate real-world uncertainty.

---

## 👨‍💻 Author

Shams Ahmad Khan
