from django.shortcuts import render,redirect
from userapp.models import *
from userapp.models import farmer_upload,Order
from retailer_app.models import retailer_reg
from . models import feedback


# Create your views here.
def Dashbord(req):
    return render(req,'Dashbord.html')

def wholesalers(request):
    wholesalers=wholesaler_reg.objects.all()
    return render(request,'admin_wholesalers.html',{'wholesalers':wholesalers})

def adminfrm(request):
    farmers=farmer_upload.objects.all()
    return render(request,'admin_farmer.html',{"farmrs":farmers})
def admin_retailer(req):
    rretailer=retailer_reg.objects.all()
    return render(req,"admin_retailer.html",{"retailer":rretailer})

def admin_pro(request):
    products=farmer_upload.objects.all()
    return render(request,'admin_pro.html',{"products":products})

def admin_pro_delete(request):
    idn=request.GET.get('idn')
    pro=farmer_upload.objects.filter(id=idn)
    pro.delete()
    return redirect("/admin_pro")

def feed_backs(req):
    idn=req.session['rid']
    idno=req.session['reid']
    obb=wholesaler_reg.objects.get(id=idn) or retailer_reg.objects.get(id=idno)
    if req.method=='POST':
        name=req.POST.get('name')
        email=req.POST.get('email')
        img= req.FILES.get('pic')
        des=req.POST.get('feedback')
        
        review=feedback.objects.create(discription=des,email=email,name=name,picture=img)
        if review:
            return render(req,'feedback.html',{"upload":'Feedback  uploaded'})
            
        return render(req,'feedback.html',{"error":'Feedback not uploaded'})
    return render(req,'feedback.html',{"whol":obb})



def view_all_feedback(request):
    # Query all feedback entries from the database
    feedback_entries = feedback.objects.all()
    return render(request, 'admin_feedback.html', {'feedback_entries': feedback_entries})

def sale_list(request):
    # Fetch all products
    products = Order.objects.all()

    # Render the sale list template with the products
    return render(request, 'salelist.html', {'products': products})



