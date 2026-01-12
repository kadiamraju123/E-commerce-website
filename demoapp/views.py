from django.db.models import Count
from django.shortcuts import render
from django.views import View
import razorpay
from .models import Product,Customer,Cart,OrderPlaced,Payment,Wishlist
from django.shortcuts import render, get_object_or_404,redirect
from . forms import CustomerRegistrationForm,CustomerProfileForm
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.utils.decorators import method_decorator

@login_required
def home(request):
    totalitem = 0
    wishitem = 0
    
    if request.user.is_authenticated:
        totalitem = Cart.objects.filter(user=request.user).count()
        wishitem = Wishlist.objects.filter(user=request.user).count()  # ✅ fixed
    
    context = {
        'totalitem': totalitem,
        'wishitem': wishitem,
    }
    return render(request, 'app/demo.html', context)
@login_required
def about(request):
    totalitem = 0
    wishitem=0
    if request.user.is_authenticated:
        totalitem = Cart.objects.filter(user=request.user).count()
        wishitem = Wishlist.objects.filter(user=request.user).count()
    
    context = {
        'totalitem': totalitem,
        'wishitem': wishitem,
    }
    return render(request, 'app/about.html', context)
@login_required
def contact(request):
    totalitem=0
    wishitem=0
    if request.user.is_authenticated:
        totalitem = Cart.objects.filter(user=request.user).count()
        wishitem = Wishlist.objects.filter(user=request.user).count()
    context = {
        'totalitem': totalitem,
        'wishitem': wishitem,
    }
    return render(request, 'app/contact.html',context)
@method_decorator(login_required,name='dispatch')
class CategoryView(View):
    def get(self, request, val):
        totalitem=0
        wishitem=0
        if request.user.is_authenticated:
            totalitem = Cart.objects.filter(user=request.user).count()
            totalitem = Wishlist.objects.filter(user=request.user).count()

        products = Product.objects.filter(category=val)
        context = {
            'val': val,
            'products': products,
            'product_list': products,
            'totalitem': totalitem,
            'wishitem': wishitem,
        }
        return render(request, 'app/category.html', context)
@method_decorator(login_required,name='dispatch')
class ProductDetail(View):
    def get(self, request, pk):
        totalitem = 0
        wishitem=0
        if request.user.is_authenticated:
            totalitem = Cart.objects.filter(user=request.user).count()
            wishitem = Wishlist.objects.filter(user=request.user).count()

        product = get_object_or_404(Product, pk=pk)

        wishlist = Wishlist.objects.filter(product=product, user=request.user)

        context = {
            'product': product,
            'wishlist': wishlist,
            'totalitem': totalitem,
            'wishitem': wishitem,  # 👈 include this if not using context processor
        }
        return render(request, 'app/productdetail.html', context)
@method_decorator(login_required,name='dispatch')
class CustomerRegistrationview(View):
    def get(self, request):
        form = CustomerRegistrationForm()
        totalitem = 0
        wishitem=0
        if request.user.is_authenticated:
            totalitem = Cart.objects.filter(user=request.user).count()
            wishitem = Wishlist.objects.filter(user=request.user).count()
        
        context = {
            'form': form,
            'totalitem': totalitem,
            'wishitem': wishitem  # 👈 include it here
        }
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
@method_decorator(login_required,name='dispatch')
class ProfileView(View):
    def get(self, request):
        form = CustomerProfileForm()
        totalitem = 0
        wishitem=0
        if request.user.is_authenticated:
            totalitem = Cart.objects.filter(user=request.user).count()
            wishitem = Wishlist.objects.filter(user=request.user).count()

        context = {
            'form': form,
            'totalitem': totalitem,  # 👈 added
        }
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
    totalitem = 0
    wishitem=0
    if request.user.is_authenticated:
        totalitem = Cart.objects.filter(user=request.user).count()
        wishitem = Wishlist.objects.filter(user=request.user).count()
    
    context = {
        'add': add,
        'totalitem': totalitem,
        'wishitem':wishitem,   # 👈 added
    }
    return render(request, 'app/address.html', context)


@method_decorator(login_required,name='dispatch')
class UpdateAddress(View):
    def get(self, request, pk):
        customer = get_object_or_404(Customer, pk=pk, user=request.user)
        form = CustomerProfileForm(instance=customer)
        totalitem = 0
        wishitem=0
        if request.user.is_authenticated:
            totalitem = Cart.objects.filter(user=request.user).count()
            wishitem = Wishlist.objects.filter(user=request.user).count()
        
        context = {
            'form': form,
            'totalitem': totalitem,
              'wishitem':wishitem, # 👈 added
        }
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
    
@login_required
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
@login_required
def show_cart(request):
    if not request.user.is_authenticated:
        return redirect('login')

    user = request.user
    cart = Cart.objects.filter(user=user)
    totalitem=0
    wishitem=0
    if request.user.is_authenticated:
        totalitem = Cart.objects.filter(user=request.user).count()
        wishitem = Wishlist.objects.filter(user=request.user).count()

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
        'totalitem': totalitem,
        'wishitem':wishitem,
    }
    return render(request, 'app/addtocart.html', context)
