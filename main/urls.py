from django.urls import path
from main.views import (
    index,
    product_detail,
    ProductCreateView,
    live_search,
    cart_view,
    add_to_cart,
    update_cart,
    remove_from_cart,
)

urlpatterns = [
    path('', index, name='index'),
    path('product/<int:id>/', product_detail, name='product_detail'),
    path("create/", ProductCreateView.as_view(), name='create'),
    path("live-search/", live_search, name='live_search'),

    # Добавляем пути для корзины
    path('cart/', cart_view, name='cart'),
    path('cart/add/', add_to_cart, name='add_to_cart'),
    path('cart/update/', update_cart, name='update_cart'),
    path('cart/remove/', remove_from_cart, name='remove_from_cart'),
]
