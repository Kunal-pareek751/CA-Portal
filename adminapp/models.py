from django.db import models
from majorpro.models import mstuser
from clientapp.models import document


# Create your models here.
class trnassign(models.Model):
    trno=models.AutoField(primary_key=True)
    serviceid=models.IntegerField()
    docid=models.ForeignKey(document,on_delete=models.CASCADE)
    caid=models.ForeignKey(mstuser,on_delete=models.CASCADE)
    clientemail=models.CharField(max_length=60)
    assigndate=models.DateField()
    solutionfile=models.CharField(max_length=60)
    sendstatus=models.IntegerField()
    senddate=models.DateField()
