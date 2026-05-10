from django.db import models
from django.contrib.auth.models import User

class ReturnProduct(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('MATCHED', 'Matched'),
        ('COMPLETED', 'Completed'),
    ]

    returner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='returns')
    buyer = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='purchases')
    product_name = models.CharField(max_length=255)
    order_id = models.CharField(max_length=100)
    
    # Coordinates for 10km Radius Logic
    latitude = models.FloatField()
    longitude = models.FloatField()
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} ({self.status})"