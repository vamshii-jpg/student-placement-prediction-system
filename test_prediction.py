#!/usr/bin/env python
import os
import sys

# Test the prediction functionality
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier, VotingClassifier
from sklearn.metrics import accuracy_score

try:
    print("Testing placement dataset CSV loading...")
    dataset = pd.read_csv('placement_dataset.csv')
    print(f"Dataset loaded successfully. Shape: {dataset.shape}")
    print(f"Columns: {list(dataset.columns)}")
    print(f"First few rows:")
    print(dataset.head())
    
    print("\nTesting data preprocessing...")
    # Encode categorical variable
    le = LabelEncoder()
    
    dataset['Internship_Experience'] = le.fit_transform(dataset['Internship_Experience'])
    
    # Prepare features and target
    X = dataset.drop(['Placement'], axis=1)
    y = dataset['Placement']
    
    print("Data preprocessing completed successfully!")
    print(f"Features shape: {X.shape}")
    print(f"Target shape: {y.shape}")
    
    # Test a simple prediction
    label_encoder = LabelEncoder()
    y_encoded = label_encoder.fit_transform(y)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.3, random_state=42)
    
    # Simple SVM test
    svm_model = LinearSVC()
    svm_model.fit(X_train, y_train)
    svm_pred = svm_model.predict(X_test)
    svm_accuracy = accuracy_score(y_test, svm_pred) * 100
    
    print(f"\nSVM Model trained successfully! Accuracy: {svm_accuracy:.2f}%")
    
    # Test Logistic Regression
    lr_model = LogisticRegression(random_state=0, solver='lbfgs', max_iter=1000)
    lr_model.fit(X_train, y_train)
    lr_pred = lr_model.predict(X_test)
    lr_accuracy = accuracy_score(y_test, lr_pred) * 100
    
    print(f"Logistic Regression Model trained successfully! Accuracy: {lr_accuracy:.2f}%")
    
    # Test Gradient Boosting
    gb_model = GradientBoostingClassifier()
    gb_model.fit(X_train, y_train)
    gb_pred = gb_model.predict(X_test)
    gb_accuracy = accuracy_score(y_test, gb_pred) * 100
    
    print(f"Gradient Boosting Model trained successfully! Accuracy: {gb_accuracy:.2f}%")
    
    # Test sample prediction
    # Sample: IQ=110, Prev_Sem=7.5, CGPA=7.8, Academic=7, Internship=Yes(1), Extra=5, Communication=7, Projects=2
    sample_input = [[110, 7.5, 7.8, 7, 1, 5, 7, 2]]
    prediction = svm_model.predict(sample_input)[0]
    prediction_label = label_encoder.inverse_transform([prediction])[0]
    
    print(f"\nSample prediction for student with IQ=110, CGPA=7.8, Internship=Yes: {prediction_label}")
    print("\nAll tests passed successfully!")
    
except Exception as e:
    print(f"Error occurred: {str(e)}")
    import traceback
    traceback.print_exc()
