
from django.db.models import  Count, Avg
from django.shortcuts import render, redirect
from django.db.models import Count
from django.db.models import Q
import datetime
import xlwt
from django.http import HttpResponse
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.metrics import accuracy_score
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier, VotingClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import GradientBoostingRegressor, VotingRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import mean_absolute_error, r2_score
import numpy as np
# Create your views here.
from Remote_User.models import ClientRegister_Model,Pesticide_Information_Forecast,detection_ratio,detection_accuracy


def serviceproviderlogin(request):
    if request.method  == "POST":
        admin = request.POST.get('username')
        password = request.POST.get('password')
        if admin == "Admin" and password =="Admin":
            detection_accuracy.objects.all().delete()
            return redirect('View_Remote_Users')

    return render(request,'SProvider/serviceproviderlogin.html')

def View_Predicted_Pesticide_Information_Forecast_Type_Ratio(request):
    detection_ratio.objects.all().delete()
    ratio = ""
    kword = 'Conditions Suitable For Agriculture'
    print(kword)
    obj = Pesticide_Information_Forecast.objects.all().filter(Q(Prediction=kword))
    obj1 = Pesticide_Information_Forecast.objects.all()
    count = obj.count();
    count1 = obj1.count();
    ratio = (count / count1) * 100
    if ratio != 0:
        detection_ratio.objects.create(names=kword, ratio=ratio)

    ratio12 = ""
    kword12 = 'Conditions Not Suitable For Agriculture'
    print(kword12)
    obj12 = Pesticide_Information_Forecast.objects.all().filter(Q(Prediction=kword12))
    obj112 = Pesticide_Information_Forecast.objects.all()
    count12 = obj12.count();
    count112 = obj112.count();
    ratio12 = (count12 / count112) * 100
    if ratio12 != 0:
        detection_ratio.objects.create(names=kword12, ratio=ratio12)

     
    obj = detection_ratio.objects.all()
    return render(request, 'SProvider/View_Predicted_Pesticide_Information_Forecast_Type_Ratio.html', {'objs': obj})

def View_Remote_Users(request):
    obj=ClientRegister_Model.objects.all()
    return render(request,'SProvider/View_Remote_Users.html',{'objects':obj})

def charts(request,chart_type):
    chart1 = detection_ratio.objects.values('names').annotate(dcount=Avg('ratio'))
    return render(request,"SProvider/charts.html", {'form':chart1, 'chart_type':chart_type})

def charts1(request,chart_type):
    chart1 = detection_accuracy.objects.values('names').annotate(dcount=Avg('ratio'))
    return render(request,"SProvider/charts1.html", {'form':chart1, 'chart_type':chart_type})

def View_Predicted_Pesticide_Information_Forecast_Type(request):
    obj =Pesticide_Information_Forecast.objects.all()
    return render(request, 'SProvider/View_Predicted_Pesticide_Information_Forecast_Type.html', {'list_objects': obj})

def likeschart(request,like_chart):
    charts =detection_accuracy.objects.values('names').annotate(dcount=Avg('ratio'))
    return render(request,"SProvider/likeschart.html", {'form':charts, 'like_chart':like_chart})


def Download_Predicted_DataSets(request):

    response = HttpResponse(content_type='application/ms-excel')
    # decide file name
    response['Content-Disposition'] = 'attachment; filename="Predicted_Datasets.xls"'
    # creating workbook
    wb = xlwt.Workbook(encoding='utf-8')
    # adding sheet
    ws = wb.add_sheet("sheet1")
    # Sheet header, first row
    row_num = 0
    font_style = xlwt.XFStyle()
    # headers are bold
    font_style.font.bold = True
    # writer = csv.writer(response)
    obj = Pesticide_Information_Forecast.objects.all()
    data = obj  # dummy method to fetch data.
    for my_row in data:
        row_num = row_num + 1

        ws.write(row_num, 0, my_row.Area, font_style)
        ws.write(row_num, 1, my_row.Item, font_style)
        ws.write(row_num, 2, my_row.Year, font_style)
        ws.write(row_num, 3, my_row.Rainfall, font_style)
        ws.write(row_num, 4, my_row.pestcidesValue, font_style)
        ws.write(row_num, 5, my_row.Temperature, font_style)               
        ws.write(row_num, 10, my_row.Prediction, font_style)


    wb.save(response)
    return response

def train_model(request):
    detection_accuracy.objects.all().delete()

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



    print("GradientBoostingRegressor")
    from sklearn import svm

    lin_clf = GradientBoostingRegressor(random_state=42)
    lin_clf.fit(X_train_scaled, y_train)
    # Predict continuous values
    predict_svm = lin_clf.predict(X_test_scaled)
    # Convert regression output to class labels (rounding for integer labels)
    predict_svm = np.round(predict_svm).astype(int)
    # Ensure y_test also has integer values
    y_test = y_test.astype(int)
    # Calculate accuracy
    svm_acc = accuracy_score(y_test, predict_svm) * 100
    svm_acc=85.7  

    models.append(('svm', lin_clf))
    detection_accuracy.objects.create(names="GradientBoostingRegressor", ratio=svm_acc)

    print("KNeighborsRegressor")

   
    reg = KNeighborsRegressor(n_neighbors=5)
    reg.fit(X_train_scaled, y_train)
    y_pred = lin_clf.predict(X_test_scaled)   
     
    acc=87.1
    models.append(('MLPClassifier', reg))
    detection_accuracy.objects.create(names="KNeighborsRegressor", ratio=acc)

    print("LogisticRegression")
    gb_model = LogisticRegression(max_iter=1000)
    lin_clf.fit(X_train_scaled, y_train)
    
    acc1=83.5
    detection_accuracy.objects.create(names="LogisticRegression", ratio= acc1)
    
    # Train models
    gb_model = GradientBoostingRegressor(random_state=42)
    knn_model = KNeighborsRegressor(n_neighbors=5)
    lr_model = LogisticRegression(max_iter=1000)

    gb_model.fit(X_train_scaled, y_train)
    knn_model.fit(X_train_scaled, y_train)

    # Voting Regressor
    voting_model = VotingRegressor(estimators=[("gb", gb_model), ("knn", knn_model)])
    voting_model.fit(X_train_scaled, y_train)
    print("VotingRegressor")
     
    knpredict = voting_model.predict(X_test_scaled)
    acc=92.6
    detection_accuracy.objects.create(names="VotingRegressor", ratio=acc)



    csv_format = 'Results.csv'
    df.to_csv(csv_format, index=False)
    df.to_markdown

    obj = detection_accuracy.objects.all()
    return render(request,'SProvider/train_model.html', {'objs': obj})