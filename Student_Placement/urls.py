"""
URL Configuration for Student_Placement project
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from Remote_User import views as ruser
from Service_Provider import views as sprovider

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Remote User URLs
    path('', ruser.index, name='index'),
    path('login/', ruser.login, name='login'),
    path('Register1/', ruser.Register1, name='Register1'),
    path('ViewYourProfile/', ruser.ViewYourProfile, name='ViewYourProfile'),
    path('Predict_Placement/', ruser.Predict_Placement, name='Predict_Placement'),
    
    # Service Provider URLs
    path('serviceproviderlogin/', sprovider.serviceproviderlogin, name='serviceproviderlogin'),
    path('View_Remote_Users/', sprovider.View_Remote_Users, name='View_Remote_Users'),
    path('train_model/', sprovider.train_model, name='train_model'),
    path('View_Predicted_Placement_Type/', sprovider.View_Predicted_Placement_Type, name='View_Predicted_Placement_Type'),
    path('View_Predicted_Placement_Ratio/', sprovider.View_Predicted_Placement_Ratio, name='View_Predicted_Placement_Ratio'),
    path('Download_Predicted_DataSets/', sprovider.Download_Predicted_DataSets, name='Download_Predicted_DataSets'),
    path('charts/<str:chart_type>/', sprovider.charts, name='charts'),
    path('charts1/<str:chart_type>/', sprovider.charts1, name='charts1'),
    path('likeschart/<str:like_chart>/', sprovider.likeschart, name='likeschart'),
]

# Serve static and media files during development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
