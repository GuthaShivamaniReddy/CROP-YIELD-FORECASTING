from django.db.models import Count
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder 
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.neural_network import MLPClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score
import pandas as pd 
import numpy as np
# Create your views here.
from Remote_User.models import ClientRegister_Model,Pesticide_Information_Forecast,detection_ratio,detection_accuracy

def login(request):


    if request.method == "POST" and 'submit1' in request.POST:

        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            enter = ClientRegister_Model.objects.get(username=username,password=password)
            request.session["userid"] = enter.id

            return redirect('ViewYourProfile')
        except:
            pass

    return render(request,'RUser/login.html')

def index(request):
    return render(request, 'RUser/index.html')

def Add_DataSet_Details(request):

    return render(request, 'RUser/Add_DataSet_Details.html', {"excel_data": ''})


def Register1(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phoneno = request.POST.get('phoneno')
        country = request.POST.get('country')
        state = request.POST.get('state')
        city = request.POST.get('city')
        address = request.POST.get('address')
        gender = request.POST.get('gender')
        ClientRegister_Model.objects.create(username=username, email=email, password=password, phoneno=phoneno,
                                            country=country, state=state, city=city,address=address,gender=gender)

        obj = "Registered Successfully"
        return render(request, 'RUser/Register1.html',{'object':obj})
    else:
        return render(request,'RUser/Register1.html')

def ViewYourProfile(request):
    userid = request.session['userid']
    obj = ClientRegister_Model.objects.get(id= userid)
    return render(request,'RUser/ViewYourProfile.html',{'object':obj})


def Predict_Pesticide_Information_Forecast(request):
    if request.method == "POST":

        if request.method == "POST":

            Area = request.POST.get('Area')
            Item = request.POST.get('Item')
            Year = int(request.POST.get('Year'))
            Rainfall = float(request.POST.get('Rainfall'))
            pestcidesValue = int(request.POST.get('pestcidesValue'))
            Temperature = float(request.POST.get('Temperature'))
            
            

        models = []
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
        input_data = [Area, Item, Year, Rainfall, pestcidesValue, Temperature]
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
        
         
        Pesticide_Information_Forecast.objects.create(
        Area=Area,
        Item=Item,
        Year=Year,
        Rainfall=Rainfall,
        pestcidesValue=pestcidesValue,
        Temperature=Temperature,               
        Prediction=prediction)

        return render(request, 'RUser/Predict_Pesticide_Information_Forecast.html',{'objs': prediction})
    return render(request, 'RUser/Predict_Pesticide_Information_Forecast.html')



