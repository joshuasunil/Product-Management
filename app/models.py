from django.db import models

# Create your models here.

class CategoryChoices(models.TextChoices):

    ELECTRONICS = 'Electronics' , 'Electronics'

    CLEANING = 'Cleaning' , 'Cleaning'

    GROCERY = 'Grocery' , 'Grocery'

class Product(models.Model):

    product_name = models.CharField(max_length=30)

    product_code=models.IntegerField()

    category = models.CharField(max_length=25 , choices= CategoryChoices.choices)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    stock_quantity = models.IntegerField()

    def __str__(self):

        return self.product_name


    class Meta:

        verbose_name = 'Product'  

        verbose_name_plural= 'Products' 