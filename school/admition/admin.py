from django.contrib import admin
from .models import Admition
# Register your models here.
class AdmitionAdmin(admin.ModelAdmin):
    list_display=('id','stu_name','stu_father','joinDate','fees')

admin.site.register(Admition,AdmitionAdmin)