from django.contrib import admin

from .models import BusinessProfile, Customer, Invoice, InvoiceItem, Product


class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    extra = 1


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('number', 'customer', 'issue_date', 'status')
    list_filter = ('status', 'issue_date')
    search_fields = ('number', 'customer__name')
    inlines = [InvoiceItemInline]


admin.site.register(BusinessProfile)
admin.site.register(Customer)
admin.site.register(Product)
