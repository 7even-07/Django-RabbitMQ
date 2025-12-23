from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=100)
    desc = models.TextField()

    def __str__(self):
        return self.name
    
    class Meta:
        db_table = "items"