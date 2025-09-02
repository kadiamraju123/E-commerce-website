from django.db.models import Count
from django.shortcuts import render
from django.views import View
from .models import Product,Customer,Cart
from django.shortcuts import render, get_object_or_404,redirect
from . forms import CustomerRegistrationForm,CustomerProfileForm
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'app/demo.html')
def about(request):
    return render(request, 'app/about.html')
def contact(request):
    return render(request, 'app/contact.html')

class CategoryView(View):
    def get(self, request, val):
        products = Product.objects.filter(category=val)
        context = {
            'val': val,
            'products': products,
            'product_list': products
        }
        return render(request, 'app/category.html', context)
class ProductDetail(View):
    def get(self, request, pk):
        product = get_object_or_404(Product, pk=pk)  # Use 'pk' or 'id'
        context = {'product': product}
        return render(request, 'app/productdetail.html', context)
class CustomerRegistrationview(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        context = {'form': form}
        return render(request, 'app/customerregistration.html', context)

    def post(self, request):
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"congratulations! user registration successfully")
        else:
            messages.warning(request,"Invalid Input Data")
        context = {'form': form}
        return render(request, 'app/customerregistration.html', context)
class ProfileView(View):
    def get(self, request):
        form = CustomerProfileForm()
        context = {'form': form}
        return render(request, 'app/profile.html', context)

    def post(self, request):
        form = CustomerProfileForm(request.POST)
        if form.is_valid():
            user = request.user
            name = form.cleaned_data['name']
            locality = form.cleaned_data['locality']
            city = form.cleaned_data['city']
            mobile = form.cleaned_data['mobile']
            state = form.cleaned_data['state']
            zipcode = form.cleaned_data['zipcode']
            reg = Customer(user=user, name=name, locality=locality, mobile=mobile, city=city, state=state, zipcode=zipcode)
            reg.save()
            messages.success(request, "Profile Saved successfully")
            return render(request, 'app/profile.html', {'form': CustomerProfileForm()}) 
        else:
            messages.warning(request, "Invalid input data")
            context = {'form': form}    
            return render(request, 'app/profile.html', context)

@login_required
def address(request):
    add = Customer.objects.filter(user=request.user)
    context = {'add': add}
    return render(request, 'app/address.html', context)


class UpdateAddress(View):
    def get(self, request, pk):
        customer = get_object_or_404(Customer, pk=pk, user=request.user)
        form = CustomerProfileForm(instance=customer)
        context = {'form': form}
        return render(request, 'app/updateaddress.html', context)

    def post(self, request, pk):
        customer = get_object_or_404(Customer, pk=pk, user=request.user)
        form = CustomerProfileForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Address updated successfully.")
            return redirect('address')  # Make sure 'address' is the correct name in your urls.py
        context = {'form': form}
        return render(request, 'app/updateaddress.html', context)
    
def add_to_cart(request):
    if not request.user.is_authenticated:
        return redirect('login')  # force login before adding to cart

    user = request.user
    product_id = request.GET.get('prod_id')
    product = get_object_or_404(Product, id=product_id)

    # check if item already exists in cart
    cart_item, created = Cart.objects.get_or_create(user=user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect("showcart")   # make sure 'showcart' is in urls.py name

def show_cart(request):
    if not request.user.is_authenticated:
        return redirect('login')

    user = request.user
    cart = Cart.objects.filter(user=user)

    amount = 0
    shipping_amount = 40
    totalamount = 0

    for item in cart:
        amount += item.quantity * item.product.discounted_price
    totalamount = amount + shipping_amount

    context = {
        'cart': cart,
        'amount': amount,
        'totalamount': totalamount,
    }
    return render(request, 'app/addtocart.html', context)

def plus_cart(request):
    if request.method == 'GET':
        prod_id = request.GET.get('prod_id')
        cart_item = Cart.objects.get(Q(product=prod_id) & Q(user=request.user))
        cart_item.quantity += 1
        cart_item.save()

        # Calculate totals
        user = request.user
        cart = Cart.objects.filter(user=user)
        amount = sum(p.quantity * p.product.discounted_price for p in cart)
        totalamount = amount + 40  # Shipping

        data = {
            'quantity': cart_item.quantity,
            'amount': amount,
            'totalamount': totalamount
        }
        return JsonResponse(data)


def minus_cart(request):
    if request.method == 'GET':
        prod_id = request.GET.get('prod_id')
        cart_item = Cart.objects.get(Q(product=prod_id) & Q(user=request.user))
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()

        # Calculate totals
        cart = Cart.objects.filter(user=request.user)
        amount = sum(p.quantity * p.product.discounted_price for p in cart)
        totalamount = amount + 40

        data = {
            'quantity': cart_item.quantity,
            'amount': amount,
            'totalamount': totalamount
        }
        return JsonResponse(data)


def remove_cart(request):
    if request.method == 'GET':
        prod_id = request.GET.get('prod_id')
        cart_item = Cart.objects.get(Q(product=prod_id) & Q(user=request.user))
        cart_item.delete()

        cart = Cart.objects.filter(user=request.user)
        amount = sum(p.quantity * p.product.discounted_price for p in cart)
        totalamount = amount + 40 if cart.exists() else 0

        data = {
            'amount': amount,
            'totalamount': totalamount
        }
        return JsonResponse(data)