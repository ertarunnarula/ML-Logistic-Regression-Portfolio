# 📊 Logistic Regression Projects – End-to-End Machine Learning Portfolio

A collection of **end-to-end machine learning projects** demonstrating the application of **Logistic Regression** across multiple real-world classification problems.

This repository showcases how a single algorithm can be applied to different domains such as **finance, healthcare, insurance, and marketing analytics**, using a consistent and structured ML workflow.

---

## 🚀 Overview

This project is designed to demonstrate:

* Strong fundamentals of **supervised machine learning**
* Practical understanding of **binary classification problems**
* Ability to apply ML techniques across **multiple datasets and domains**
* Clean and reusable **project structuring for ML workflows**

---

## 🧠 Projects Included

| Project                  | Domain     | Objective                                                            |
| ------------------------ | ---------- | -------------------------------------------------------------------- |
| 🏦 Loan Prediction       | Finance    | Predict whether a loan should be approved based on user attributes   |
| 🚬 Smoker Prediction     | Healthcare | Classify individuals as smokers or non-smokers                       |
| 🛡️ Insurance Prediction | Insurance  | Analyze classification behavior in insurance datasets                |
| 📱 Social Network Ads    | Marketing  | Predict whether a user will purchase a product based on demographics |

---

## 📁 Project Structure

```text
logistic-regression-projects/
│
├── notebooks/                  # Jupyter notebooks (core ML work)
│   ├── loan_prediction.ipynb
│   ├── smoker_prediction.ipynb
│   ├── insurance_prediction.ipynb
│   └── social_network_ads.ipynb
│
├── data/                       # Dataset storage (not committed to Git)
│   ├── loan/
│   ├── smoker/
│   ├── insurance/
│   └── social_ads/
│
├── outputs/                    # Generated outputs (plots/reports)
│   ├── plots/
│   └── reports/
│
├── src/                        # Reusable ML code (future-ready)
│   ├── preprocessing.py
│   ├── model.py
│   └── utils.py
│
├── requirements.txt            # Dependencies
├── .gitignore                  # Ignore unnecessary files
├── README.md                   # Project documentation
└── LICENSE
```

---

## ⚙️ Tech Stack

* **Programming Language:** Python
* **Libraries:**

  * NumPy
  * Pandas
  * Matplotlib
  * Seaborn
  * Scikit-learn
* **Tools:**

  * Jupyter Notebook
  * VS Code
  * Git & GitHub

---

## 🔬 Machine Learning Workflow

Each notebook follows a consistent and structured ML pipeline:

### 1️⃣ Data Collection & Loading

* Import datasets using Pandas
* Initial inspection using `.head()`, `.info()`, `.describe()`

### 2️⃣ Data Preprocessing

* Handling missing values
* Encoding categorical variables
* Feature selection
* Train-test split

### 3️⃣ Feature Scaling

* Standardization using `StandardScaler`
* Improves convergence of Logistic Regression

### 4️⃣ Model Training

* Logistic Regression using `sklearn.linear_model.LogisticRegression`
* Fit model on training data

### 5️⃣ Model Evaluation

* Predictions on test data
* Confusion Matrix
* Accuracy Score
* Classification insights

### 6️⃣ Visualization

* Decision boundary plots (where applicable)
* Feature relationships
* Data distributions

---

## 📊 Example Output (Conceptual)

```text
Confusion Matrix:
[[65  5]
 [ 8 22]]

Accuracy: 87%
```

---

## 📦 Installation

### Clone the repository

```bash
git clone https://github.com/ertarunnarula/ml-logistic regression-portfolio.git
cd ml-logistic regression-portfolio
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Start Jupyter Notebook:

```bash
jupyter notebook
```

Navigate to:

```text
notebooks/
```

Open any notebook and run cells sequentially.

---

## 📌 Key Learnings

* Logistic Regression is effective for **binary classification problems**
* Feature scaling significantly impacts model performance
* Same algorithm can generalize across **multiple domains**
* Importance of structured ML workflow and reproducibility


---

## 💼 Why This Project Matters

This project demonstrates:

* Strong **ML fundamentals**
* Ability to apply concepts across domains
* Clean and structured **project organization**
* Practical hands-on experience with real datasets

---

## 👨‍💻 Author

Tarun Narula

* QA Automation Lead transitioning into Machine Learning & GenAI
* Focus: Intelligent automation, applied ML, and real-world problem solving

---

## 🤝 Contributing

Contributions are welcome!

* Fork the repo
* Create a feature branch
* Submit a pull request

---

## ⭐ If you found this useful

Give this repo a ⭐ and connect with me on LinkedIn!

---
