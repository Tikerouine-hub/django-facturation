from django.db import models
from products.models import Product


class Invoice(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice #{self.id}"

    @property
    def total(self):
        return sum(item.total for item in self.items.all())


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(
        Invoice,
        related_name='items',
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    quantity = models.PositiveIntegerField(default=1)

    @property
    def total(self):
        if self.product and self.quantity:
            return self.product.price * self.quantity
        return 0