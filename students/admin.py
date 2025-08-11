from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id','name','email','grade','age','created_at')
    search_fields = ('name','email','grade')
    list_filter = ('grade',)
