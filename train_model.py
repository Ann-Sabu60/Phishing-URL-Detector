import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# Load dataset
data = pd.read_csv("dataset/phishing_dataset.csv")

# Selected columns
features = [
    'UsingIP',
    'LongURL',
    'ShortURL',
    'Symbol@',
    'PrefixSuffix-',
    'SubDomains',
    'HTTPS',
    'HTTPSDomainURL'
]

X = data[features]

# Convert dataset values
X = X.replace(-1, 0)

# Labels
y = data['class']

# Convert labels
y = y.replace(-1, 0)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, "model.pkl")

print("Model trained successfully!")