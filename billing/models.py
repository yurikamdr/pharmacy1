from django.db import models

class Patient(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    medical_id = models.CharField(max_length=50, unique=True, blank=True, null=True)

    def __str__(self):
        return self.name


class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Bill(models.Model):
    customer = models.ForeignKey('billing.Customer', on_delete=models.CASCADE, null=True, blank=True)
    patient = models.ForeignKey('billing.Patient', on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.patient:
            return f"Bill #{self.id} - Patient: {self.patient.name}"
        elif self.customer:
            return f"Bill #{self.id} - Customer: {self.customer.name}"
        else:
            return f"Bill #{self.id}"

    @property
    def total(self):
        return sum(item.line_total for item in self.items.all())
class BillItem(models.Model):
    bill = models.ForeignKey('billing.Bill', related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey('billing.Product', on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    line_total = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"

    def save(self, *args, **kwargs):
        self.line_total = self.product.price * self.quantity
        super().save(*args, **kwargs)
