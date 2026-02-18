from django.contrib import admin
from myapp.models import rentalproducts,userreg,customerrequest,booking


# Register your models here.
class adminrentalproduct(admin.ModelAdmin):
    list_display = ('code','name','price','rentalprice','file','available')

admin.site.register(rentalproducts,adminrentalproduct)

class admuserreg(admin.ModelAdmin):
    list_display=('id','username','email','phone','rights')

class admcust(admin.ModelAdmin):
    list_display=('id','uname','tname','dfrom','dto','status')

admin.site.register(userreg,admuserreg)
admin.site.register(customerrequest,admcust)
