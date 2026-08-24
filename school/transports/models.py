from django.db import models

class TransportDetail(models.Model):
    stu_name=models.CharField(max_length=50)
    route=models.CharField(max_length=50)
    fees=models.PositiveIntegerField()
def __str__(self):
    return TransportDetail
class Meta:
    vebose_name="TransportDetail"
    vebose_name_plural="TransportDetails"
class RouteDetail(models.Model):
    route_name=models.CharField(max_length=50)
    
    distance=models.PositiveIntegerField()
    price=models.IntegerField()
def __str__(self):
    return RouteDetail
class Meta:
    vebose_name="RouteDetail"
    vebose_name_plural="RouteDetails"
