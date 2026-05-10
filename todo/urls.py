from django.urls import include, path

from . import views

urlpatterns = [
    path('submit/', views.submit_task, name='submit_task'),
    path('mark_done/<int:task_id>/', views.mark_done, name='mark_done'),
    path('mark_open/<int:task_id>/', views.mark_open, name='mark_open'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('edit/<int:task_id>/', views.edit_task, name='edit_task')
]
