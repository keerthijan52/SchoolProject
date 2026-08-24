from django.db import models
class Admition(models.Model):
    stu_name=models.CharField(max_length=50)
    stu_father=models.CharField(max_length=50)
    joinDate=models.DateField()
    fees=models.PositiveIntegerField()
def __str__(self):
    return Admition
class Meta:
    vebose_name="Admition"
    vebose_name_plural="Admitions"