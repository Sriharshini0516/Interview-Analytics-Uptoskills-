# ================== STEP 1: IMPORT ==================
import pandas as pd


# ================== STEP 2: LOAD DATA ==================
data = pd.read_csv("data.csv")

print("Candidate Data:")
print(data)


# ================== STEP 3: BEHAVIOR SCORE ==================
data["BehaviorScore"] = (
    data["Coding"] * 0.3 +
    data["Communication"] * 0.2 +
    data["ProblemSolving"] * 0.3 +
    data["Confidence"] * 0.2
)

print("\nBehavior Scores:")
print(data[["Name", "BehaviorScore"]])


# ================== STEP 4: LABEL ENCODING ==================
from sklearn.preprocessing import LabelEncoder

encoder = LabelEncoder()
data["SkillLevelEncoded"] = encoder.fit_transform(data["SkillLevel"])

print("\nEncoded Skill Levels:")
print(data[["Name","SkillLevel","SkillLevelEncoded"]])


# ================== STEP 5: TRAIN ML MODEL ==================
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Features
X = data[["Coding","Communication","ProblemSolving","Confidence","Experience"]]

# Target
y = data["SkillLevelEncoded"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model training
model = DecisionTreeClassifier()
model.fit(X_train, y_train)


# ================== STEP 6: PREDICTIONS ==================
predictions = model.predict(X_test)

print("\nPredictions:", predictions)


# ================== STEP 7: MODEL ACCURACY ==================
from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, predictions)
print("\nModel Accuracy:", accuracy)


# ================== STEP 8: FINAL INSIGHTS ==================
def insight(score):
    if score >= 85:
        return "Excellent Candidate"
    elif score >= 65:
        return "Good Candidate"
    else:
        return "Needs Improvement"

data["Insight"] = data["BehaviorScore"].apply(insight)

print("\nFinal Insights:")
print(data[["Name","BehaviorScore","Insight"]])