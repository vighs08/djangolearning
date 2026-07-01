from django.urls import path
from .views import ManageStudents
from django.contrib import admin
from django.urls import include, path

urlpatterns = [ 
    path('', include('members.urls')),
    path('admin/', admin.site.urls),
]