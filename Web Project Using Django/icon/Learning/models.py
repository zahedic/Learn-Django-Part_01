# ========================================================================
#  Django Models File:
#  Defines Database Tables for ICON_COMPUTER Management System
# ========================================================================


# --------------  Importing Required Modules and Models --------------
from django.db import models

# -------------------------- Instructor Table --------------------------
'''

class Instructor(models.Model):
    name=models.CharField(max_length=100)
    father_name=models.CharField(max_length=30)
    mother_name=models.CharField(max_length=30)
    email=models.EmailField(unique=True)
    mobile=models.CharField(max_length=15)
    blood_group=models.CharField(max_length=5)
    department=models.CharField(max_length=100)
    expertist=models.CharField(max_length=30)
    picture=models.ImageField(upload_to='instructors/')          # Upload Profile image Store

    
    # ------ String Method  method is used to return 
    # a human-readable string representation of the object.
    def __str__(self):
        return self.name
    
    # -------------------------- Course Table --------------------------
    class Course(models.Model):
        code=models.CharField(max_length=10,unique=10,unique=True)
        title=models.CharField(max_length=100)
        description=models.TextField(max_length=500)
        instructure=models.ForeignKey(instructor,on_delete=models.CASCADE)
        logo=models.ImageField(upload_to='logo/')
        price=models.ImageField()

        def __str__(self):
            return self.title
        
# -------------------------- Student Table --------------------------
class Student(models.Model):
    sid=models.CharField(max_length=20,unique=True)
    name=models.CharField(max_length=100)
    father_name=models.CharField(max_length=30)
    mother_name=models.CharField(max_length=30)
    email=models.EmailField(unique=True)
    mobile=models.CharField(max_length=15)
    blood_group=models.CharField(max_length=5)
    course=models.ForeignKey(course,on_delete=models.CASCADE)
    picture=models.ImageField(upload_to='instructors/')          # Upload Profile image Store

    def __str__(self):
        return self.name

# -------------------------- Result Table --------------------------
class Result(models.Model):
    sid=models.CharField(max_length=20,unique=True)
    name=models.CharField(max_length=100)
    course=models.ForeignKey(course,on_delete=models.CASCADE)
    marks=models.FloatField()
    grade=models.CharField(max_length=5)

    def __str__(self):
        return f"{self.student.name}-{self.course.title}"
    
    
# -------------------------- Upcoming Batch --------------------------
class Upcoming_Batch(models.Model):
    batch_no=models.IntegerField()
    batch_name=models.ForeignKey(course,on_delete=models.CASCADE)
    start_date=models.DateField()
    class_time=models.DateTimeField()
    class_day=models.CharField(max_length=10)

    def __str__(self):
        return self.batch_name

# -------------------------- Blogs Page --------------------------
class Blogs(models.Model):
    blogs_name=models.CharField(max_length=150)
    writers_name=models.CharField(max_length=100)
    date=models.DateField()
    category=models.CharField(max_length=100)
    description=models.TextField()
    picture=models.ImageField(upload_to='blogs/')

'''