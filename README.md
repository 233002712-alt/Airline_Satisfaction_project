# ✈️ Airline Passenger Satisfaction Prediction System
### A Machine Learning-Based Approach to Predicting Passenger Satisfaction

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 1. Introduction

Airline passenger satisfaction is an important factor in the aviation industry. Understanding passengers' experiences helps airlines improve their services, maintain customer relationships, and provide better travel experiences.

This project focuses on predicting airline passenger satisfaction using Machine Learning techniques. It analyzes different passenger characteristics, travel information, and airline service ratings to predict whether a passenger is satisfied or dissatisfied.

The system uses a Random Forest Classifier to learn patterns from historical passenger data. A Streamlit-based web application is also developed to make the prediction process simple and user-friendly.

Users can enter passenger information through the application and receive a satisfaction prediction along with its probability.

## 2. Project Objectives

The main objectives of this project are:

- To explore and understand airline passenger satisfaction data.
- To identify important factors related to passenger satisfaction.
- To perform data cleaning and preprocessing.
- To analyze passenger information and service ratings.
- To develop a Machine Learning model for satisfaction prediction.
- To evaluate the model's predictive performance.
- To save the trained model for future use.
- To develop an interactive web application using Streamlit.
- To predict the satisfaction level of new passengers.

## 3. Problem Statement

Airlines collect a large amount of information about their passengers, including personal details, travel preferences, and service experience ratings.

However, understanding whether a passenger is satisfied or dissatisfied based on these different factors can be challenging.

This project addresses the problem by developing a Machine Learning system that uses passenger information to predict satisfaction.

**The prediction problem is a Binary Classification problem because there are two possible outcomes:**

1. Satisfied
2. Dissatisfied

## 4. Dataset Description

The dataset used in this project is an Airline Passenger Satisfaction dataset collected from Kaggle.

It contains information about passengers, their flights, and their experiences with different airline services.

The dataset includes numerical and categorical features that help the Machine Learning model understand passenger behavior and satisfaction.

### Important Dataset Features

| Feature | Description |
|---|---|
| Gender | Gender of the passenger |
| Customer Type | Type of customer (Loyal or Disloyal) |
| Age | Age of the passenger |
| Type of Travel | Business travel or Personal travel |
| Class | Travel class (Business, Eco, Eco Plus) |
| Flight Distance | Distance covered by the flight |
| Inflight wifi service | Rating of in-flight Wi-Fi service |
| Departure/Arrival time convenient | Rating of schedule convenience |
| Ease of Online booking | Rating of online booking experience |
| Gate location | Rating of gate location |
| Food and drink | Rating of food and drink service |
| Online boarding | Rating of online boarding service |
| Seat comfort | Rating of seat comfort |
| Inflight entertainment | Rating of in-flight entertainment |
| On-board service | Rating of on-board service |
| Leg room service | Rating of legroom |
| Baggage handling | Rating of baggage handling |
| Checkin service | Rating of check-in service |
| Inflight service | Rating of in-flight service |
| Cleanliness | Rating of cabin cleanliness |

**Target Variable: Satisfaction**

The target variable represents the passenger's satisfaction status.

- Satisfied: The passenger is satisfied with the airline experience.
- Dissatisfied: The passenger is not satisfied with the airline experience.

## 5. Technologies and Tools Used

The following technologies and libraries are used in this project.

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Scikit-learn | Machine Learning and model evaluation |
| Streamlit | Web application development |
| Joblib | Saving and loading the trained model |
| Jupyter Notebook | Data exploration and model development |
| VS Code | Code development and project management |
| Git and GitHub | Version control and project hosting |

## 6. Project Workflow

The project follows several steps to build the complete prediction system.

### Step 1: Data Collection

The airline passenger satisfaction dataset is collected from Kaggle.

The dataset contains passenger information, travel details, service ratings, and satisfaction labels.

### Step 2: Data Exploration

Exploratory Data Analysis (EDA) is performed to understand the dataset.

The following activities are included:

- Checking the dataset structure.
- Understanding column names and data types.
- Examining numerical and categorical features.
- Checking missing values.
- Analyzing the target variable.
- Exploring relationships between different features.
- Creating visualizations to understand the data.

### Step 3: Data Preprocessing

Data preprocessing prepares the dataset for Machine Learning.

The main activities include:

- Handling unnecessary columns.
- Checking and handling missing values.
- Separating input features and target variable.
- Processing categorical features.
- Preparing the data for model training.
- Splitting the dataset into training and testing sets.

### Step 4: Model Development

A Random Forest Classifier is used to build the passenger satisfaction prediction model.

Random Forest is an ensemble learning algorithm that combines multiple decision trees to produce a final prediction.

It can handle different types of input features and is suitable for classification problems.

The model learns from the training data and identifies patterns associated with satisfied and dissatisfied passengers.

### Step 5: Model Evaluation

The trained model is evaluated using classification performance metrics.

The evaluation focuses on:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix

These metrics help understand how effectively the model predicts passenger satisfaction.

### Step 6: Model Saving

After training, the model is saved using Joblib.

The project uses the following files:

- `random_forest_model.pkl` – Stores the trained Random Forest model.
- `feature_columns.pkl` – Stores the feature column information required for prediction.

These files allow the web application to use the trained model without training it again every time.

### Step 7: Web Application Development

A web application is developed using Streamlit.

The application provides an interactive interface where users can enter passenger information.

It uses the saved Machine Learning model to generate predictions.

### Step 8: Passenger Satisfaction Prediction

After entering the required information, the user can generate a prediction.

The system displays:

- Predicted satisfaction status.
- Prediction probability.

The final result indicates whether the passenger is predicted to be satisfied or dissatisfied.

## 7. Machine Learning Algorithm

