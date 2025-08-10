import pandas as pd

# Load the dataset
file_path = "cropdatasetfinal.csv"
df = pd.read_csv(file_path)

# Display basic information and first few rows
df.info(), df.head()
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import GradientBoostingRegressor, VotingRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Drop rows with missing values
df_clean = df.dropna()

# Encode categorical features
label_enc_area = LabelEncoder()
label_enc_item = LabelEncoder()
df_clean["Area"] = label_enc_area.fit_transform(df_clean["Area"])
df_clean["Item"] = label_enc_item.fit_transform(df_clean["Item"])

# Define features and target
X = df_clean.drop(columns=["Value"])
y = df_clean["Value"]

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale numerical features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train models
gb_model = GradientBoostingRegressor(random_state=42)
knn_model = KNeighborsRegressor(n_neighbors=5)
lr_model = LogisticRegression(max_iter=1000)

gb_model.fit(X_train_scaled, y_train)
knn_model.fit(X_train_scaled, y_train)

# Voting Regressor
voting_model = VotingRegressor(estimators=[("gb", gb_model), ("knn", knn_model)])
voting_model.fit(X_train_scaled, y_train)

# Evaluate models
models = {"Gradient Boosting": gb_model, "KNN": knn_model, "Voting Regressor": voting_model}
results = {}
for name, model in models.items():
    y_pred = model.predict(X_test_scaled)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    results[name] = {"MAE": mae, "R2 Score": r2}

results
import numpy as np

# Encode input values
input_data = ["Albania", "Barley", 1990, 55.7448, 121, 0.0378]
input_encoded = [
    label_enc_area.transform([input_data[0]])[0],  # Encode 'Albania'
    label_enc_item.transform([input_data[1]])[0],  # Encode 'Barley'
    input_data[2], input_data[3], input_data[4], input_data[5]
]

# Scale input data
input_scaled = scaler.transform([input_encoded])

# Predict using the best model (Gradient Boosting)
prediction = gb_model.predict(input_scaled)[0]
print(prediction)
