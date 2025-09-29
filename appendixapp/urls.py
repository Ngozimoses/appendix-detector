from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    
    path('text-to-speech/', views.text_to_speech, name='text_to_speech'),
]