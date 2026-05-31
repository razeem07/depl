from django.urls import path
from . import views

app_name = 'doctors'

urlpatterns = [
    path('', views.DoctorListView.as_view(), name='list'),
    path('add/', views.DoctorCreateView.as_view(), name='add'),
    path('edit/<int:pk>/', views.DoctorUpdateView.as_view(), name='edit'),
    path('delete/<int:pk>/', views.DoctorDeleteView.as_view(), name='delete'),
]