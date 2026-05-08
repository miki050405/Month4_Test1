"""
URL configuration for todoapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from tasks.views import (
    home,
    tasks,
    finished_tasks,
    unfinished_tasks,
    create_task,
    edit_task,
    delete_task,
    finish_task)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name = 'home'),
    path('tasks/',tasks,name = 'tasks'),
    path('finished_tasks/',finished_tasks,name = 'finished_tasks'),
    path('unfinished_tasks/',unfinished_tasks,name = 'unfinished_tasks'),
    path('tasks/create', create_task, name = "create_task"),
    path('tasks/<int:pk>/edit/', edit_task, name = "edit_task"),
    path('tasks/<int:id>/delete/', delete_task, name = 'delete_task'),
    path('tasks/<int:id>/finish/',finish_task, name = 'finish_task'),
]
