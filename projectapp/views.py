from django.shortcuts import render,redirect
from .models import adminuser,staff_sign,vendor,product,user_data
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate


def user_product(request):
     if request.user.is_authenticated:
        a = product.objects.all()
        c=user_data.objects.filter(username=request.user.username).first()
        return render(request, 'user_product.html', {'a': a,'c':c})
     else:
        return render(request, 'user_product.html', {'a': None})

def adminusers(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        username=request.POST.get('username')
        password=request.POST.get('password')
        if adminuser.objects.filter(email=email).exists():
            return render(request,'admins.html',{'warning':'THIS ACCOUNT ALREAGY EXISTS'})
        send_mail(
            subject="Amazon Team",                    
            message=f"Hello {name},\nThis is your Username:'{username}'\nThis is your password:'{password}",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
            )
        adminuser.objects.create(name=name,email=email,password=password,username=username)
        return redirect(adminhome)
    return render(request,'admins.html')

def adminhome(request):
    return render(request,'adminhome.html')

def adminlogin(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password') 
        if adminuser.objects.filter(username=username,password=password).exists():
            return redirect(display_product)
        else:
            return render(request,'adminlogin.html',{'warning':'inavlid'})
    return render(request,'adminlogin.html')

def staff_signs(request):
    if request.method=='POST':
        name=request.POST.get('name')
        staff_id=request.POST.get('staffid')
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        created_at=request.POST.get('created_at')
        
        if staff_sign.objects.filter(username=username).exists():
            return render(request,'staff_sign.html',{'warning':'username already exists'})
        if staff_sign.objects.filter(email=email).exists():
            return render(request,'staff_sign.html',{'email':'email already exixsts'})
        else:
            send_mail(
            subject="Amazon Team",                    
            message=f"Hello {name},\nThis is your Username:'{username}'\nThis is your password:'{password}'\nThis is Your staffID:'{staff_id}'",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
            )
            staff_sign.objects.create(name=name,staff_id=staff_id,username=username,password=password,email=email,created_at=created_at)
            return redirect(adminhome)
    return render(request,'staff_sign.html')


def staff_logins(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        if staff_sign.objects.filter(username=username,password=password).exists():
            return redirect(adminhome)
        else:
             return render(request,'staff_login.html',{'warning':'invalid'})
    return render(request,'staff_login.html')


def createvendor(request):
    if request.method =='POST':
        vendorname=request.POST.get('vendorname')
        vendorid=request.POST.get('vendorid')
        email=request.POST.get('email')
        vendorpassword=request.POST.get('vendorpassword')
        productbrought=request.POST.get('productbrought')
        if vendor.objects.filter(vendorid=vendorid).exists():
            return render(request,'vendor.html',{'vendorid':'This vendorid exists'})
        else:
            send_mail(
            subject="Amazon Team",                    
            message=f"Hello {vendorname},'\nThis is your password:'{vendorpassword}'\nThis is Your staffID:'{vendorid}'",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
            )
            vendor.objects.create(vendorname=vendorname,vendorid=vendorid,email=email,vendorpassword=vendorpassword,productbrought=productbrought)
        return render(request,'vendor.html')
    return render(request,'vendor.html')

def vendor_login(request):
    if request.method == 'POST':
        vendorid=request.POST.get('vendorid')
        vendorpassword=request.POST.get('vendorpassword')
        if vendor.objects.filter(vendorid=vendorid,vendorpassword=vendorpassword).exists():
            return redirect(vendor_product)
        else:
            return render(request,'vendor_login.html',{'msg':'invalid'})
    return render(request,'vendor_login.html')
def vendor_list(request):
    List=vendor.objects.all()
    return render(request,'vendorlist.html',{'list':List})
def staff_list(request):
    List=staff_sign.objects.all()
    return render(request,'stafflist.html',{'list':List})


# Update vendor
def updatevendor(request):
    if request.method=='POST':
        vendorname=request.POST.get('vendorname')
        vendorid=request.POST.get('vendorid')
        email=request.POST.get('email')
        vendorpassword=request.POST.get('vendorpassword')
        productbrought=request.POST.get('productbrought')
        vendor.objects.filter(vendorid=vendorid).update(vendorname=vendorname,email=email,vendorpassword=vendorpassword,productbrought=productbrought)
        send_mail(
            subject="Amazon Team",                    
            message=f"Hello {vendorname}\n'UPDATED YOUR DETAILS','\nThis is your password:'{vendorpassword}'\nThis is Your staffID:'{vendorid}'",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
            )
        return redirect(vendor_list)
    return render(request,'updatevendor.html')

def up_vendor(request,vendorid):
    up=vendor.objects.filter(vendorid=vendorid).first()
    return render(request,'updatevendor.html',{'up':up})

# Delete vendor
def deletevendor(request):
    if request.method=='POST':
        vendorname=request.POST.get('vendorname')
        vendorid=request.POST.get('vendorid')
        email=request.POST.get('email')
        vendor.objects.filter(vendorid=vendorid).delete()
        send_mail(
            subject="Amazon Team",                    
            message=f"Hello {vendorname}\n'Your accout is deleted'",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
        )
        return redirect(vendor_list)
    return render(request,'deletevendor.html')

def delvendor(request,vendorid):
    d=vendor.objects.filter(vendorid=vendorid).first()
    return render(request,'deletevendor.html',{'d':d})

def staffmanage(request):
    return render(request,'managestaff.html')

def vendormanage(request):
    return render(request,'managevendor.html')

def search_staff(request):
    staff_id=request.GET['staff_id']
    a=staff_sign.objects.filter(staff_id=staff_id).first()
    return render(request,'stafflist.html',{'a':a})

def search_vendor(request):
    vendorid=request.GET['vendorid']
    a=vendor.objects.filter(vendorid=vendorid).first()
    return render(request,'vendorlist.html',{'a':a})

def update_staff(request):
    if request.method=='POST':
        name=request.POST.get('name')
        staff_id=request.POST.get('staff_id')
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        staff_sign.objects.filter(staff_id=staff_id).update(name=name,email=email,password=password,username=username)
        send_mail(
            subject="Amazon Team",                    
            message=f"Hello {name}\n'UPDATED YOUR DETAILS','\nThis is your password:'{password}'\nThis is Your staffID:'{staff_id}'",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
            )
        return redirect(staff_list)
    return render(request,'updatestaff.html')

def up_staff(request,staff_id):
    up=staff_sign.objects.filter(staff_id=staff_id).first()
    return render(request,'updatestaff.html',{'up':up})

def deletestaff(request):
    if request.method=='POST':
        name=request.POST.get('vendorname')
        staff_id=request.POST.get('vendorid')
        email=request.POST.get('email')
        staff_sign.objects.filter(staff_id=staff_id).delete()
        send_mail(
            subject="Amazon Team",                    
            message=f"Hello {name}\n'Your accout is deleted'",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
        )
        return redirect(staff_list)
    return render(request,'deletestaff.html')

def delstaff(request,staff_id):
    d=staff_sign.objects.filter(staff_id=staff_id).first()
    return render(request,'deletestaff.html',{'d':d})

def admin_product(request):
    if request.method=='POST':
        product_id=request.POST.get('product_id')
        product_name=request.POST.get('product_name')
        describtion=request.POST.get('describtion')
        category=request.POST.get('category')
        price=request.POST.get('price')
        manufacture_date=request.POST.get('manufacture_date')
        image=request.FILES['image']
        available_quantity=request.POST.get('available_quantity')
        uploaded_at=request.POST.get('uploaded_at')
        role=request.POST.get('role')
        if product.objects.filter(product_id=product_id).exists():
            return render(request,'admin_product.html',{'msg':'Product ID already exsists'})
        product.objects.create(product_id=product_id,product_name=product_name,describtion=describtion,category=category,price=price,manufacture_date=manufacture_date,image=image,uploaded_at=uploaded_at,available_quantity=available_quantity,role=role)
        return redirect(display_product)
    return render(request,'admin_product.html')

def display_product(request):
    a=product.objects.all()
    return render(request,'display_product.html',{'a':a})

def vendor_product(request):
    if request.method=='POST':
        product_id=request.POST.get('product_id')
        product_name=request.POST.get('product_name')
        describtion=request.POST.get('describtion')
        category=request.POST.get('category')
        vendor_id=request.POST.get('vendor_id')
        vendor_product_brand=request.POST.get('vendor_product_brand')
        price=request.POST.get('price')
        manufacture_date=request.POST.get('manufacture_date')
        image=request.FILES['image']
        available_quantity=request.POST.get('available_quantity')
        uploaded_at=request.POST.get('uploaded_at')
        role=request.POST.get('role')
        if product.objects.filter(product_id=product_id).exists():
            return render(request,'vendor_product.html',{'msg':'Product ID already exsists'})
        product.objects.create(product_id=product_id,product_name=product_name,describtion=describtion,category=category,price=price,manufacture_date=manufacture_date,image=image,uploaded_at=uploaded_at,available_quantity=available_quantity,role=role,vendor_product_brand=vendor_product_brand,vendor_id=vendor_id)
        return render(request,'vendor_product.html')
    return render(request,'vendor_product.html')

def product_update(request):
    if request.method=='POST':
        product_id=request.POST.get('product_id')
        product_name=request.POST.get('product_name')
        describtion=request.POST.get('describtion')
        category=request.POST.get('category')
        vendor_id=request.POST.get('vendor_id')
        vendor_product_brand=request.POST.get('vendor_product_brand')
        price=request.POST.get('price')
        image=request.FILES['image']
        a=product.objects.get(product_id=product_id)
        a.image=image
        a.save()
        available_quantity=request.POST.get('available_quantity')
        role=request.POST.get('role')
        if product.objects.filter(role='admin').exists():
            product.objects.filter(product_id=product_id).update(product_name=product_name,describtion=describtion,category=category,price=price,available_quantity=available_quantity,role=role)
        else:
            product.objects.filter(product_id=product_id).update(product_name=product_name,describtion=describtion,category=category,price=price,available_quantity=available_quantity,role=role,vendor_product_brand=vendor_product_brand,vendor_id=vendor_id)
        return redirect(display_product)
    return render(request,'product_update.html')

def pro_up(request,product_id):
    a=product.objects.filter(product_id=product_id).first()
    return render(request,'product_update.html',{'a':a})

def product_delete(request):
    if request.method=='POST':
        product_id=request.POST.get('product_id')
        if product.objects.filter(role='admin').exists():
            product.objects.filter(product_id=product_id).delete()
        else:
            product.objects.filter(product_id=product_id).delete()
        return redirect(display_product)
    return render(request,'product_delete.html')

def del_product(request,product_id):
    a=product.objects.filter(product_id=product_id).first()
    return render(request,'product_delete.html',{'a':a})

def admin_display(request):
    a=product.objects.all()
    return render(request,'admin_display.html',{'a':a})

def user_sign(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        image=request.FILES['image']
        if User.objects.filter(username=username).exists():
            return render(request,'user_sign.html',{'m1':'This username is already exists ❌'})
        if User.objects.filter(email=email).exists():
            return render(request,'user_sign',{'m2':'This email already exists ❌'})
        user_data.objects.create(username=username,password=password,email=email,image=image)
        user=User.objects.create_user(password=password,email=email,username=username)
        user.save()
        login(request,user)
        send_mail(
            subject="Amazon Team",                    
            message=f"Hello {username}\n 'Your accout is Successfull created ✔'",   
            from_email='vengatlibin@gmail.com',      
            recipient_list=[email],  
            fail_silently=False,
        )
        return redirect(user_product)
    return render(request,'user_sign.html')
def user_login(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user is None :
            return render(request,'user_login.html',{'m1':'Did not match❌'})
        else:
            login(request,user)
            return redirect(user_product)
    return render(request,'user_login.html')
def user_logout(request):
    logout(request)
    return redirect(user_login)
















