from django.contrib import admin
from django.urls import path
from tasks import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.index),

    # API endpoints
    path("api/tasks/", views.get_tasks),
    path("api/tasks/create/", views.create_task),
    path("api/tasks/<int:task_id>/", views.get_task),
    path("api/tasks/<int:task_id>/update/", views.update_task),
    path("api/tasks/<int:task_id>/delete/", views.delete_task),
]
