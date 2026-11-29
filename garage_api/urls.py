from django.urls import path, include
from garage_api import views

urlpatterns = [
    path('manufactures/', views.manufacturer_list_view),
    path('manufacturer/<int:pk>/', views.manufacturer_detail_view),
    path('cars/', views.CarListAPIView.as_view()),
    path('cars/<int:pk>/', views.CarDetailAPIView.as_view())

]
