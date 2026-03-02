# 🎯 Interview Data Analytics & Predictive Scoring System

## 📌 Project Overview

The **Interview Data Analytics & Predictive Scoring System** is a Python-based machine learning project designed to analyze candidate interview performance and generate behavioral insights along with predictive skill-level scoring.

This system uses **Pandas for data analytics** and **Machine Learning models** to evaluate candidates based on multiple interview parameters such as coding ability, communication skills, confidence, and experience.

The goal of this project is to simulate how companies analyze interview performance using data-driven decision making.

---

## 🚀 Features

✅ Candidate performance analytics using Pandas
✅ Behavioral metrics modeling
✅ Skill-level prediction using Machine Learning
✅ Automated candidate insights generation
✅ Predictive scoring system
✅ Structured ML workflow implementation

---

## 🧠 Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **Decision Tree Classifier**
* **VS Code**

---

## 📂 Project Structure

```
Interview_Analytics/
│
├── data.csv        # Candidate interview dataset
├── main.py         # Main analytics and ML pipeline
├── README.md       # Project documentation
└── .venv/          # Virtual environment (ignored in GitHub)
```

---

## 📊 Dataset Description

The dataset contains interview performance metrics:

| Column         | Description               |
| -------------- | ------------------------- |
| Name           | Candidate Name            |
| Coding         | Coding Skill Score        |
| Communication  | Communication Skill Score |
| ProblemSolving | Problem-solving ability   |
| Confidence     | Confidence level          |
| Experience     | Years of experience       |
| SkillLevel     | Actual candidate level    |

---

## ⚙️ How It Works

### 1️⃣ Data Loading

The system loads interview data using Pandas.

### 2️⃣ Behavioral Score Calculation

A weighted behavioral score is calculated:

```
BehaviorScore =
0.3 × Coding +
0.2 × Communication +
0.3 × ProblemSolving +
0.2 × Confidence
```

### 3️⃣ Label Encoding

Skill levels are converted into numeric values for machine learning.

```
Beginner → 0
Intermediate → 1
Advanced → 2
```

### 4️⃣ Machine Learning Model

A **Decision Tree Classifier** is trained to predict candidate skill levels.

### 5️⃣ Prediction & Evaluation

The model predicts candidate performance and calculates accuracy.

### 6️⃣ Insight Generation

Candidates receive automated evaluation:

* Excellent Candidate
* Good Candidate
* Needs Improvement

---

## 🛠️ Installation & Setup

### Step 1: Clone Repository

```
git clone https://github.com/your-username/interview-analytics.git
cd interview-analytics
```

### Step 2: Create Virtual Environment

```
python -m venv .venv
```

### Step 3: Activate Environment

**Windows**

```
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```
pip install pandas numpy scikit-learn matplotlib
```

### Step 5: Run Project

```
python main.py
```

---

## 📈 Example Output

* Behavior Scores calculated
* Skill level predictions generated
* Model accuracy displayed
* Final candidate insights provided

---

## 🎯 Learning Outcomes

This project demonstrates:

* Data preprocessing using Pandas
* Feature engineering
* Machine learning model training
* Predictive analytics
* Performance evaluation techniques

---

## 🔮 Future Improvements

* Web dashboard using Streamlit
* Resume analysis integration
* Candidate ranking system
* Real-time interview analytics
* Visualization dashboard

---

## 👩‍💻 Author

**G. Sri Harshini**
B.Tech Student | Aspiring AI & Data Science Developer

---

## ⭐ Contribution

Feel free to fork, improve, and contribute to this project!

---

## 📜 License

This project is for educational purposes.
