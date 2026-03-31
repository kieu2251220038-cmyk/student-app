from django.db import models

class Student(models.Model):
    full_name = models.CharField(max_length=100)
    student_code = models.CharField(max_length=20, unique=True)
    class_name = models.CharField(max_length=50)
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name