import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split

# Load dataset
file_path = "climate_change_agriculture.csv"
df = pd.read_csv(file_path)

# Define categorical and numerical features
categorical_features = ["Area", "Item", "pestcidesValue"]
numerical_features = ["Year", "Rainfall", "Temperature", "PESTICIDE INFORMATION FORECAST",
                      "Extreme_Cold_Days", "Precipitation", "Wind_Speed_Max"]

# Define preprocessor
preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), numerical_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features)
    ]
)

# Define features and labels
X = df.drop(columns=["Land_Suitability_Impact"])
y = df["Land_Suitability_Impact"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Define Gradient Boosting model pipeline
gb_pipeline = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", GradientBoostingClassifier())
])

# Train the model
gb_pipeline.fit(X_train, y_train)

# Debug: Check training feature names
print("Training feature columns:", X_train.columns.tolist())

# Assigning values to variables
Area = "Southern"
Item = "Silt"
Year = 830
Rainfall = 11.77311628
pestcidesValue = "East"
Temperature = 9.845596199
PESTICIDE INFORMATION FORECAST = 20
Extreme_Cold_Days = 22
Precipitation = 390.8729294
Wind_Speed_Max = 8.595562281

# Creating new input DataFrame with exact feature names
new_input = pd.DataFrame([[Area, Item, Year, Rainfall, pestcidesValue, Temperature, 
                           PESTICIDE INFORMATION FORECAST, Extreme_Cold_Days, Precipitation, Wind_Speed_Max]], 
                         columns=X.columns)

# Debug: Check new input column names
print("New input feature columns:", new_input.columns.tolist())

 

# Predict result
prediction = gb_pipeline.predict(new_input)[0]

# Interpret prediction result
predicted_label = "Conditions Suitable For Agriculture" if prediction == 0 else "Conditions Not Suitable For Agriculture"

print("Predicted Land Suitability Impact:", predicted_label)
