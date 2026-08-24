from django.db import models

class profile(models.Model):
    stu_name=models.CharField(max_length=50)
    stu_id=models.IntegerField()
def __str__(self):
    return profile
class Meta:
    vebose_name="profile"
    vebose_name_plural="profiles"