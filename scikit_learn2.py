#scikit learn 2
# -----------------------------------------
# Simple Scikit-learn Project
# Student Pass / Fail Prediction
# -----------------------------------------
# Import required libraries
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
# Step 1: Create dataset
# X = Hours studied
X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
# y = Pass (1) or Fail (0)
y = np.array([0, 0, 0, 0, 1, 1, 1, 1])
# Step 2: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)   
# Step 3: modify to capture user input for hours studied
hours_studied = int(input("Enter hours studied: "))
# Step 4: Create the model
model = LogisticRegression()
# Step 5: Train the model
model.fit(X_train, y_train)
# Step 6: Make predictions
y_pred = model.predict(X_test)
# Step 7: Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)
# Step 8: Predict for a new student based on user input
result = model.predict([[hours_studied]])
print("Hours Studied:", hours_studied)
if result[0] == 1:
    print("Prediction: Student is likely to PASS")
else:
    print("Prediction: Student is likely to FAIL")
    