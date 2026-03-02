from tkinter.constants import CASCADE
from django.db import models


class Company (models.Model):
    name = models.CharField(max_length=150, unique=True)
    adress = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)


class Employee (models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=150)
    salary = models.DecimalField (max_digits=10,decimal_places=2)
    age = models.IntegerField()
    position = models.CharField(max_length=100)
    hired_at = models.DateTimeField(auto_now_add=True)