@method_decorator(login_required,name='dispatch')
class Checkout(View):
    def get(self, request):
        totalitem=0
        wishitem=0
        if request.user.is_authenticated:
            totalitem = Cart.objects.filter(user=request.user).count()
            wishitem = Wishlist.objects.filter(user=request.user).count()
        user = request.user
        cart_items = Cart.objects.filter(user=user)
        totalamount = sum(item.quantity * item.product.discounted_price for item in cart_items) + 40
        add = Customer.objects.filter(user=user)

        # Razorpay requires amount in paise
        razoramount = int(totalamount * 100)

        # Create Razorpay client
        client = razorpay.Client(auth=(settings.RAZOR_KEY_ID, settings.RAZOR_KEY_SECRET))

        # Create an order
        data = {
            "amount": razoramount,
            "currency": "INR",
            "receipt": f"order_rcptid_{user.id}"
        }
        payment_response = client.order.create(data=data)

        order_id = payment_response['id']
        order_status = payment_response['status']

        # Save payment in DB
        if order_status == 'created':
            Payment.objects.create(
                user=user,
                amount=totalamount,
                razorpay_order_id=order_id,
                razorpay_payment_status=order_status
            )

        context = {
            'cart_items': cart_items,
            'totalamount': totalamount,
            'add': add,
            'order_id': order_id,
            'razoramount': razoramount,
            'totalitem': totalitem,
            'wishitem':wishitem, 
        }

        return render(request, 'app/checkout.html', context)

@login_required
def payment_done(request):
    if request.method == "POST":
        try:
            # Razorpay sends form data, not JSON
            razorpay_payment_id = request.POST.get('razorpay_payment_id')
            razorpay_order_id = request.POST.get('razorpay_order_id')
            razorpay_signature = request.POST.get('razorpay_signature')
            cust_id = request.POST.get('cust_id')

            if not (razorpay_payment_id and razorpay_order_id and razorpay_signature and cust_id):
                return JsonResponse({"status": "error", "message": "Missing parameters"}, status=400)

            # ✅ Verify Razorpay signature
            client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'razorpay_signature': razorpay_signature
            }

            try:
                client.utility.verify_payment_signature(params_dict)
            except razorpay.errors.SignatureVerificationError:
                return JsonResponse({"status": "error", "message": "Invalid payment signature"}, status=400)

            payment = Payment.objects.get(razorpay_order_id=razorpay_order_id)
            payment.paid = True
            payment.razorpay_payment_id = razorpay_payment_id
            payment.razorpay_signature = razorpay_signature
            payment.save()

            user = request.user
            customer = Customer.objects.get(id=cust_id)
            cart_items = Cart.objects.filter(user=user)

            for c in cart_items:
                OrderPlaced.objects.create(
                    user=user,
                    customer=customer,
                    product=c.product,
                    quantity=c.quantity,
                    payment=payment
                )
                c.delete()

            return JsonResponse({"status": "success", "message": "Payment completed successfully!"})

        except Exception as e:
            print("Error:", str(e))
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return JsonResponse({"status": "error", "message": "Method not allowed"}, status=405)

@login_required
def orders(request):
    totalitem = 0
    wishitem=0
    if request.user.is_authenticated:
        totalitem = Cart.objects.filter(user=request.user).count()
        wishitem = Wishlist.objects.filter(user=request.user).count()

    order_placed = OrderPlaced.objects.filter(user=request.user)

    context = {
        "order_placed": order_placed,
        "totalitem": totalitem,
           'wishitem':wishitem,   # 👈 include it here
    }
    return render(request, 'app/orders.html', context)


def plus_cart(request):
    if request.method == 'GET':
        prod_id = request.GET.get('prod_id')
        cart_item = get_object_or_404(Cart, Q(product_id=prod_id) & Q(user=request.user))
        cart_item.quantity += 1
        cart_item.save()

        cart = Cart.objects.filter(user=request.user)
        amount = sum(p.quantity * p.product.discounted_price for p in cart)
        totalamount = amount + 40

        data = {
            'quantity': cart_item.quantity,
            'amount': amount,
            'totalamount': totalamount
        }
        return JsonResponse(data)



def minus_cart(request):
    if request.method == 'GET':
        prod_id = request.GET.get('prod_id')
        cart_item = get_object_or_404(Cart, Q(product_id=prod_id) & Q(user=request.user))
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()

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
        cart_item = get_object_or_404(Cart, Q(product_id=prod_id) & Q(user=request.user))
        cart_item.delete()

        cart = Cart.objects.filter(user=request.user)
        amount = sum(p.quantity * p.product.discounted_price for p in cart) if cart.exists() else 0
        totalamount = amount + 40 if cart.exists() else 0

        data = {
            'quantity': 0,
            'amount': amount,
            'totalamount': totalamount
        }
        return JsonResponse(data)
def plus_wishlist(request):
    if request.method == 'GET':
        prod_id = request.GET.get('prod_id')  # ✅ fixed
        product = Product.objects.get(id=prod_id)
        user = request.user

        # Optional: avoid duplicate entries
        Wishlist.objects.get_or_create(user=user, product=product)

        data = {
            'message': 'Wishlist Added Successfully',  # ✅ fixed
        }
        return JsonResponse(data)
def minus_wishlist(request):
    if request.method == 'GET':
        prod_id = request.GET.get('prod_id')
        product = Product.objects.get(id=prod_id)
        user = request.user

        Wishlist.objects.filter(user=user, product=product).delete()

        data = {
            'message': 'Wishlist Removed Successfully',
        }
        return JsonResponse(data)
    
@login_required
def search(request):
    query = request.GET.get('search', '')  # safer: avoids KeyError
    totalitem = 0
    wishitem = 0
    
    if request.user.is_authenticated:
        totalitem = Cart.objects.filter(user=request.user).count()
        wishitem = Wishlist.objects.filter(user=request.user).count()
    
    products = Product.objects.filter(Q(title__icontains=query))  # ✅ fixed
    
    context = {
        'products': products,
        'query': query,
        'totalitem': totalitem,
        'wishitem': wishitem,
    }
    return render(request, 'app/search.html', context)
