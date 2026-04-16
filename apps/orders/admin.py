from django.contrib import admin
from .models import Cart, CartItem, Order, OrderItem, Payment

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    # We make these read-only because admins shouldn't 
    # manually change what's in a customer's cart.
    readonly_fields = ('product', 'quantity')

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_items', 'updated_at', 'is_deleted')
    search_fields = ('user__email', 'user__username')
    inlines = [CartItemInline]

    def total_items(self, obj):
        return obj.items.count()

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    # Professional touch: prevent editing price after the sale
    readonly_fields = ('product', 'quantity', 'price')

class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 0
    readonly_fields = ('transaction_id', 'payment_method', 'amount', 'status', 'provider_response')
    can_delete = False # Professionals never delete payment records

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'user', 'status', 'total_amount', 'created_at')
    list_filter = ('status',)
    inlines = [OrderItemInline, PaymentInline]
    readonly_fields = ('order_number', 'total_amount')

    # Organize the layout for the Admin
    fieldsets = (
        ('Order Info', {
            'fields': ('order_number', 'user', 'status')
        }),
        ('Financials', {
            # Added a comma after 'total_amount'
            'fields': ('total_amount',) 
        }),
        ('Logistics', {
            # Added a comma after 'shipping_address'
            'fields': ('shipping_address',) 
        }),
        ('AI Context', {
            # Added commas for 'collapse' and 'metadata'
            'classes': ('collapse',), 
            'fields': ('metadata',)
        }),
    )
