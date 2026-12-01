from django.shortcuts import get_object_or_404, render

from .models import Category, Product


def home(request):
    return render(
        request,
        'catalog/home.html',
        {
            'categories': Category.objects.all().order_by('name'),
            'featured_products': Product.objects.filter(is_available=True)
            .select_related('category')
            .order_by('-created_at', 'name')[:6],
        },
    )


def product_list(request):
    return render(
        request,
        'catalog/product_list.html',
        {
            'products': Product.objects.select_related('category').order_by('name'),
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('category'),
        slug=slug,
    )
    return render(request, 'catalog/product_detail.html', {'product': product})
