# 📊 Telco Customer Churn Prediction

### 🚀 Predicting Customer Churn Using Machine Learning

An end-to-end Machine Learning project that predicts whether a telecommunications customer is likely to leave a company. This project uses customer demographic details, service subscriptions, account information, and billing details to identify potential customer churn.

The goal is to help businesses understand customer behavior, identify customers at risk of leaving, and make better customer retention decisions.

---

## 🌟 Project Overview

Customer churn is one of the major challenges faced by telecommunications companies. Losing customers can directly impact business revenue and growth.

This project develops a Machine Learning classification system that predicts customer churn based on historical customer data.

**Business Objective:** Identify customers who are likely to leave the company so that businesses can take preventive actions and improve customer retention.

## 🎯 Key Features

- 📊 Exploratory Data Analysis (EDA)
- 🧹 Data Cleaning and Preprocessing
- 🔍 Missing Value and Duplicate Analysis
- 📈 Data Visualization and Correlation Analysis
- 🔄 Feature Encoding using One-Hot Encoding
- ⚖️ Feature Scaling using StandardScaler
- 🤖 Multiple Machine Learning Model Comparison
- 📉 Model Evaluation and Performance Analysis
- ⚙️ Hyperparameter Tuning using GridSearchCV
- 💾 Trained Model Saving using Joblib
- 🌐 Interactive Web Application using Streamlit
- 🔮 Real-Time Customer Churn Prediction

---

## 🧠 Machine Learning Algorithms

The following classification algorithms were explored and compared:

| Algorithm | Description |
|---|---|
| Logistic Regression | Classification using a logistic function |
| Decision Tree | Tree-based classification |
| Random Forest | Ensemble learning algorithm |
| K-Nearest Neighbors (KNN) | Distance-based classification |
| Support Vector Machine (SVM) | Classification using decision boundaries |

**Final deployed model:** Decision Tree Classifier.

## 📂 Project Structure

```text
Telco-Customer-Churn-Prediction/
│
├── app.py
│
├── Telco_Customer_Churn_Prediction.ipynb
│
├── Telco_Customer_Churn_Practice.csv
│
├── customer_churn_model.pkl
│
├── requirements.txt
│
└── README.md
```

## 🛠️ Technologies & Tools

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook
- VS Code
- Git & GitHub

## 📊 Project Workflow

1. **Data Collection:** Load the Telco Customer Churn dataset.
2. **Data Understanding:** Explore dataset structure, columns, data types, and statistical summaries.
3. **EDA:** Analyze numerical and categorical features and their relationships with customer churn.
4. **Data Preprocessing:** Separate features and target, remove the customer identifier, encode categorical variables, and scale numerical features.
5. **Model Building:** Train and compare five classification algorithms.
6. **Model Evaluation:** Evaluate models using Accuracy, Precision, Recall, F1-Score, ROC-AUC, and Confusion Matrix.
7. **Hyperparameter Tuning:** Apply GridSearchCV to optimize the Random Forest model.
8. **Model Selection:** Select the Decision Tree model for the final deployed application.
9. **Deployment:** Build an interactive Streamlit application for customer churn prediction.

## 📈 Model Evaluation Metrics

The project uses the following evaluation metrics:

- **Accuracy:** Measures overall prediction correctness.
- **Precision:** Measures how many predicted churn customers actually churned.
- **Recall:** Measures how many actual churn customers were correctly identified.
- **F1-Score:** Balances Precision and Recall.
- **ROC-AUC:** Measures the model's ability to distinguish between classes.
- **Confusion Matrix:** Shows correct and incorrect predictions.

## 🌐 Streamlit Web Application

The project includes an interactive web application called **ChurnSense – Customer Analytics**.

Users can enter customer information, including:

- Personal details
- Internet and phone services
- Contract information
- Payment method
- Monthly and total charges
- Customer tenure

The application generates:

- Customer churn prediction
- Churn risk classification
- Churn probability
- Customer retention probability

## 💻 Installation & Setup

**Step 1: Clone the repository**

```bash
git clone https://github.com/Bidyashreepanda/Telco-Customer-Churn-Prediction.git
```

**Step 2: Navigate to the project folder**

```bash
cd Telco-Customer-Churn-Prediction
```

**Step 3: Create a virtual environment**

```bash
python -m venv venv
```

**Step 4: Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**Step 5: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 6: Run the Streamlit application**

```bash
streamlit run app.py
```

The application will open in your browser.

## 📦 Requirements

```text
streamlit
pandas
scikit-learn
joblib
```

## 🔮 Future Improvements

- Improve model performance through advanced feature engineering.
- Experiment with XGBoost and other ensemble algorithms.
- Add customer segmentation.
- Develop an interactive business dashboard.
- Deploy the application on Streamlit Community Cloud.
- Provide personalized customer retention recommendations.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Understanding real-world business problems.
- Performing Exploratory Data Analysis.
- Preparing data for Machine Learning.
- Comparing multiple classification algorithms.
- Evaluating Machine Learning models.
- Performing hyperparameter tuning.
- Saving and loading trained ML models.
- Building an interactive ML application using Streamlit.

## 👩‍💻 Author

**Bidyashree Panda**

Aspiring Data Scientist | Machine Learning Enthusiast

- GitHub: [@Bidyashreepanda](https://github.com/Bidyashreepanda)
- LinkedIn: [Bidyashree Panda](https://www.linkedin.com/in/bidyashree-panda/)

---

⭐ If you find this project interesting, feel free to explore the repository!

**Built with ❤️ using Python, Machine Learning and Streamlit.**
