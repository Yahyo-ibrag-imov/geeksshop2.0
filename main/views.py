from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from main.forms import ProductForm
from main.models import Product
from main.filters import ProductFilter


# Главная страница с фильтром
def index(request):
    product = Product.objects.all()
    product_filter = ProductFilter(request.GET, queryset=product)
    return render(request, 'index.html', locals())


# Страница деталей продукта
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', locals())


# Создание продукта
class ProductCreateView(CreateView):
    template_name = 'create.html'
    model = Product
    form_class = ProductForm
    success_url = reverse_lazy("index")


# Live Search — не изменяет существующий код
def live_search(request):
    query = request.GET.get('q', '')
    results = []

    if query:
        products = Product.objects.filter(title__icontains=query)[:10]
        results = [{"id": p.id, "title": p.title} for p in products]

    return JsonResponse({'results': results})


# ======== НОВОЕ: Корзина товаров ========


# Просмотр корзины
def cart_view(request):
    cart = request.session.get('cart', {})
    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)

    cart_items = []
    total_price = 0
    for product in products:
        quantity = cart.get(str(product.id), 0)
        item_total = product.price * quantity
        total_price += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total,
        })

    return render(request, 'cart.html', {'cart_items': cart_items, 'total_price': total_price})


# Добавление товара в корзину
@require_POST
def add_to_cart(request):
    product_id = request.POST.get('product_id')
    quantity = int(request.POST.get('quantity', 1))

    if not product_id:
        return JsonResponse({'error': 'Нет product_id'}, status=400)

    cart = request.session.get('cart', {})
    cart[product_id] = cart.get(product_id, 0) + quantity
    request.session['cart'] = cart
    request.session.modified = True

    return JsonResponse({'success': True, 'cart': cart})


# Обновление количества товара в корзине
@require_POST
def update_cart(request):
    product_id = request.POST.get('product_id')
    quantity = int(request.POST.get('quantity', 1))

    cart = request.session.get('cart', {})

    if quantity <= 0:
        cart.pop(product_id, None)
    else:
        cart[product_id] = quantity

    request.session['cart'] = cart
    request.session.modified = True

    return JsonResponse({'success': True, 'cart': cart})


# Удаление товара из корзины
@require_POST
def remove_from_cart(request):
    product_id = request.POST.get('product_id')

    cart = request.session.get('cart', {})
    cart.pop(product_id, None)
    request.session['cart'] = cart
    request.session.modified = True

    return JsonResponse({'success': True, 'cart': cart})
