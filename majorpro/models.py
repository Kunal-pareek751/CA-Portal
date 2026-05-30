from django.db import models

class mstuser(models.Model):
    sno=models.AutoField(primary_key=True)
    name=models.CharField(max_length=25)
    mobile=models.BigIntegerField()
    pannumber=models.CharField(max_length=10)
    address=models.CharField(max_length=60)
    emailid=models.CharField(max_length=45,unique=True)
    password=models.CharField(max_length=13)
    qualification=models.CharField(max_length=20)
    experience=models.CharField(max_length=20)
    role=models.CharField(max_length=10)
    status=models.CharField(max_length=20)
    info=models.CharField(max_length=10)



class paymentdetail(models.Model):
    paymentnumber=models.AutoField(primary_key=True)
    emailid=models.CharField(max_length=45)
    paymentdetail=models.DateField()
    