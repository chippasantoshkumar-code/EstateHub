from django.contrib import admin
from .models import Property, Enquiry

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "city", "property_type", "listing_type", "price", "is_published")
    list_filter = ("property_type", "listing_type", "city", "is_published")
    search_fields = ("title", "city", "locality")
    prepopulated_fields = {"slug": ("title",)}

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "property", "email", "phone", "created_at", "is_contacted")
    list_filter = ("is_contacted", "created_at")
    search_fields = ("name", "email", "property__title")
