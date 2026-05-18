from django.shortcuts import redirect, render

from orders.models import Order
from  shop.models import Shopping_cart,CartItem
def checkout(request):
    cart = Shopping_cart.objects.get(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    total_price = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    if request.method == "POST":
        Order.objects.create(
            user=request.user,
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
            state=request.POST.get("state"),
            city=request.POST.get("city"),
            address=request.POST.get("address"),
            zip_code=request.POST.get("zip_code"),
            notes=request.POST.get("notes"),
            total_price=total_price,
        )

        cart_items.delete()
        return redirect("payment")

    return render(request, "checkout.html", {
        "cart_items": cart_items,
        "total_price": total_price,
    })

