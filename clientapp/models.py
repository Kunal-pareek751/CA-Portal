from django.db import models
from majorpro.models import mstuser

# Create your models here.
class document(models.Model):
    docid=models.AutoField(primary_key=True)
    serviceid=models.CharField(max_length=50)
    docfile=models.CharField(max_length=60)
    emailid=models.CharField(max_length=45)
    submitdate=models.DateField()
    paymentstatus=models.IntegerField()
    workstatus=models.CharField(max_length=20)
    mstuser=models.ForeignKey(mstuser,on_delete=models.CASCADE)