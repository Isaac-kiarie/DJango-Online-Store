from email.policy import default
from django.db import models
import datetime




# Category model
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'


# Product model
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(default='no description', max_length=500, blank=True, null=True)
    price = models.DecimalField(default=0 ,max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)
    # add sales 
    is_on_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return self.name

# Customer details model
class Customer(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=100)
    address = models.TextField()

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
    class Meta:
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'


# Customer's order model
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    phone = models.CharField(max_length=15, default='')
    order_date = models.DateTimeField(auto_now_add=True)
    address = models.CharField(max_length=50, default='', blank=True)
    status = models.CharField(max_length=50, default='Pending')

    def __str__(self):
        return f'Order {self.product.name} by {self.customer.first_name}'

