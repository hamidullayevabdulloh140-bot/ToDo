from django.db import models


class StatusChoice(models.TextChoices):
    NEW = 'new', 'New'
    IN_PROGRESS = 'in_progress', 'In Progress'
    FINISHED = 'done', 'Done'


class Todo(models.Model):
    title = models.CharField(max_length=200)
    desc = models.TextField()
    status = models.CharField(max_length=50, choices=StatusChoice.choices, default=StatusChoice.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
