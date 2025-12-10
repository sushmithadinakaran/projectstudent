from django.db import models
CHOICES=[('CE','CE'),('EXTC','EXTC'),('ME','ME'),('AI','AI'),('IT','AI')]

# Create your models here.
class student(models.Model):
    fname=models.CharField(max_length=30)
    lname=models.CharField(max_length=30)
    email=models.EmailField()
    phone=models.PositiveIntegerField()
    branch=models.CharField(max_length=30,choices=CHOICES)
    
 

    def __str__(self):
        return self.fname