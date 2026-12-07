from decimal import Decimal, InvalidOperation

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
    min_price, min_price_error = _parse_price(request.GET.get('min_price', ''))
    max_price, max_price_error = _parse_price(request.GET.get('max_price', ''))
    errors = []
    if min_price_error or max_price_error:
        errors.append('Введите корректное значение цены.')

    if min_price is not None and max_price is not None and min_price > max_price:
        errors.append('Минимальная цена не может быть больше максимальной.')

    sort_options = {
        'name': ('name', 'id'),
        'price_asc': ('price', 'id'),
        'price_desc': ('-price', 'id'),
    }
    sort = request.GET.get('sort', 'name')
    if sort not in sort_options:
        sort = 'name'

    products = Product.objects.select_related('category')
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    if query:
        products = products.filter(name__icontains=query)
    if category:
        products = products.filter(category__slug=category)
    if min_price is not None:
        products = products.filter(price__gte=min_price)
    if max_price is not None:
        products = products.filter(price__lte=max_price)
    if errors and min_price is not None and max_price is not None and min_price > max_price:
        products = products.none()

    return render(
        request,
        'catalog/product_list.html',
        {
            'products': products.order_by(*sort_options[sort]),
            'categories': Category.objects.order_by('name'),
            'filters': {
                'q': query,
                'category': category,
                'min_price': request.GET.get('min_price', ''),
                'max_price': request.GET.get('max_price', ''),
                'sort': sort,
            },
            'errors': errors,
            'has_active_filters': bool(request.GET),
        },
    )


def _parse_price(value):
    """Return a non-negative Decimal price or flag an invalid value."""
    value = value.strip()
    if not value:
        return None, False
    try:
        price = Decimal(value)
    except (InvalidOperation, ValueError):
        return None, True
    if not price.is_finite() or price < 0:
        return None, True
    return price, False


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related('category'),
        slug=slug,
    )
    return render(request, 'catalog/product_detail.html', {'product': product})
