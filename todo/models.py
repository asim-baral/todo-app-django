from django.db import models

# Create your models here.
class Task(models.Model):
    task_name = models.CharField(max_length=500)
    description = models.TextField(null=True)
    due_date = models.DateTimeField(blank=True, null=True)

    is_completed = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.task_name