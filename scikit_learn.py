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

# Step 3: Create the model
model = LogisticRegression()

# Step 4: Train the model
model.fit(X_train, y_train)

# Step 5: Make predictions
y_pred = model.predict(X_test)

# Step 6: Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)

# Step 7: Predict for a new student
hours_studied = [[5]]
result = model.predict(hours_studied)

print("Hours Studied:", hours_studied[0][0])

if result[0] == 1:
    print("Prediction: Student is likely to PASS")
else:
    print("Prediction: Student is likely to FAIL")
