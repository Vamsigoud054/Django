from django.db import models

class ProductManagement(models.Model):

    Id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    status = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'product_management'

class Product(models.Model):

    Id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'product'

class Units(models.Model):
    Id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    abbreviation = models.CharField(max_length=100)

    def __str__(self):
        return self.abbreviation

    class Meta:
        db_table = 'units'


class Supplier(models.Model):
    Id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    status = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'supplier'














