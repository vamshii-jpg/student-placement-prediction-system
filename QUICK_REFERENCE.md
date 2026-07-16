# Quick Reference Guide

## 🚀 Start the Server
```bash
python manage.py runserver
```

## 🌐 Access URLs

### Student Portal
- **Home:** http://localhost:8000/
- **Register:** http://localhost:8000/Register1/
- **Login:** http://localhost:8000/login/
- **Profile:** http://localhost:8000/ViewYourProfile/
- **Predict:** http://localhost:8000/Predict_Placement/

### Admin Portal
- **Login:** http://localhost:8000/serviceproviderlogin/
- **Train Model:** http://localhost:8000/train_model/
- **View Users:** http://localhost:8000/View_Remote_Users/
- **View Predictions:** http://localhost:8000/View_Predicted_Placement_Type/
- **View Statistics:** http://localhost:8000/View_Predicted_Placement_Ratio/
- **Download Data:** http://localhost:8000/Download_Predicted_DataSets/

## 🔑 Default Credentials

### Admin Login
- **Username:** Admin
- **Password:** Admin

## 📊 Dataset Fields

### Input Features (8):
1. IQ
2. Prev_Sem_Result
3. CGPA
4. Academic_Performance (1-10)
5. Internship_Experience (Yes/No)
6. Extra_Curricular_Score (0-10)
7. Communication_Skills (1-10)
8. Projects_Completed

### Target:
- Placement (Yes/No)

## 🛠️ Common Commands

### Setup
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
```

### Test
```bash
python test_prediction.py
```

### Check for Errors
```bash
python manage.py check
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Collect Static Files
```bash
python manage.py collectstatic
```

## 🤖 ML Models

1. **SVM** - 89.83% accuracy
2. **Logistic Regression** - 89.93% accuracy
3. **Gradient Boosting** - 100% accuracy
4. **Voting Classifier** - Combined prediction

## 📁 Important Files

- `placement_dataset.csv` - Training data
- `manage.py` - Django management
- `Student_Placement/settings.py` - Configuration
- `Student_Placement/urls.py` - URL routing
- `Remote_User/views.py` - Student functions
- `Service_Provider/views.py` - Admin functions

## 🐛 Troubleshooting

### Database Error
```bash
python manage.py migrate
```

### Template Not Found
Check `Student_Placement/settings.py` TEMPLATES setting

### Module Not Found
```bash
pip install -r requirements.txt
```

### Port Already in Use
```bash
python manage.py runserver 8001
```

## 📞 Quick Help

- **Setup Issues:** See SETUP_GUIDE.md
- **Error Fixes:** See ERROR_FIXES_REPORT.md
- **Complete Status:** See FINAL_STATUS.md
- **All Changes:** See CHANGES_SUMMARY.md
