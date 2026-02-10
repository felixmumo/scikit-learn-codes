# create an excel file using openpyxl to have data
from openpyxl import Workbook
# Create a new workbook and select the active worksheet
wb = Workbook()
ws = wb.active
# Add some data to the worksheet
ws['A1'] = 'Hours Studied'
ws['B1'] = 'Pass/Fail'
ws['A2'] = 1
ws['B2'] = 0
ws['A3'] = 2    
ws['B3'] = 0
ws['A4'] = 3
ws['B4'] = 0
ws['A5'] = 4
ws['B5'] = 0
ws['A6'] = 5
ws['B6'] = 1
ws['A7'] = 6
ws['B7'] = 1
ws['A8'] = 7
ws['B8'] = 1
ws['A9'] = 8
ws['B9'] = 1
# Save the workbook to a file
wb.save('student_data.xlsx')
# Now we can read this data in our scikit-learn project
import numpy as np
from openpyxl import load_workbook
# Load the workbook and select the active worksheet
wb = load_workbook('student_data.xlsx')
ws = wb.active
# Read data from the worksheet and create X and y arrays
X = []
y = []
for row in ws.iter_rows(min_row=2, max_row=9, min_col=1, max_col=2):
    X.append([row[0].value])  # Hours Studied
    y.append(row[1].value)    # Pass/Fail
X = np.array(X)
y = np.array(y)
# Now we can proceed with the scikit-learn project using X and y
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
# Step 1: Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)   
# Step 2: Create the model
model = LogisticRegression()
# Step 3: Train the model
model.fit(X_train, y_train)
# Step 4: Make predictions
y_pred = model.predict(X_test)
# Step 5: Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)
# Step 6: Predict for a new student based on user input
hours_studied = int(input("Enter hours studied: "))
result = model.predict([[hours_studied]])
print("Hours Studied:", hours_studied)
if result[0] == 1:
    print("Prediction: Student is likely to PASS")  
else:    print("Prediction: Student is likely to FAIL")
    