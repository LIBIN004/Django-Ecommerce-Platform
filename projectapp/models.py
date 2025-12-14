from django.db import models

class adminuser(models.Model):
    name=models.CharField(max_length=100)
    username=models.CharField(max_length=100,null=True)
    email=models.EmailField(default='example@gmail.com')
    password=models.CharField(max_length=100)


class staff_sign(models.Model):
    staff_id=models.CharField(max_length=20,unique=True)
    name=models.CharField(max_length=255)
    username=models.CharField(max_length=255)
    email=models.EmailField()
    password=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)

class vendor(models.Model):
    vendorname=models.CharField(max_length=255)
    vendorid = models.CharField(max_length=50, primary_key=True)
    email=models.EmailField()
    vendorpassword=models.CharField(max_length=100,null=True,blank=True)
    productbrought=models.CharField(max_length=255)

class product(models.Model):
    product_id=models.AutoField(primary_key=True)
    product_name=models.CharField(max_length=255)
    role=models.CharField(max_length=100)
    vendor_id=models.CharField(max_length=100)
    vendor_product_brand=models.CharField(max_length=200)
    describtion=models.TextField()
    category=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    available_quantity=models.IntegerField()
    manufacture_date=models.DateTimeField(auto_now_add=True)
    image=models.ImageField(upload_to='photos/')
    uploaded_at=models.DateTimeField(auto_now_add=True)
    


class user_data(models.Model):
    username=models.CharField(max_length=255)
    password=models.CharField(max_length=100,null=True,blank=True)
    email=models.EmailField()
    image=models.ImageField(upload_to='photos/')

