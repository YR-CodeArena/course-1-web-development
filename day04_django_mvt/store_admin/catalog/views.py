from django.shortcuts import render
from .models import Category, Product

# Create your views here.

def product_list(request):
    categories = Category.objects.all().order_by("name")
    products = Product.objects.select_related("category").all().order_by("name")
    selected_slug = request.GET.get("category")
    if selected_slug:
        products = products.filter(category__slug=selected_slug)

    context = {
        "products": products,
        "categories": categories,
        "selected_slug": selected_slug,
    }

    return render(request, "catalog/product_list.html", context)