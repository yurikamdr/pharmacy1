# admin.py
from django.contrib import admin
from .models import Patient, Customer, Product, Bill, BillItem

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'medical_id']
    search_fields = ['name', 'email', 'medical_id']
    list_filter = ['date_of_birth']
    ordering = ['name']

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']
    search_fields = ['name', 'email']
    ordering = ['name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'stock']
    search_fields = ['name']
    list_filter = ['price']
    ordering = ['name']

class BillItemInline(admin.TabularInline):
    model = BillItem
    extra = 1

@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ['id', 'get_client_name', 'date', 'total']
    list_filter = ['date']
    search_fields = ['customer__name', 'patient__name']
    inlines = [BillItemInline]
    ordering = ['-date']
    
    def get_client_name(self, obj):
        if obj.patient:
            return f"Patient: {obj.patient.name}"
        elif obj.customer:
            return f"Customer: {obj.customer.name}"
        return "No client assigned"
    get_client_name.short_description = 'Client'