from django.shortcuts import render, redirect
from Store.forms import CustomUserCreationForm
from . import models
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

# Create your views here.

#This is used to create a page for each category that shows products related to that category.
def category_products(request, cat):
    cat = cat.replace('-', ' ')

    try:
        category = models.Category.objects.get(name=cat)
        products = models.Product.objects.filter(category=category)
        messages.info(request, f"Products in category: {category.name}")
        return render(request, 'Store/category_products.html', {'products': products, 'category': category})
    except models.Category.DoesNotExist:
        messages.error(request, "Category does not exist.")
        return redirect('home')

#This is used in creating a single page for each product.
def product(request, product_id):
    product = models.Product.objects.get(id=product_id)
    return render(request, 'Store/product.html', {'product': product})


def home(request):
    categories = models.Category.objects.all()
    products = models.Product.objects.all()
    return render(request, 'Store/Home.html', {'categories': categories, 'products': products})


def about(request):
    return render (request, 'Store/about.html')


def register_user(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, f"Account created for {username}!")
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'Store/registration/register.html', {'form': form})


def logout_user(request):
    logout(request)
    messages.info(request, "Logged out successfully!")
    return redirect('home')