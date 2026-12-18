from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import EnquiryForm, PropertyForm, RegisterForm
from .models import Property, Enquiry

def home(request):
    featured = Property.objects.filter(is_published=True, is_featured=True)[:6]
    latest = Property.objects.filter(is_published=True)[:6]
    return render(request, "home.html", {"featured": featured, "latest": latest, "property_types": Property.PROPERTY_TYPES})

def property_list(request):
    properties = Property.objects.filter(is_published=True)
    query = request.GET.get("q", "").strip()
    listing_type = request.GET.get("listing_type", "")
    property_type = request.GET.get("property_type", "")
    city = request.GET.get("city", "").strip()
    max_price = request.GET.get("max_price", "").strip()

    if query:
        properties = properties.filter(
            Q(title__icontains=query) | Q(city__icontains=query) |
            Q(locality__icontains=query) | Q(description__icontains=query)
        )
    if listing_type in ("Sale", "Rent"):
        properties = properties.filter(listing_type=listing_type)
    if property_type:
        properties = properties.filter(property_type=property_type)
    if city:
        properties = properties.filter(city__icontains=city)
    if max_price:
        try:
            properties = properties.filter(price__lte=float(max_price))
        except ValueError:
            messages.warning(request, "Please enter a valid maximum price.")
    return render(request, "property_list.html", {
        "properties": properties, "query": query, "listing_type": listing_type,
        "property_type": property_type, "city": city, "max_price": max_price,
        "property_types": Property.PROPERTY_TYPES,
    })

def property_detail(request, slug):
    prop = get_object_or_404(Property, slug=slug, is_published=True)
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        enquiry = form.save(commit=False)
        enquiry.property = prop
        enquiry.save()
        messages.success(request, "Your enquiry has been sent. Our team will contact you.")
        return redirect(prop.get_absolute_url())
    return render(request, "property_detail.html", {"property": prop, "form": form})

def register(request):
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Your account has been created.")
        return redirect("dashboard")
    return render(request, "register.html", {"form": form})

def user_login(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("dashboard")
    return render(request, "login.html", {"form": form})

def user_logout(request):
    logout(request)
    return redirect("home")

@login_required
def dashboard(request):
    properties = Property.objects.filter(owner=request.user)
    enquiries = Enquiry.objects.filter(property__owner=request.user).select_related("property")
    return render(request, "dashboard.html", {"properties": properties, "enquiries": enquiries})

@login_required
def property_create(request):
    form = PropertyForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        prop = form.save(commit=False)
        prop.owner = request.user
        prop.save()
        messages.success(request, "Property added successfully.")
        return redirect("dashboard")
    return render(request, "property_form.html", {"form": form, "heading": "Add a property"})

@login_required
def property_edit(request, slug):
    prop = get_object_or_404(Property, slug=slug, owner=request.user)
    form = PropertyForm(request.POST or None, request.FILES or None, instance=prop)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Property updated.")
        return redirect("dashboard")
    return render(request, "property_form.html", {"form": form, "heading": "Edit property"})

@login_required
@require_POST
def property_delete(request, slug):
    prop = get_object_or_404(Property, slug=slug, owner=request.user)
    prop.delete()
    messages.success(request, "Property deleted.")
    return redirect("dashboard")
