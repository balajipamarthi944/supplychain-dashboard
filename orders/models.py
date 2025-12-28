from django.db import models

# Create your models here.
class Order(models.Model):
    order_id = models.CharField(max_length=100)
    customer_name = models.CharField(max_length=100)
    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    status = models.CharField(max_length=50)
    order_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.order_id
