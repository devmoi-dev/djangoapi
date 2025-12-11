from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.index, name='api-index'),
    path('s', views.index2, name='api-index2'),
    path('ss', views.index3, name='api-index3'),
    path('post', views.save_post_data, name='save_post_data')

]
