# shop/views.py
from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from django.shortcuts import redirect
from decimal import Decimal
from django.db.models import Q
from django.core.paginator import Paginator
from django.shortcuts import render

# Create your views here.
from .models import Shopping_cart, CartItem
from django.contrib.auth.decorators import login_required


def product_list(request, category_id=None):
    category = None
    categories = Category.objects.all()
    query = request.GET.get('q')
    products = Product.objects.all()

    # گرفتن مقدار مرتب سازی
    sort = request.GET.get('sort')

    # فیلتر دسته بندی
    if category_id:
        category = get_object_or_404(Category, id=category_id)
        products = products.filter(category=category)

    # مرتب سازی
    if sort == 'newest':
        products = products.order_by('-id')

    elif sort == 'price_asc':
        products = products.order_by('price')

    elif sort == 'price_desc':
        products = products.order_by('-price')
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(category__name__icontains=query)
        )
    paginator = Paginator(products, 8)  # هر صفحه 8 محصول

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(request, 'shop.html', {
        'category': category,
        'categories': categories,
        'page_obj': page_obj,
        'selected_category': category,

        'selected_sort': sort,
        "query": query,
    })


def product_detail(request, pk):  # یا slug
    print("ADD TO CART CALLED")
    product = get_object_or_404(Product, pk=pk, available=True)
    return render(request, 'cart_detail.html', {'product': product})




@login_required
def add_to_cart(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        cart, created = Shopping_cart.objects.get_or_create(user=request.user)
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product
        )
        if not created:
            cart_item.quantity += 1
            cart_item.save()
        return redirect('shop:shopping_cart')
    except Product.DoesNotExist:
        return redirect('shop:shopping_cart')  # یا هر صفحه دیگری


@login_required
def shopping_cart(request):
    # بررسی اینکه آیا کاربر سبد خرید دارد یا خیر
    try:
        cart = Shopping_cart.objects.get(user=request.user)
        items = cart.items.all()
    except Shopping_cart.DoesNotExist:
        items = []

    # محاسبه قیمت‌ها
    total_price = 0
    for item in items:
        # مطمئن شویم پرایس دسیمال است
        price = float(item.product.price) if not isinstance(item.product.price, float) else item.product.price
        total_price += price * item.quantity

    tax = Decimal(str(total_price)) * Decimal('0.09')  # 9 درصد مالیات
    final_price = Decimal(str(total_price)) + tax

    return render(request, 'shopping_cart.html', {
        'items': items,
        'total_price': total_price,
        'tax': tax,
        'final_price': final_price,
    })


@login_required
def remove_from_cart(request, product_id):
    cart = Shopping_cart.objects.get(user=request.user)
    try:
        item = CartItem.objects.get(cart=cart, product_id=product_id)
        item.delete()
    except CartItem.DoesNotExist:
        pass
    return redirect('shop:shopping_cart')


@login_required
def increase_quantity(request, product_id):
    cart = Shopping_cart.objects.get(user=request.user)
    try:
        item = CartItem.objects.get(cart=cart, product_id=product_id)
        item.quantity += 1
        item.save()
    except CartItem.DoesNotExist:
        pass
    return redirect('shop:shopping_cart')


@login_required
def decrease_quantity(request, product_id):
    cart = Shopping_cart.objects.get(user=request.user)
    try:
        item = CartItem.objects.get(cart=cart, product_id=product_id)
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()
    except CartItem.DoesNotExist:
        pass
    return redirect('shop:shopping_cart')
