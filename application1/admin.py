from django.contrib import admin

from application1.models import school

class school_amdin(admin.ModelAdmin):
    list_display=['sch_rid','sch_name','sch_princ_name']
admin.site.register(school,school_amdin)


