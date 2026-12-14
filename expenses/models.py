from django.db import models


class Expense(models.Model):
    CATEGORY_CHOICES = [
        ("Food", "Food"),
        ("Travel", "Travel"),
        ("Study", "Study"),
        ("Other", "Other"),
    ]

    PAYMENT_CHOICES = [
        ("UPI", "UPI"),
        ("Cash", "Cash"),
    ]

    title = models.CharField(max_length=120)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="Other")
    payment_mode = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default="UPI")
    note = models.CharField(max_length=160, blank=True)
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.amount}"