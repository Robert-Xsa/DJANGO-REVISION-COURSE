from django.db import models

# Create your models here.
class Student(models.Model):
    full_name = models.CharField(verbose_name='FULL NAME', max_length=200)
    email = models.EmailField(verbose_name='EMAIL')
    age = models.IntegerField(verbose_name='AGE')

    def __str__(self):
        return self.full_name

    