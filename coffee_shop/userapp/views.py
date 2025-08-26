from turtle import reset
from django.shortcuts import render,redirect
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login as auth_login  
from retailer_app. models import retailer_reg
from admin_app .models import feedback


from.models import farmer_reg,farmer_upload,cart_tbl,wholesaler_reg,Order,Cart_Order
from django.http import HttpResponse

from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth import authenticate, login as auth_login


# Create your views here.
def index (req):
    return render(req,'index.html')
def about(req):
    return render(req,"about.html")
def signin_btn(req):
    return render(req,"signup_buttons.html")

def farmerreg(req):
    if req.method=='POST':
        uname=req.POST.get('user')
        mob=req.POST.get('mob')
        email=req.POST.get('em')
        passw=req.POST.get('ps')
        cpassw=req.POST.get('cps')
        obj=farmer_reg.objects.create(name=uname,mobilenumber=mob,email=email,password=passw,cpassword=cpassw)
        obj.save()
        if obj:
            return redirect("/login")
        else:
            return render (req,"farmer_reg.html")
    return render(req,'farmer_reg.html')

def retailerreg(req):
    if req.method=='POST':
        name=req.POST.get('userid')
        mob=req.POST.get('mobile')
        ema=req.POST.get('email')
        pas=req.POST.get('pss')
        cpass=req.POST.get('cpss')
        obj=wholesaler_reg.objects.create(r_name=name,r_mobilenumber=mob,r_email=ema,r_password=pas,r_cpassword=cpass)
        obj.save()
        if obj:
            return redirect("/login")
        else:
            return render (req,"wholesaler_reg.html")
    return render(req,'wholesaler_reg.html')

def login (req):
    if req. method=='POST':
        l_email=req.POST.get('em')
        passw=req.POST.get('ps')
        user=authenticate(req,username=l_email,password=passw)
        if user is not None:
            auth_login(req,user)
            if user.is_superuser:
                return redirect("/Dashbord")
            return redirect("/login")
        farmer=farmer_reg.objects.filter(email=l_email,password=passw).first()
        if farmer:
            req.session['emai']=l_email
            req.session['passwo']=passw
            req.session['fid']=farmer.id
            return render(req,"farmer_home.html")
        wholesaler=wholesaler_reg.objects.filter(r_email=l_email,r_cpassword=passw).first()
        if wholesaler :
            req.session['emai']=l_email
            req.session['pas']=passw
            req.session['rid']=wholesaler.id
            
            return redirect('/whosale_data')
        retailer=retailer_reg.objects.filter(email=l_email,cpassword=passw).first()
        if retailer:
            req.session['reemai']=l_email
            req.session['repas']=passw
            req.session['reid']=retailer.id
            return redirect("/retailerhome")
        return render(req,"login_erroer.html")
    return render(req,"login.html")
        

def farmerhome(req):
    return render(req,'farmer_home.html')

def wholesaler_home(req):
    return render(req,'whole_home.html')

def whole_data(req):
    review=feedback.objects.all()
    data=farmer_upload.objects.all()
    return render(req,'whole_product.html',{'farmerdata':data,"feed":review})

def upload(req):
    idnn=req.session['fid']
    obb=farmer_reg.objects.get(id=idnn)
    if req.method=='POST':
        name=req.POST.get('user')
        mob=req.POST.get('mob')
        email=req.POST.get('em')
        loc=req.POST.get('loc')
        p_name=req.POST.get('pname')
        p_price=req.POST.get('pprice')
        qty=req.POST.get('qty')
        p_img=req.FILES.get('pic')
        des=req.POST.get('des')
        
    
        obj=farmer_upload.objects.create(farmer_name=name,farmer_email=email,farmer_mobile=mob,farmer_location=loc,product_name=p_name,product_price=p_price,product_img=p_img,product_description=des,qty=qty)
        obj.save()
        if obj:
            
            msg="Upload successful"
            return render(req,'thanks_upload.html',{"msg":msg})
    return render(req,'farmerupload.html',{"data":obb})




    





def product_list(request):
    # Check if the farmer ID exists in the session
    farmer_id = request.session.get('fid')
    if not farmer_id:
        return HttpResponse("Farmer ID not found in session", status=400)  # Or redirect to a login page
    
    try:
        # Try to get the farmer object
        farmer = farmer_reg.objects.get(id=farmer_id)
    except farmer_reg.DoesNotExist:
        # If the farmer does not exist, handle the error gracefully
        return HttpResponse("Farmer not found", status=404)
    
    # Retrieve products uploaded by the farmer
    products = farmer_upload.objects.filter(farmer_name=farmer.name)

    if products.exists():
        return render(request, "prodact_details.html", {"product": products})
    else:
        return render(request, "empty_inventory.html")
    
    

    


def cart(request):
    # Logic for handling the cart
       cid = request.session['rid']
       iod=request.GET.get('io')
       cartcustomer = wholesaler_reg.objects.get(id=cid)
       cartproduct = farmer_upload.objects.get(id=iod)
       cartitem,created = cart_tbl.objects.get_or_create(customer=cartcustomer,product=cartproduct)
       if not created:
           cartitem.quandity+=1
           cartitem.save()
           messages.success(request,"Item added  to cart....")
       return redirect("/whole_data")

    
