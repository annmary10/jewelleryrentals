from django.shortcuts import render,redirect
from myapp.models import rentalproducts,userreg,customerrequest,booking
import pyttsx3
from django.db.models.functions import Coalesce
from django.db.models import Sum
from django.db.models import Max,Value
from django.db.models import F
from datetime import datetime,timedelta,date
# Create your views here.

def index(request):
    return render(request,"index.html")


def showadminpanel(request):
    return render(request,'adminpage.html')

def insertproduct(request):
    if request.method == "POST":
        code=request.POST.get('code')
        name=request.POST.get('name')
        price=request.POST.get('price')
        rentalprice=request.POST.get('rentalprice')
        file=request.FILES['file']
        available=request.POST.get('available')
        sa=rentalproducts(code=code,name=name,price=price,rentalprice=rentalprice,file=file,available=available)
        sa.save()
    return render(request, 'AdminAddOrnaments.html')
def showtable(request):
    srec=rentalproducts.objects.all()
    return render(request, 'AdminOrnamentList.html',{"srec":srec})
def removeproduct(request,id):
    rentalproducts.objects.filter(id=id).delete()
    return redirect("/lst/")
def modifyproduct(request,id):
    if request.method=="POST":
        code = request.POST.get('code')
        name = request.POST.get('name')
        price = request.POST.get('price')
        rentalprice = request.POST.get('rentalprice')
        available = request.POST.get('available')
        rentalproducts.objects.filter(id=id).update(code=code,name=name,price=price,rentalprice=rentalprice,available=available)
        return redirect("/lst/")
    srec=rentalproducts.objects.filter(id=id)
    for j in srec:
        code = j.code
        name = j.name
        price = j.price
        rentalprice = j.rentalprice
        file = j.file
        available = j.available
        return render(request,"AdminEditOrnaments.html",{"code":code,"name":name,"price":price,"rentalprice":rentalprice,"available":available})


def userregistration(request):
    if request.method=="POST":
        fname=request.POST.get('fname')
        em = request.POST.get('email')
        phone = request.POST.get('phone')
        uname=request.POST.get('uname')
        pword=request.POST.get('pword')
        ta=userreg(fname=fname,email=em,phone=phone,username=uname,pword=pword)
        ta.save()
        return redirect("/h/")
    return render(request,"userreg.html")


def login(request):
    if request.method=="POST":
        u = request.POST.get('uname')
        p = request.POST.get('pword')

        found = 0
        srec = userreg.objects.filter(username=u, pword=p)
        if srec.exists():
            found = 1
            for j in srec:
                id = j.id
                n = j.fname
                r = j.rights
        if found == 0:
            engine = pyttsx3.init()
            msg = "sorry Invalid user"
            engine.say(msg)
            engine.runAndWait()
        else:
            request.session['id'] = id
            request.session['name'] = n
            request.session['uname'] = u
            request.session['pword'] = p
            request.session['rights'] = r
            if r == "admin":
                return redirect("/ap/")
            elif r == "user":
                return redirect("/up/")

    return render(request, "login.html")

def adminpage(request):
    return render(request,"adminpage.html")

def showuserpage(request):
    frec=rentalproducts.objects.all()
    return render(request,"userpage.html",{"frec":frec})


def adminlistrequest(request):
    trec = customerrequest.objects.filter(status='New Request')
    return render(request,"adminuserrequestlist.html",{"trec":trec})


def admintoolapprove(request,id):
    customerrequest.objects.filter(id=id).update(status='Accept')
    return redirect("/alur/")

def admintoolreject(request,id):
    crec=customerrequest.objects.filter(id=id)
    for j in crec:
        rf=j.dfrom
        rt=j.dto
        tid=j.tid
    customerrequest.objects.filter(id=id).update(status='Rejected')
    booking.objects.filter(bdate__range=(rf, rt), tid=tid).delete()
    return redirect("/alur/")

