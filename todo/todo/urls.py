from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.signup, name='signup'),
    path('loginn/', views.loginn, name='loginn'),
    path('todopage/', views.todo, name='todopage'),
    path('signout/', views.signout, name='signout'),
    path('edit_todo/<int:id>/', views.edit_todo, name='edit_todo'),
    path('delete_todo/<int:id>/', views.delete_todo, name='delete_todo'),
]