from django.shortcuts import render,redirect
from . import models
import datetime


#for email sending
from . import emailAPI
from django.http import HttpResponse


# For Sending otp
import random
from django.core.mail import send_mail
from django.conf import settings

#for online payment
import razorpay
from django.views.decorators.csrf import csrf_exempt



def sessioncheckmajorpro_middleware(get_response):
 def middleware(request):
    if request.path=='/masterpage/' or request.path=='/forgotpassword/' or request.path=='/payment/' or request.path=='/register/' or request.path=='/success/' or request.path=='/verificationform/': 
      if "emailid" not in request.session:  
            response=redirect('/login/')
      else:
            response=get_response(request)
    else:
        response=get_response(request)
    return response
 return middleware 



def home(request):
    return render(request,"masterpage.html")
    

def register(request):
    if(request.method=="GET"):
        return render(request,"register.html",{"msg":""})
    else:
        name=request.POST.get("name")
        mobile=request.POST.get("mobile")
        pannumber=request.POST.get("pannumber")
        address=request.POST.get("address")     
        emailid=request.POST.get("emailid").strip().lower()
        password=request.POST.get("password")

        #check for email id duplicate
    
        if models.mstuser.objects.filter(emailid=emailid.strip()).exists():        
            return render(request, "register.html", {
                "msg": "Email already registered"
            })
      

        # check for mobile no. duplicate
        if models.mstuser.objects.filter(mobile=mobile.strip()).exists():
            return render(request, "register.html", {
                "msg": "Mobile No. already registered"
            })

        #check for pan no. duplicate
        if models.mstuser.objects.filter(pannumber=pannumber.strip().upper()).exists():
            return render(request, "register.html", {
                "msg": "PAN No. already registered"
            })
        
        role="client"
        qualification=""
        experience=""
        status="In-Active"

        x=datetime.datetime.now()
        info=x.strftime("%Y/%m/%d")

        res=models.mstuser(
            name=name,
            mobile=mobile,
            pannumber=pannumber,
            address=address,
            emailid=emailid,
            password=password,
            role=role,
            qualification=qualification,
            experience=experience,
            status=status,
            info=info
        )
        res.save()

        emailAPI.sendMail(emailid,password)

        #for online payment -----------------------------------
        #client = razorpay.Client(auth=("rzp_test_SlANsqmaKMWTua", "9dxk4PWmFOZufpdud1AejVDz"))
        client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )
        payment = client.order.create({
            "amount": 50000,  # ₹500 (amount in paisa)
            "currency": "INR",
            "payment_capture": 1
        })

        # store order id in session
        request.session['order_id'] = payment['id']
        request.session['email'] = emailid

        return render(request, "payment.html", {
        "order_id": payment['id'],
        "amount": 50000,        
        "razorpay_key": settings.RAZORPAY_KEY_ID,        
        "name": name,
        "email": emailid,
        "mobile": mobile
    })
       # user = models.mstuser.objects.get(emailid=request.session.get("email"))
       # user.status = "Active"
        #------------------------------------------------------
     
        return render(request,"register.html",
                      {"msg":"Profile Created Successfully"})
    

@csrf_exempt
def payment_success(request):
    if request.method == "POST":
        client = razorpay.Client(
            auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
        )

        params_dict = {
            'razorpay_order_id': request.POST.get('razorpay_order_id'),
            'razorpay_payment_id': request.POST.get('razorpay_payment_id'),
            'razorpay_signature': request.POST.get('razorpay_signature')
        }

        try:
            client.utility.verify_payment_signature(params_dict)

            # Activate user after payment
            email = request.session.get("email")
            user = models.mstuser.objects.get(emailid=email)
            user.status = "Active"
            user.save()

            #save payment detail in paymentdetail model
            models.paymentdetail.objects.create(
                emailid=email,
                paymentdate=datetime.date.today()
            )

            return HttpResponse("Payment Successful & Account Activated")

        except:
            return HttpResponse("Payment Failed")
    

def emailtesting(request):
    from . import emailAPI
    email = "batchphp930@gmail.com"
    password = "Rawat#123"
    res = emailAPI.sendMail(email, password)
    return HttpResponse(res)   



def login(request):
    if(request.method=="GET"):
       return render(request,"login.html",{"msg":""})
    else:
       emailid=request.POST.get("emailid")
       password=request.POST.get("password")
       result=models.mstuser.objects.filter(emailid=emailid,password=password)
       if(len(result)>0):
          #for Fetch role value
          role=result[0].role
          sno=result[0].sno

          #for Create new session
          request.session["role"]=role
          request.session["emailid"]=emailid
          request.session["sno"]=sno

         #for redirect user according to role
          if (role=="admin"):
            return redirect ("/adminhome/")
          elif(role=="client"):
            return redirect("/clienthome/")
          elif(role=="CA"):
            return redirect("/cahome/")    
                
          msg="login Success"
          print("Login success")
       else:
          msg="invalid Email id"
          print("Invalid Email id")
          msg="invalid Password"
          print("Invalid password")
       return render(request,"login.html", {"msg": msg})
    

def userlist(request):
   res=models.mstuser.objects.filter(role="client")
   return render(request,"userlist.html",{"res":res})



#code for forget pwd ----------------------------
def forgotpassword(request):
    if request.method=="GET":
        return render(request,"forgotpassword.html",{"msg":""})
    emailid=request.POST.get("emailid")
    res=models.mstuser.objects.filter(emailid=emailid)
    if len(res)>0:
        otp=random.randint(1000,9999)
        request.session['otp']=otp
        request.session['emailid']=emailid       
        send_mail(
            "Password Reset OTP",
            "Your OTP is "+str(otp),
            settings.EMAIL_HOST_USER,
            [emailid],
            fail_silently=False
        )

        return redirect('/verificationform/')

    else:
        msg="Email not registered"
        return render(request,"forgotpassword.html",{"msg":msg})

def verificationform(request):

    if request.method=="GET":
        return render(request,"verificationform.html",{"msg":""})

    userotp=request.POST.get("otp")
    newpwd=request.POST.get("newpwd")

    otp=request.session.get("otp")
    emailid=request.session.get("emailid")

    if str(otp)==userotp:

        models.mstuser.objects.filter(emailid=emailid).update(password=newpwd)

        msg="Password Reset Successful"
        return redirect('/login/')

    else:
        msg="Invalid OTP"

    return render(request,"verificationform.html",{"msg":msg})