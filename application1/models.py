from django.db import models

class school(models.Model):
    sch_rid=models.IntegerField(unique=True)
    sch_name=models.CharField(max_length=40)
    sch_princ_name=models.CharField(max_length=40)