def admintoolsissue(request):
    trec = customerrequest.objects.filter(status='Accept')
    return render(request, "AdminOrnamentIssue.html",{"trec":trec})

def admintooldelivery(request,id):
    customerrequest.objects.filter(id=id).update(status='Issued')
    return redirect("/atisu/")



def admintoolsreturn(request):
    trec=customerrequest.objects.filter(status='Issued')
    return render(request,"AdminornamentReturn.html",{"trec":trec})

def admingenerateinvoice(request,id):
    cdate=date.today()
    crec=customerrequest.objects.filter(id=id)
    for j in crec:
        tname=j.tname
        dfrom=j.dfrom
        rent=j.rent
        userid=j.uid
    date_format = "%Y-%m-%d"
    a = datetime.strptime(str(dfrom), date_format)
    b = datetime.strptime(str(cdate), date_format)
    delta = b - a
    diff = int(delta.days)
    if diff==0:
        diff=1
    trent=rent*1

    urec=userreg.objects.filter(id=userid)
    for j in urec:
        uname=j.fname
        email=j.email
        phone=j.phone

    customerrequest.objects.filter(id=id).update(dto=cdate,trent=trent,nofdays=diff,status='Returned')
    return render(request,"admininvoice.html",{"uname":uname,"email":email,"phone":phone,"a":a,"b":b,"trent":trent,"tname":tname,"rent":rent,"diff":diff})

def adminrentalhistory(request):
    trec = customerrequest.objects.filter(status='Returned')
    return render(request, "adminrentalhistory.html",{"trec":trec})

def changepassword(request):
    if request.method == "POST":
        t1 = request.POST.get('t1')
        t2 = request.POST.get('t2')
        t3 = request.POST.get('t3')
        u = request.session['uname']
        p = request.session['pword']
        if p ==t1:
            if t2 == t3:
                userreg.objects.filter(username=u, pword=p).update(pword=t2)
                return redirect('/h/')
            else:
                engine = pyttsx3.init()
                msg = "sorry password missmatch"
                engine.say(msg)
                engine.runAndWait()
        else:
            engine = pyttsx3.init()
            msg = "invalid user"
            engine.say(msg)
            engine.runAndWait()
    return render(request, "changepassword.html")

def userrequest(request,id):
    rec=rentalproducts.objects.filter(id=id)
    for j in rec:
        pname=j.name
        rent=j.rentalprice
    fname=request.session['name']
    uid=request.session['id']
    if request.method=="POST":
        rf=request.POST.get('rf')
        rt = request.POST.get('rt')
        count = booking.objects.filter(bdate__range=(rf, rt), tid=id).count()
        if count > 0:
            engine = pyttsx3.init()
            msg = "sorry Booking Exist"
            engine.say(msg)
            engine.runAndWait()
            ms="Sorry Booking Exist Try another Dates"
            return render(request, "userrequest.html", {"pname": pname, "rent": rent, "fname": fname,"ms":ms})
        else:
            date_format = "%Y-%m-%d"
            a = datetime.strptime(str(rf), date_format)
            b = datetime.strptime(str(rt), date_format)
            delta = b - a
            diff = int(delta.days)
            for m in range(0, diff + 1):
                bdate = a + timedelta(m)
                bo = booking(tid=id,bdate=bdate)
                bo.save()
            tr=rent*diff
            ca=customerrequest(uid=uid,uname=fname,tid=id,tname=pname,dfrom=rf,dto=rt,nofdays=diff,rent=rent,trent=tr)
            ca.save()
            engine = pyttsx3.init()
            msg = "Booking Accepted"
            engine.say(msg)
            engine.runAndWait()
            return redirect("/up/")
    return render(request,"userrequest.html",{"pname":pname,"rent":rent,"fname":fname})


def userviewstatus(request):
    trec=customerrequest.objects.filter(uid=request.session['id'])
    return render(request,"userviewstatus.html",{"trec":trec})


def about(request):
    return render(request,"about-us.html")

def contact(request):
    return render(request,"contact-us.html")





