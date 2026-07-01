from django.urls import path
from .views import ManageStudents

urlpatterns = [
    path('members/', ManageStudents.as_view()),
]