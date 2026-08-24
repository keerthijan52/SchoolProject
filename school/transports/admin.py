from django.contrib import admin
from  .models import TransportDetail,RouteDetail

# Register your models here.
class TransportAdmin(admin.ModelAdmin):
    list_display=('id','stu_name','route','fees')

admin.site.register(TransportDetail,TransportAdmin)

class RouteAdmin(admin.ModelAdmin):
    list_display=('id','route_name','distance','price')

admin.site.register(RouteDetail,RouteAdmin)