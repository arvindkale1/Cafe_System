from django.db import models
from django.contrib.auth.models import User

class Dish(models.Model):
    DISH_TYPE = (
        ('veg', 'Veg'),
        ('nonveg', 'Non-Veg'),
    )

    name = models.CharField(max_length=100)
    description = models.TextField()
    dish_type = models.CharField(max_length=20, choices=DISH_TYPE)
    price = models.IntegerField()
    quantity = models.IntegerField()
    image = models.ImageField(upload_to='dishes/', default='dishes/default.jpg')

    def __str__(self):
        return self.name


class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    dish = models.ForeignKey('Dish', on_delete=models.CASCADE)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"{self.customer.username} - {self.dish.name}"
