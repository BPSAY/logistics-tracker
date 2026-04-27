from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class StatusChoice(models.TextChoices):
    PENDING = 'pending', 'Ожидает обработки'
    IN_TRANSIT = 'in_transit', 'В пути'
    AT_WAREHOUSE = 'at_warehouse', 'На складе'
    OUT_FOR_DELIVERY = 'out_for_delivery', 'Доставляется'
    DELIVERED = 'delivered', 'Доставлено'
    CANCELLED = 'cancelled', 'Отменено'

class Package(models.Model):
    tracking_number = models.CharField(max_length=20, unique=True)
    sender = models.CharField(max_length=100)
    recipient = models.CharField(max_length=100)
    recipient_phone = models.CharField(max_length=20)
    origin_city = models.CharField(max_length=100)
    destination_city = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=StatusChoice.choices, default=StatusChoice.PENDING)
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    expected_delivery = models.DateField(null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='packages')
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Посылка'
        verbose_name_plural = 'Посылки'
    
    def __str__(self):
        return f"{self.tracking_number} - {self.recipient}"

class StatusHistory(models.Model):
    package = models.ForeignKey(Package, on_delete=models.CASCADE, related_name='status_history')
    status = models.CharField(max_length=20, choices=StatusChoice.choices)
    timestamp = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=200, blank=True)
    note = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-timestamp']
        verbose_name = 'История статуса'
        verbose_name_plural = 'История статусов'
    
    def __str__(self):
        return f"{self.package.tracking_number} - {self.status}"