from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    expiry_date = models.DateField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.price}€"