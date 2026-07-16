from django.db.models import Count
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier, VotingClassifier
from sklearn.metrics import accuracy_score
# Create your views here.
from Remote_User.models import ClientRegister_Model,Placement_Prediction,detection_ratio,detection_accuracy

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


def Predict_Placement(request):
    if request.method == "POST":

        IQ= request.POST.get('IQ')
        Prev_Sem_Result= request.POST.get('Prev_Sem_Result')
        CGPA= request.POST.get('CGPA')
        Academic_Performance= request.POST.get('Academic_Performance')
        Internship_Experience= request.POST.get('Internship_Experience')
        Extra_Curricular_Score= request.POST.get('Extra_Curricular_Score')
        Communication_Skills= request.POST.get('Communication_Skills')
        Projects_Completed= request.POST.get('Projects_Completed')

        models = []
        dataset = pd.read_csv('placement_dataset.csv')
        
        # Encode categorical variable
        from sklearn.preprocessing import LabelEncoder
        le = LabelEncoder()
        
        dataset['Internship_Experience'] = le.fit_transform(dataset['Internship_Experience'])
        
        # Prepare features and target
        X = dataset.drop(['Placement'], axis=1)
        y = dataset['Placement']

        # Encode the target variable (Placement) 
        label_encoder = LabelEncoder()
        y_encoded = label_encoder.fit_transform(y)

        # Split the data into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.3, random_state=42)

        # SVM Model
        print("SVM")
        from sklearn import svm

        lin_clf = svm.LinearSVC()
        lin_clf.fit(X_train, y_train)
        predict_svm = lin_clf.predict(X_test)
        svm_acc = accuracy_score(y_test, predict_svm) * 100
        print("ACCURACY")
        print(svm_acc)
        print("CLASSIFICATION REPORT")
        print(classification_report(y_test, predict_svm))
        print("CONFUSION MATRIX")
        print(confusion_matrix(y_test, predict_svm))
        models.append(('svm', lin_clf))

        print("Logistic Regression")

        from sklearn.linear_model import LogisticRegression

        reg = LogisticRegression(random_state=0, solver='lbfgs', max_iter=1000).fit(X_train, y_train)
        y_pred = reg.predict(X_test)
        print("ACCURACY")
        print(accuracy_score(y_test, y_pred) * 100)
        print("CLASSIFICATION REPORT")
        print(classification_report(y_test, y_pred))
        print("CONFUSION MATRIX")
        print(confusion_matrix(y_test, y_pred))
        models.append(('logistic', reg))

        print("Gradient Boosting Classifier")
        gb_model = GradientBoostingClassifier()
        gb_model.fit(X_train, y_train)
        dtcpredict = gb_model.predict(X_test)
        print("ACCURACY")
        print(accuracy_score(y_test, dtcpredict) * 100)
        print("CLASSIFICATION REPORT")
        print(classification_report(y_test, dtcpredict))
        print("CONFUSION MATRIX")
        print(confusion_matrix(y_test, dtcpredict))
        models.append(('GradientBoostingClassifier', gb_model))

        classifier = VotingClassifier(models)
        classifier.fit(X_train, y_train)
        y_pred = classifier.predict(X_test)

        # Prepare input for prediction
        internship_encoded = 1 if Internship_Experience == 'Yes' else 0
        
        # Input for prediction
        input_data = [[float(IQ), float(Prev_Sem_Result), float(CGPA), 
                      float(Academic_Performance), internship_encoded, 
                      float(Extra_Curricular_Score), float(Communication_Skills), 
                      float(Projects_Completed)]]
        
        predicted_class_index = classifier.predict(input_data)[0]
        predicted_class = label_encoder.inverse_transform([predicted_class_index])[0]
        
        Placement_Prediction.objects.create(
        IQ=IQ,
        Prev_Sem_Result=Prev_Sem_Result,
        CGPA=CGPA,
        Academic_Performance=Academic_Performance,
        Internship_Experience=Internship_Experience,
        Extra_Curricular_Score=Extra_Curricular_Score,
        Communication_Skills=Communication_Skills,
        Projects_Completed=Projects_Completed,
        Prediction=predicted_class)

        return render(request, 'RUser/Predict_Placement.html',{'objs': predicted_class})
    return render(request, 'RUser/Predict_Placement.html')



