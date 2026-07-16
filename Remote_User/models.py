from django.db import models

# Create your models here.
from django.db.models import CASCADE


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    gender= models.CharField(max_length=30)
    address= models.CharField(max_length=30)


class Placement_Prediction(models.Model):

    IQ= models.CharField(max_length=300)
    Prev_Sem_Result= models.CharField(max_length=300)
    CGPA= models.CharField(max_length=300)
    Academic_Performance= models.CharField(max_length=300)
    Internship_Experience= models.CharField(max_length=300)
    Extra_Curricular_Score= models.CharField(max_length=300)
    Communication_Skills= models.CharField(max_length=300)
    Projects_Completed= models.CharField(max_length=300)
    Prediction= models.CharField(max_length=300)

class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)

class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)



