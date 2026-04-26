from django.contrib import admin
from django.urls import path
from HousePrediction import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('predict/', views.predict),
    path('result/', views.result),   # 👈 FIXED
]