### Random Forest Classifier

Random Forest is a supervised Machine Learning algorithm mainly used for classification and regression tasks.

It creates multiple decision trees during training and combines their predictions to produce the final result.

In this project, Random Forest is used to classify airline passengers into two categories:

- Satisfied
- Dissatisfied

**Why Random Forest?**

- It combines multiple decision trees.
- It can capture complex relationships between features.
- It works with numerical and categorical data after preprocessing.
- It can reduce overfitting compared to relying on a single decision tree.
- It provides feature importance information.

## 8. Model Evaluation Metrics

The model's performance is evaluated using the following metrics.

**Accuracy:** Measures the overall percentage of correct predictions.

**Precision:** Measures how many passengers predicted as satisfied or dissatisfied actually belong to that category.

**Recall:** Measures how many actual passengers in a category are correctly identified by the model.

**F1-Score:** Represents the balance between precision and recall.

**Confusion Matrix:** Shows correct and incorrect predictions for each class.

These evaluation metrics provide a better understanding of the model's performance.

## 9. Web Application Features

The Streamlit application makes the prediction system easy to use.

### Main Features

- Simple and interactive user interface.
- Passenger information input.
- Travel information input.
- Airline service rating input.
- Machine Learning-based satisfaction prediction.
- Prediction probability display.
- Separate results for satisfied and dissatisfied passengers.

### How the Application Works

1. The user opens the Streamlit application.
2. The user enters passenger information.
3. The application processes the entered information.
4. The trained Random Forest model receives the prepared input.
5. The model generates a prediction.
6. The application displays the predicted satisfaction status and probability.

## 10. Project Directory Structure

The project is organized into different folders and files for better management.

```text
Airline_Satisfaction_Project/
│
├── data/
│   └── raw/
│       └── train.csv
│
├── models/
│   └── feature_columns.pkl
│
├── notebook/
│   └── 01_data_exploration.ipynb
│
├── .gitignore
├── .gitattributes
├── app.py
├── requirements.txt
└── README.md
```

### File Description

| File/Folder | Description |
|---|---|
| data/raw/ | Contains the original dataset |
| train.csv | Airline passenger dataset |
| models/ | Stores saved Machine Learning files |
| feature_columns.pkl | Stores feature column information |
| notebook/ | Contains the Jupyter Notebook |
| 01_data_exploration.ipynb | Data exploration, preprocessing, and model development |
| app.py | Main Streamlit application |
| requirements.txt | Required Python libraries |
| .gitignore | Specifies files that should not be tracked by Git |
| README.md | Project documentation |

**Note:** The trained `random_forest_model.pkl` file is excluded from GitHub because of its large file size. It is stored locally and can be regenerated by running the required training cells in the Jupyter Notebook.

## 11. Installation and Setup

Follow these steps to run the project on your local computer.

### Prerequisites

Make sure the following software is installed:

- Python
- Visual Studio Code
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/233002712-alt/Airline_Satisfaction_project.git
```

### Step 2: Open the Project Directory

```bash
cd Airline_Satisfaction_project
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Generate the Trained Model

The trained model file is not included in the GitHub repository.

To generate it:

1. Open `notebook/01_data_exploration.ipynb`.
2. Make sure the dataset is available in `data/raw/`.
3. Run the required preprocessing and model training cells.
4. Run the model-saving cells.
5. Make sure the following files are available in the `models/` folder:

```text
models/
├── random_forest_model.pkl
└── feature_columns.pkl
```

### Step 7: Run the Streamlit Application

Execute the following command:

```bash
streamlit run app.py
```

The application will open in your default web browser.

## 12. Expected Output

The application accepts passenger information and generates a satisfaction prediction.

For example:

**Input:**
- Passenger Age
- Type of Travel
- Travel Class
- Flight Distance
- Airline Service Ratings

**Output:**

- Predicted Status: Satisfied / Dissatisfied
- Prediction Probability: Displayed by the application

The prediction depends on the information entered by the user and the patterns learned by the trained model.

## 13. Applications of This Project

This type of prediction system can be useful in the airline industry.

Possible applications include:

- Understanding passenger experiences.
- Identifying passengers who may be dissatisfied.
- Improving airline service quality.
- Supporting customer experience analysis.
- Helping airlines understand factors related to passenger satisfaction.

## 14. Limitations

- The prediction depends on the quality of the training dataset.
- The model cannot guarantee the actual satisfaction of every passenger.
- Predictions are based on patterns learned from historical data.
- The system is intended for educational and analytical purposes.

## 15. Future Improvements

The project can be improved in several ways:

- Compare multiple Machine Learning algorithms.
- Perform more detailed feature selection.
- Improve model performance through hyperparameter tuning.
- Add more interactive visualizations.
- Improve the web application interface.
- Deploy the application online.
- Use additional passenger data to improve prediction quality.

## 16. Conclusion

This project demonstrates how Machine Learning can be used to predict airline passenger satisfaction.

By analyzing passenger information and airline service ratings, the system learns patterns that help classify passengers as satisfied or dissatisfied.

The Random Forest Classifier provides the prediction, while Streamlit makes the system accessible through a simple web interface.

Overall, this project provides practical experience in data exploration, preprocessing, Machine Learning, model evaluation, and web application development using Python.

---

## 👨‍💻 Project Authors

**1. Samrat Anish Paul**  
**2. Priyanti Mohajan Prapti**

**Project Title:** Airline Passenger Satisfaction Prediction System

### GitHub Repositories

**Samrat Anish Paul:**  
[https://github.com/233002712-alt/Airline_Satisfaction_project](https://github.com/233002712-alt/Airline_Satisfaction_project)


⭐ If you find this project interesting, feel free to explore the repository!