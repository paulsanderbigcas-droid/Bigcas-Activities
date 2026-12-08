from django.db import models


class Entry(models.Model):
    visitor_name = models.CharField(max_length=100)
    note = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.visitor_name} ({self.submitted_at:%Y-%m-%d %H:%M})"
