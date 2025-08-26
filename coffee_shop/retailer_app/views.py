from django.shortcuts import render,redirect
from.models import retailer_reg,recart_tbl,retailer_Cart_Order
from userapp .models import farmer_upload,Order
from admin_app .models import feedback
from django.contrib import messages
# Create your views here.
def retailer_signup(req):
    if req.method=='POST':
        name=req.POST.get('retailer')
        mob=req.POST.get('phone')
        ema=req.POST.get('mail-id')
        pas=req.POST.get('pass')
        cpass=req.POST.get('cpass')
        obj=retailer_reg.objects.create(name=name,mobilenumber=mob,email=ema,password=pas,cpassword=cpass)
        obj.save()
        if obj:
            return redirect("/login")
        else:
            return render (req,"wholesaler_reg.html")

    return render(req,'retailer_signup.html')

def retailer_data(req):
    
    return render(req,'retailer_home.html')

def pro (req):
    reviews=feedback.objects.all()
    data=farmer_upload.objects.all()
    return render(req,'product.html',{"farmerdata":data,"review":reviews})


import razorpay
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from userapp. models import Order  # Ensure your model is imported

# Initialize Razorpay client
razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

def retailer_order(request, product_id):
    """Create a Razorpay order and return the payment link."""
    # Get the product from the database
    product = get_object_or_404(farmer_upload, id=product_id)
    amount = int(product.product_price * 100)  # Convert to paise (Razorpay uses smallest currency unit)

    try:
        # Create Razorpay Order
        razorpay_order = razorpay_client.order.create({
            "amount": amount,
            "currency": "INR",
            "payment_capture": "1"  # Auto capture payment
        })
    except razorpay.errors.RazorpayError as e:
        return JsonResponse({"error": str(e)}, status=400)

    # Save order details in DB (optional)
    order = Order.objects.create(
        product=product,
        razorpay_order_id=razorpay_order['id'],
        amount=amount / 100,  # Convert back to INR
    )

    # Return the Razorpay order details to the frontend
    return JsonResponse({
        "razorpay_order_id": razorpay_order['id'],
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "amount": amount / 100,  # Send back the amount in INR
    })

def payment_success(request):
    """Handle successful payment callback from Razorpay."""
    if request.method == "POST":
        razorpay_payment_id = request.POST.get("razorpay_payment_id")
        razorpay_order_id = request.POST.get("razorpay_order_id")
        signature = request.POST.get("razorpay_signature")

        # Verify payment signature
        params_dict = {
            'razorpay_order_id': razorpay_order_id,
            'razorpay_payment_id': razorpay_payment_id,
            'razorpay_signature': signature
        }

        try:
            razorpay_client.utility.verify_payment_signature(params_dict)
            # Mark order as paid
            order = Order.objects.get(razorpay_order_id=razorpay_order_id)
            order.is_paid = True
            order.save()
            return JsonResponse({"message": "Payment Successful"})
        except razorpay.errors.SignatureVerificationError:
            return JsonResponse({"message": "Payment Verification Failed"}, status=400)

    return JsonResponse({"message": "Invalid Request"}, status=400)


def create_recart_order(request):
    try:
        # Get customer details from the session
        idno = request.session.get('reid')
        if not idno:
            return JsonResponse({"error": "User not authenticated"}, status=400)

        # Get the customer object using the id from session
        cusobj = retailer_reg.objects.get(id=idno)

        # Correct the field name to re_customer instead of customer
        cart_items = recart_tbl.objects.filter(re_customer=cusobj)

        if not cart_items.exists():
            return JsonResponse({"error": "Cart is empty"}, status=400)

        # Calculate total price
        total_price = sum(item.re_product.product_price * item.quandity for item in cart_items)

        # Convert total price to paise
        amount_in_paise = int(total_price * 100)

        # Create Razorpay order
        razorpay_order = razorpay_client.order.create({
            "amount": amount_in_paise,
            "currency": "INR",
            "payment_capture": "1"
        })

        # Store the order in the retailer_Cart_Order table
        order = retailer_Cart_Order.objects.create(
            customer=cusobj,
            razorpay_order_id=razorpay_order['id'],
            amount=total_price,  # Store total cart amount in INR
        )

        # Return Razorpay order details
        return JsonResponse({
            "razorpay_order_id": razorpay_order['id'],
            "razorpay_key": settings.RAZORPAY_KEY_ID,
            "amount": total_price
        })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)






def re_addcart(request):
    cid = request.session['reid']
    iod = request.GET.get('caio')

# Fetch the correct customer based on whether it is a retailer or wholesaler
    cartrecustomer = retailer_reg.objects.get(id=cid)  # Assuming you need WholesalerReg here
    cartreproduct = farmer_upload.objects.get(id=iod)

    cartitem, created = recart_tbl.objects.get_or_create(re_customer=cartrecustomer, re_product=cartreproduct)

    if not created:
        cartitem.quandity += 1
        cartitem.save()
        messages.success(request, "Item added to cart....")
    return redirect("/repro")

def re_cartview(request):
    
    cid = request.session['reid']  # Get the customer ID from session
    cobj = retailer_reg.objects.get(id=cid)  # Get the wholesaler object using the ID
    cartobj = recart_tbl.objects.filter(re_customer=cobj)  # Get the cart items for this customer
    
    if cartobj:  # If there are items in the cart
        total_price = 0
        for i in cartobj:
            pro = i.re_product.product_price * i.quandity  # Assuming 'quantity' is the correct field name
            total_price += pro  # Add the product's total price to the total_price accumulator
        return render(request, 'retailer_cart.html', {"total": total_price, "cart": cartobj})  # Render the cart page with total price and cart items
    else:  # If the cart is empty
        return render(request, 're_empty_cart.html')  # Render the cart page with a message
    
def re_cartdelete(req,):
    idn=req.GET.get('pid')
    cartitem=recart_tbl.objects.get(id=idn)
    cartitem.delete()
    return redirect("/re_cartview")