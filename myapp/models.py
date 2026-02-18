from django.db import models

# Create your models here.
class rentalproducts(models.Model):
    code=models.IntegerField()
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    rentalprice=models.IntegerField()
    file=models.ImageField(upload_to='images/')
    available=models.IntegerField()
class userreg(models.Model):
    email = models.EmailField(max_length=50)
    phone = models.CharField(max_length=10)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=128)
    rights = models.CharField(max_length=15, default='user')



class customerrequest(models.Model):
    uid = models.IntegerField()
    uname = models.CharField(max_length=50)
    tid = models.IntegerField()
    tname = models.CharField(max_length=50)
    dfrom = models.DateField()
    dto = models.DateField()
    nofdays = models.IntegerField()
    rent = models.IntegerField()
    trent = models.IntegerField()
    status = models.CharField(max_length=15, default='New Request')

class booking(models.Model):
    tid=models.IntegerField()
    bdate=models.DateField()