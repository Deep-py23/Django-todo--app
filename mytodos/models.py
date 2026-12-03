from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=50)

    class Meta:
        verbose_name = 'categories'

    def __str__(self):
        return self.name


class Task(models.Model):
    title = models.CharField(max_length=60)
    description = models.TextField(null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now= True)
    category = models.ForeignKey(Category,
                                  on_delete=models.SET_NULL, 
                                  null=True, blank = True,
                                  related_name='tasks')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title