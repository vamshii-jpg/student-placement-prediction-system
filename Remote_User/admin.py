from django.contrib import admin
from .models import ClientRegister_Model, Placement_Prediction, detection_accuracy, detection_ratio

# Register your models here.
admin.site.register(ClientRegister_Model)
admin.site.register(Placement_Prediction)
admin.site.register(detection_accuracy)
admin.site.register(detection_ratio)
