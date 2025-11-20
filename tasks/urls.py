from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list_view, name='task_list'),
    path('add/', views.add_task_view, name='add_task'),
    path('api/tasks/', views.get_tasks_api, name='get_tasks_api'),
    path('api/tasks/create/', views.create_task_api, name='create_task_api'),
    path('api/tasks/<int:task_id>/', views.get_task_api, name='get_task_api'),
    path('api/tasks/<int:task_id>/update/', views.update_task_api, name='update_task_api'),
    path('api/tasks/<int:task_id>/delete/', views.delete_task_api, name='delete_task_api'),
]