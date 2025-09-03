
from django.contrib import admin
from django.urls import path
from enroll import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name="home"),
    path('show/', views.show, name="show"),
    path('add/', views.add, name="add"),
    path('delete/<int:userid>/', views.delete, name="delete"),
    path('update/<int:userid>/', views.update, name="update"),




]
