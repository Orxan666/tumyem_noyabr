from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from . import views

app_name='core'
urlpatterns = [
    
    path('',views.home , name="home"),
    path('about/',views.about , name="about"),
    
]



