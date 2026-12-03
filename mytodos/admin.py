from django.contrib import admin
from mytodos.models import Task, Category



admin.site.register(Category)
admin.site.register(Task)