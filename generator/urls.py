from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('download/<int:dataset_id>/', views.download_dataset, name='download_dataset'),
]
