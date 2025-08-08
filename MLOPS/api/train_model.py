import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

# Sample data
data = {
    'math': [78, 65, 78, 45, 30, 60, 80, 40, 20, 50],
    'science': [20, 68, 45, 82, 63, 81, 20, 40, 60, 90],
    'English': [30, 20, 45, 65, 98, 42, 30, 30, 40, 30],
    'Result': ['FAIL', 'PASS', 'PASS', 'PASS', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'FAIL', 'PASS']
}

# Create DataFrame
df = pd.DataFrame(data)

# Encode target variable
df['Result'] = df['Result'].map({'PASS': 1, 'FAIL': 0})

# Feature and target variables
X = df[['math', 'science', 'English']]
y = df['Result']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Instantiate and train the model
model = LogisticRegression()
model.fit(X_train, y_train)

# Save model to file
joblib.dump(model, 'model.pkl')
