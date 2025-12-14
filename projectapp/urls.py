from django.urls import path

from .views import user_product,adminusers,adminlogin,staff_signs,adminhome,createvendor,vendor_login,vendor_list,staffmanage,vendormanage,updatevendor,up_vendor,delvendor,staff_list,search_staff,search_vendor,update_staff,up_staff,delstaff,deletestaff,admin_product,display_product,vendor_product,product_update,pro_up,del_product,product_delete,admin_display,user_sign,user_login,user_logout


urlpatterns=[
    path('user_product',user_product),
    path('adminusers',adminusers),
    path('adminlogin',adminlogin),
    path('staff_signs',staff_signs),
    path('adminhome',adminhome),
    path('createvendor',createvendor),
    path('vendor_login',vendor_login),
    path('vendor_list',vendor_list),
    path('staffmanage',staffmanage),
    path('vendormanage',vendormanage),
    path('updatevendor',updatevendor),
    path('up_vendor/<vendorid>',up_vendor),
    path('delvendor/<vendorid>',delvendor),
    path('staff_list',staff_list),
    path('search_staff',search_staff),
    path('search_vendor',search_vendor),
    path('update_staff',update_staff),
    path('up_staff/<staff_id>',up_staff),
    path('deletestaff',deletestaff),
    path('delstaff/<staff_id>',delstaff),
    path('admin_product',admin_product),
    path('display_product',display_product),
    path('vendor_product',vendor_product),
    path('product_update',product_update),
    path('pro_up/<product_id>',pro_up),
    path('del_product/<product_id>',del_product),
    path('product_delete',product_delete),
    path('admin_display',admin_display),
    path('user_sign',user_sign),
    path('user_login',user_login),
    path('user_logout',user_logout)


]