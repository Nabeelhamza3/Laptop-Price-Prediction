# Laptop-Price-Prediction
A Machine Learning project that predicts laptop prices based on specifications such as brand, processor, RAM, storage, GPU, and screen size using Python and Scikit-learn, with an interactive Streamlit dashboard.

# 💻 Laptop Price Prediction Using Machine Learning

## 📌 Project Overview

Laptop Price Prediction is a Machine Learning project that estimates laptop prices based on their hardware specifications and features.

The project uses Python and Machine Learning regression algorithms to analyze laptop specifications and predict their expected prices.

An interactive web application built with Streamlit allows users to enter laptop details and view predicted prices.

## 🎯 Objectives

- Predict laptop prices using Machine Learning.
- Analyze different laptop specifications.
- Compare multiple regression algorithms.
- Identify the best-performing prediction model.
- Develop a user-friendly interactive dashboard.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Plotly
- VS Code

## 📂 Dataset Information

The project uses a laptop price dataset containing 1,303 records and 13 columns.

### Dataset Features

- Laptop ID
- Company
- Product
- Laptop Type
- Screen Size
- Screen Resolution
- Processor (CPU)
- RAM
- Storage (Memory)
- Graphics Card (GPU)
- Operating System
- Weight
- Price (Euros)

## 🤖 Machine Learning Algorithms

The project aims to compare the following regression algorithms:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Extra Trees Regressor
5. Gradient Boosting Regressor

The best-performing model will be selected based on evaluation results.

## 📊 Model Evaluation

The following evaluation metrics are used:

- R² Score
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)

## 🌐 Application Features

- Interactive laptop specification inputs.
- Laptop price prediction.
- Machine Learning model comparison.
- Model performance dashboard.
- Laptop price distribution visualization.
- Brand-wise price analysis.
- Interactive charts and graphs.

## 📁 Project Structure

```text
Laptop_Price_Prediction/
│
├── dataset/
│   └── laptop_price.csv
│
├── model.py
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project

```bash
cd Laptop_Price_Prediction
```

### Step 3: Create Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Environment

```bash
.venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Train the Machine Learning Model

```bash
python model.py
```

### Step 7: Run the Streamlit Application

```bash
python -m streamlit run app.py
```

## 🔮 Future Improvements

- Improve prediction accuracy through hyperparameter tuning.
- Include more laptop specifications.
- Integrate real-time laptop market prices.
- Add Indian Rupee (INR) price conversion.
- Improve the dashboard design and user experience.



---

⭐ If you find this project interesting, consider giving it a star!
