from django.db import models

class Student(models.Model):
  student_id = models.CharField(max_length=255)
  firstname = models.CharField(max_length=255)
  lastname = models.CharField(max_length=255)