def cartview(request):
    cid = request.session['rid']  # Get the customer ID from session
    cobj = wholesaler_reg.objects.get(id=cid)  # Get the wholesaler object using the ID
    cartobj = cart_tbl.objects.filter(customer=cobj)  # Get the cart items for this customer
    
    if cartobj:  # If there are items in the cart
        total_price = 0
        for i in cartobj:
            pro = i.product.product_price * i.quandity  # Assuming 'quantity' is the correct field name
            total_price += pro  # Add the product's total price to the total_price accumulator
        return render(request, 'cartpage.html', {"total": total_price, "cart": cartobj})  # Render the cart page with total price and cart items
    else:  # If the cart is empty
        return render(request, 'empty_cart.html')  # Render the cart page with a message


def cartdelete(req,):
    idn=req.GET.get('pid')
    cartitem=cart_tbl.objects.get(id=idn)
    cartitem.delete()
    return redirect("/cartview")



def delete_product(request):
    idno=request.GET.get('idno')
    obj=farmer_upload.objects.get(id=idno)
    obj.delete()
    return redirect("/product")

def edit_product(request):
    idno = request.GET.get('idn')
    obj = farmer_upload.objects.filter(id=idno)
    return render (request,"farmer_product_edit.html",{"product":obj})

def update (request):
    if request.method=="POST":
        productname= request.POST.get('p_name')
        produtprice= request.POST.get('p_price')
        description = request.POST.get('des')
        spec= request.POST.get('spe')
        offer= request.POST.get('offer')
        quandity= request.POST.get('qty')
        idno=request.POST.get('idl')
        
        farmer_upload.objects.filter(id=idno).update(product_name=productname,product_price=produtprice,product_description=description,qty=quandity) 
        return redirect("/product")
    return render(request,"farmer_product_edit.html")

def more(req):
    pid=req.GET.get('pid')
    farmer=farmer_upload.objects.filter(id=pid)
    return render(req,'prodetails.html',{"farmer_details":farmer})



from django.core.mail import send_mail
from django.conf import settings


def review(req):
    data=feedback. objects.all()
    return render(req,'review.html',{"data":data})



def wholesaler_order (req):
    if req.method=='POST':
        name=req.POST.get('name')
        email=req.POST.get('email')
        mobile=req.POST.get('mobile')
        pro=req.POST.get('product')
        qty=req.POST.get('quantity')
        delivary=req.POST.get('delivery_address')
        oder_obj=order_tbl.objects.create(fullname=name,ph=mobile,mail_id=email,order_pro=pro,order_quan=qty,delivary_address=delivary)
       



    return render (req,'order.html')


import razorpay
from django.http import JsonResponse
razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))


import razorpay
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from .models import Order  # Ensure your model is imported

# Initialize Razorpay client
razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
def create_order(request, product_id):
    """Create a Razorpay order and return the payment link."""
    # Get the product from the database
    product = get_object_or_404(farmer_upload, id=product_id)

    # Get quantity from the request (either from query parameters or POST data)
    qty = request.GET.get('quantity', 1)  # Default to 1 if not provided

    # Validate quantity
    try:
        qty = int(qty)
        if qty < 1:
            return JsonResponse({"error": "Quantity must be a positive integer."}, status=400)
    except ValueError:
        return JsonResponse({"error": "Invalid quantity."}, status=400)

    # Calculate the total amount: price * quantity
    amount = int(product.product_price * qty * 100)  # Convert to paise (Razorpay uses smallest currency unit)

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
        quantity=qty,  # Save quantity in the order
        razorpay_order_id=razorpay_order['id'],
        amount=amount / 100,  # Convert back to INR
    )

    # Return the Razorpay order details to the frontend
    return JsonResponse({
        "razorpay_order_id": razorpay_order['id'],
        "razorpay_key": settings.RAZORPAY_KEY_ID,
        "amount": amount / 100,  # Send back the amount in INR
    })


def create_cart_order(request):
    try:
        # Get customer details
        idno = request.session.get('rid')
        if not idno:
            return JsonResponse({"error": "User not authenticated"}, status=400)

        cusobj = wholesaler_reg.objects.get(id=idno)
        cart_items = cart_tbl.objects.filter(customer=cusobj)

        if not cart_items.exists():
            return JsonResponse({"error": "Cart is empty"}, status=400)

        # Calculate total price
        total_price = sum(item.product.product_price * item.quandity for item in cart_items)
        amount_in_paise = int(total_price * 100)

        # Create Razorpay order
        razorpay_order = razorpay_client.order.create({
            "amount": amount_in_paise,
            "currency": "INR",
            "payment_capture": "1"
        })

        # Store order in DB (without product_id)
        order = Cart_Order.objects.create(
            customer=cusobj,
            razorpay_order_id=razorpay_order['id'],
            amount=total_price,  # Store total cart amount
        )

        return JsonResponse({
            "razorpay_order_id": razorpay_order['id'],
            "razorpay_key": settings.RAZORPAY_KEY_ID,
            "amount": total_price
        })
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
    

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

   


    















                    

    



