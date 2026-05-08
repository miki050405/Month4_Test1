from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=200)
    def __str__(self):
        return f"{self.name}"
    
class Task(models.Model):
    content = models.TextField()
    is_finished = models.BooleanField(default=False)
    finished_date = models.DateField(null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category,null=True, blank=True,on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.content[:15]}"