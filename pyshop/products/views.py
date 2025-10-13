from django.urls import reverse
from django.shortcuts import render,redirect, reverse, get_object_or_404
from django.http import HttpResponse
from .models import Product


#def remove_from_cart(request, product_id):
#   cart = request.session.get('cart', {})
#   pid = str(product_id)
#   if pid in cart:
#       del cart[pid]
#       request.session['cart'] = cart
#   return redirect(reverse('cart_view'))   bản cũ bị lỗi không cộng lại số lượng kho khi xóa khỏi giỏ hàng


# View xóa sản phẩm khỏi giỏ hàng
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:       
        product = get_object_or_404(Product, id=product_id)

        # Lấy số lượng sản phẩm trong giỏ hàng
        qty_in_cart = cart.get(str(product_id), 0)

        # Cộng lại số lượng vào kho
        product.stock += qty_in_cart
        product.save()

        del cart[pid]
        request.session['cart'] = cart

    return redirect(reverse('cart_view'))

# View hiển thị danh sách sản phẩm
def index(request) :
    products = Product.objects.all()
    return render(request,'index.html',{'products':products})

# View giảm stock khi thêm vào giỏ hàng
from django.shortcuts import redirect, get_object_or_404

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if product.stock > 0:
        product.stock -= 1
        product.save()
    # Lưu vào session
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    return redirect('index')


# View hiển thị giỏ hàng
def cart_view(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0
    for pid, qty in cart.items():
        product = Product.objects.filter(id=pid).first()
        if product:
            products.append({'product': product, 'qty': qty})
            total += product.price * qty
    return render(request, 'cart.html', {'cart_items': products, 'total': total})