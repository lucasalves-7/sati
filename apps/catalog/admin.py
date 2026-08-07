from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline

from apps.catalog.models import (
    Product,
    ProductCategory,
    Service,
    ServiceCategory,
    ServiceComposition,
)


@admin.register(ProductCategory)
class ProductCategoryAdmin(ModelAdmin):
    list_display = ("name", "active")
    search_fields = ("name",)
    list_filter = ("active",)


class ServiceCompositionInline(TabularInline):
    """Edicao de materiais do servico junto com o proprio servico."""

    model = ServiceComposition
    extra = 1
    autocomplete_fields = ("product",)


@admin.register(Product)
class ProductAdmin(ModelAdmin):
    list_display = (
        "name",
        "sku",
        "category",
        "unit",
        "purchase_price",
        "current_stock",
        "minimum_stock",
        "active",
    )
    search_fields = ("name", "sku", "supplier")
    list_filter = ("category", "unit", "active")
    list_editable = ("active",)

    fieldsets = (
        (None, {"fields": ("name", "sku", "active")}),
        ("Comercial", {"fields": ("category", "supplier", "purchase_price", "unit")}),
        ("Estoque", {"fields": ("current_stock", "minimum_stock")}),
    )


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(ModelAdmin):
    list_display = ("name", "active")
    search_fields = ("name",)
    list_filter = ("active",)


@admin.register(Service)
class ServiceAdmin(ModelAdmin):
    list_display = ("name", "category", "estimated_time", "active")
    search_fields = ("name", "description")
    list_filter = ("category", "active")
    autocomplete_fields = ("category",)

    fieldsets = (
        (None, {"fields": ("name", "active")}),
        ("Classificação", {"fields": ("category",)}),
        ("Execução", {"fields": ("description", "estimated_time")}),
    )

    inlines = [
        ServiceCompositionInline,
    ]