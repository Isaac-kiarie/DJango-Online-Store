from django.shortcuts import render, get_object_or_404
from . import models
from .cart import Cart 
from Store.models import Product
from django.http import JsonResponse 
# Create your views here.


def cart_summary(request):
    # Get the cart
    cart = Cart(request)
    cart_products = cart.get_prods
    quantities = cart.get_quants
    return render(request, 'cart/cart_summary.html', {'cart_products' : cart_products, 'quantities': quantities})

def cart_add(request):
    # Get cart
    cart = Cart(request)
    # Test for POST
    if request.POST.get('action') == 'post':
        # get stuff
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        # lookup product in the DB
        product = get_object_or_404(Product, id=product_id)
        # save to session
        cart.add(product=product, quantity=product_qty)

        # Get Cart Quantity
        cart_quantity = cart.__len__()

        # Return Responce
        #responce = JsonResponse({'Product Name: ': product.name})
        responce = JsonResponse({'Qty: ': cart_quantity})
        return responce


def cart_delete(request):
    pass

def cart_update(request):

    cart = Cart(request)

    if request.POST.get('action') == 'post':
        # Get the stuff needed
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))

        cart.update(product=product_id, quantity=product_qty)

        responce = JsonResponse({'qty': product_qty })
        return responce
    return JsonResponse({'error': 'Invalid request'}, status=400)


