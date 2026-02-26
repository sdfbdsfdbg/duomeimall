from django.db import models

# Create your models here.
class Book(models.Model):
    name=models.CharField(max_length=10)
class Book2(models.Model):
    name=models.CharField(max_length=10)
class PeopleInfo(models.Model):
    name=models.CharField(max_length=10)
    gender=models.BooleanField(default=False)

    book=models.ForeignKey(Book,on_delete=models.CASCADE)