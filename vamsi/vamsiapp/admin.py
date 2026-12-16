from django.contrib import admin

from vamsiapp.models import ProductManagement, Product, Units, Supplier


@admin.register(ProductManagement)

class ProductManagementAdmin(admin.ModelAdmin):

    list_display = ["Id","name","description","status"]
    ordering = ['Id']
    list_per_page = 7
    search_fields = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = ["Id","name","description"]
    ordering = ['Id']
    list_per_page = 7
    search_fields = ['name']

@admin.register(Units)
class UnitsAdmin(admin.ModelAdmin):

    list_display = ["Id","name","abbreviation"]
    ordering = ['Id']
    list_per_page = 7
    search_fields = ['abbreviation']


@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):

    list_display = ["Id","name","email","phone","address","status"]
    ordering = ['Id']
    list_per_page = 7
    search_fields = ['name']



