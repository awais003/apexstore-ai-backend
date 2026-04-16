from django.contrib import admin
from .models import Supplier, Category, Product, ProductImage, Wishlist, WishlistItem, ProductReview


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    fields = ('image', 'alt_text', 'is_feature')
    extra = 1

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ('business_name', 'email', 'lead_time_days', 'is_deleted', 'created_at')
    search_fields = ('business_name', 'email')
    list_filter = ('is_deleted',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent', 'slug', 'is_deleted')
    prepopulated_fields = {'slug': ('name',)} # This is the magic line
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'category', 'price', 'stock_quantity', 'is_active')
    list_filter = ('category', 'is_active', 'is_deleted')
    search_fields = ('name', 'sku', 'description')
    prepopulated_fields = {'slug': ('name',)}

    inlines = [ProductImageInline]
    
    # Industrial standard: Organize fields into sections
    fieldsets = (
        ('General Information', {
            'fields': ('name', 'slug', 'sku', 'description', 'category', 'supplier')
        }),
        ('Pricing & Inventory', {
            'fields': ('price', 'stock_quantity', 'low_stock_threshold', 'is_active')
        }),
        ('Advanced Metadata', {
            'classes': ('collapse',), # Hide this section by default
            'fields': ('metadata',),
        }),
    )

class WishlistItemInline(admin.TabularInline):
    model = WishlistItem
    extra = 1
    autocomplete_fields = ['product'] # Efficient for large catalogs

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('user', 'item_count', 'created_at')
    search_fields = ('user__email',)
    inlines = [WishlistItemInline]

    def item_count(self, obj):
        return obj.products.count()

    item_count.short_description = "Items" # type: ignore


@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    # Professional Table Columns
    list_display = ('product', 'user', 'get_rating_display', 'is_verified', 'created_at')
    list_filter = ('rating', 'is_verified_purchase')
    search_fields = ('product__name', 'user__email', 'comment')
    
    # Show the order number in the review detail
    readonly_fields = ('order_item', 'is_verified_purchase')

    def get_rating_display(self, obj):
        return "★" * obj.rating
    get_rating_display.short_description = "Rating" # type: ignore

    def is_verified(self, obj):
        return obj.is_verified_purchase
    is_verified.boolean = True # type: ignore
    
    