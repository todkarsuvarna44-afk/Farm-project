from django.db import models

class FarmItem(models.Model):
    CATEGORY_CHOICES = [
        ('Tree', 'Tree'),
        ('Crop', 'Crop'),
        ('Flower', 'Flower'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    image = models.ImageField(upload_to='farm_items')

    def __str__(self):         
        return self.name
