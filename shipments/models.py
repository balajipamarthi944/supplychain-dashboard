from django.db import models

# Create your models here.
class Shipment(models.Model):
    shipment_id = models.CharField(max_length=100)
    order_id = models.CharField(max_length=100)
    shipment_status = models.CharField(max_length=50)
    expected_delivery = models.DateField()
    def __str__(self):
        return self.shipment_id
