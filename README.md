# Student Placement Prediction System

This Django application predicts student placement status using machine learning algorithms based on academic performance and skills.

## Project Overview

The system analyzes student data including IQ, academic performance, internship experience, and other factors to predict whether a student will be placed in a company or not.

## Features

### Dataset
The system works with `placement_dataset.csv` containing student data with the following features:
- **IQ**: Intelligence Quotient score
- **Prev_Sem_Result**: Previous semester result/grade
- **CGPA**: Cumulative Grade Point Average
- **Academic_Performance**: Academic performance rating (1-10)
- **Internship_Experience**: Whether student has internship experience (Yes/No)
- **Extra_Curricular_Score**: Extra-curricular activities score (0-10)
- **Communication_Skills**: Communication skills rating (1-10)
- **Projects_Completed**: Number of projects completed
- **Placement**: Target variable (Yes/No for Placed/Not Placed)

### Machine Learning Models
- **SVM (Support Vector Machine)**: Linear classification
- **Logistic Regression**: Probabilistic classification
- **Gradient Boosting Classifier**: Ensemble learning method
- **Voting Classifier**: Combines all models for improved accuracy

### User Roles

#### Remote Users (Students)
- Register and login to the system
- View their profile
- Input student details for placement prediction
- Get real-time placement prediction results

#### Service Provider (Admin)
- Login with admin credentials
- View all registered users
- Train machine learning models on the dataset
- View prediction accuracy for different algorithms
- View placement ratio statistics (Placed vs Not Placed)
- View all predicted placement records
- Download predicted datasets as Excel files
- Visualize data through charts and graphs

## Technical Stack
- **Backend**: Django 3.0+
- **Database**: SQLite/MySQL
- **Machine Learning**: scikit-learn
- **Data Processing**: pandas, numpy
- **Frontend**: HTML, CSS, Bootstrap
- **Charts**: Chart.js for data visualization

## Installation

1. Install required packages:
```bash
pip install django pandas numpy scikit-learn xlwt
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Start the development server:
```bash
python manage.py runserver
```

4. Access the application:
- Remote User: http://localhost:8000/
- Service Provider: http://localhost:8000/serviceproviderlogin/

## Default Admin Credentials
- Username: Admin
- Password: Admin

## Testing
Run the test script to verify the prediction functionality:
```bash
python test_prediction.py
```

## Project Structure
```
├── Remote_User/          # Student user module
│   ├── models.py        # Database models
│   ├── views.py         # View functions
│   └── forms.py         # Form definitions
├── Service_Provider/     # Admin module
│   ├── models.py
│   └── views.py
├── Template/            # HTML templates
│   └── htmls/
│       ├── RUser/       # Student templates
│       └── SProvider/   # Admin templates
├── placement_dataset.csv # Training dataset
├── Results.csv          # Processed results
└── manage.py           # Django management script
```

## Usage Flow

1. **Student Registration**: New students register with their details
2. **Student Login**: Students login to access the prediction system
3. **Input Details**: Students enter their academic and skill information
4. **Get Prediction**: System predicts placement status using trained models
5. **Admin Analytics**: Admin can view statistics, train models, and analyze data

## Model Performance
The system displays accuracy metrics for each algorithm:
- Training and testing accuracy
- Classification reports
- Confusion matrices
- Ensemble voting results

## Data Privacy
- Student data is securely stored in the database
- Only authorized users can access prediction features
- Admin has read-only access to user information
