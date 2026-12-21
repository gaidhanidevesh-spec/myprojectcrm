from django.db import models


# Create your models here.
class Student(models.Model):
    Name = models.CharField(max_length=120)
    Qualification = models.CharField(max_length=100)
    Email = models.EmailField(max_length=100)
    Course = models.CharField(max_length=100)
    FeesRange = models.CharField(max_length=100)
    MobileNumber = models.CharField(max_length=100)
    Location = models.CharField(max_length=100)


class Teacher(models.Model):
    Name = models.CharField(max_length=120)
    Degree = models.CharField(max_length=100)
    Email = models.EmailField(max_length=100)
    Course = models.CharField(max_length=100)
    PerHour = models.CharField(max_length=100)
    Mobile = models.CharField(max_length=100)
    Location = models.CharField(max_length=100)
    Upload_Photo = models.ImageField(upload_to='images/')
    Resume = models.FileField(upload_to='pdfs/')
    
class collage(models.Model):
    Collage_Name = models.CharField(max_length=150)
    Subject = models.CharField(max_length=100)
    Email_id = models.EmailField(max_length=100)
    Mobile = models.CharField(max_length=100)
    Duration = models.CharField(max_length=100)


    
