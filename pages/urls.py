from django.urls import path
from . import views

app_name = 'pages'

urlpatterns = [
    path('', views.index, name='index'),         #end point   # // empty space = index ~1002
    path('about', views.about, name='about'),      # end point
]