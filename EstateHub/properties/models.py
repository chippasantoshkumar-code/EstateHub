from django.conf import settings
from django.db import models
from django.urls import reverse

class Property(models.Model):
    PROPERTY_TYPES = [
        ("Apartment", "Apartment"),
        ("Villa", "Villa"),
        ("Independent House", "Independent House"),
        ("Plot", "Plot"),
        ("Commercial", "Commercial"),
    ]
    LISTING_TYPES = [("Sale", "For Sale"), ("Rent", "For Rent")]

    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True)
    property_type = models.CharField(max_length=30, choices=PROPERTY_TYPES)
    listing_type = models.CharField(max_length=10, choices=LISTING_TYPES, default="Sale")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    city = models.CharField(max_length=80)
    locality = models.CharField(max_length=120)
    address = models.CharField(max_length=255, blank=True)
    bedrooms = models.PositiveSmallIntegerField(default=0)
    bathrooms = models.PositiveSmallIntegerField(default=0)
    area_sqft = models.PositiveIntegerField(default=0)
    description = models.TextField()
    image = models.ImageField(upload_to="properties/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="properties")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("property_detail", kwargs={"slug": self.slug})


class Enquiry(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="enquiries")
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=25)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_contacted = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.property.title}"
