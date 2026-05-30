from django.shortcuts import render,redirect
from django.contrib.auth import logout
from majorpro.models import mstuser
from clientapp.models import document
import datetime
from . import models



#For file download .......................................
from django.http import FileResponse
from django.conf import settings
import os
from adminapp.models import trnassign
#ends here..................................................

def sessioncheckadmin_middleware(get_response):
 def middleware(request):
    if request.path=='/adminhome/' or request.path=='/adminhome/userlist/' or request.path=='/adminhome/login/' or request.path=='/adminhome/viewsolution/' or request.path=='/adminhome/addca/' or request.path=='/adminhome/calist/' or request.path=='/adminhome/newdocument/' or request.path=='/adminhome/sendfile/' or request.path=='/adminhome/taskassign/': 
      if "emailid" not in request.session:  
            response=redirect('/login/')
      else:
            response=get_response(request)
    else:
        response=get_response(request)
    return response
 return middleware 

# Create your views here.
def adminhome(request):
    #For fetch session data
    role=request.session.get("role")
    emailid=request.session.get("emailid")
    #-----------
    return render (request,"adminhome.html",{"role":role,"emailid":emailid})

def logout1(request):
    logout(request)
    return redirect("http://127.0.0.1:8000/")


def userlist(request):
   res=mstuser.objects.filter(role="client")
   return render(request,"userlist.html",{"res":res})


def updatestatus(request):
    #for fetch Query String Data
    sno=request.GET.get("sno")
    print(sno)
    res=mstuser.objects.filter(sno=sno).update(status="Active")
    return redirect("/adminhome/userlist/")




def deleteuser(request):
    #for fetch Query String Data
    sno=request.GET.get("sno")
    print(sno)
    res=mstuser.objects.get(sno=sno)
    res.delete()
    return redirect("/adminhome/userlist/")

def newdocumentlist(request):
    res=document.objects.filter(workstatus="pending",paymentstatus=0)
    return render(request,"newdocumentlist.html",{"res":res})


def addca(request):
    if(request.method=="GET"):
     return render(request,"addca.html",{"msg":""})
    else:
       name=request.POST.get("name")
       mobile=request.POST.get("mobile")
       qualification=request.POST.get("qualification")
       experience=request.POST.get("experience")
       address=request.POST.get("address")
       emailid=request.POST.get("emailid")
       password=request.POST.get("password")
       role="CA"
       status="Active"
     
     #for get current date and time
       x=datetime.datetime.now()
       info=x.strftime("%y/%m/%d,%H:%M:%S,%p")

       res=mstuser(name=name,mobile=mobile,address=address,emailid=emailid,password=password,role=role,qualification=qualification,experience=experience,status=status,info=info)
       res.save()#insert record in a table
       return render(request,"addca.html",{"msg":"Profile Created Suessfully"})
    


def calist(request):
   res=mstuser.objects.filter(role="CA")
   return render(request,"calist.html",{"res":res})



def updatecastatus(request):
    #for fetch Query String Data
    sno=request.GET.get("sno")
    print(sno)
    res=mstuser.objects.filter(sno=sno).update(status="Active")
    return redirect("/adminhome/calist/")




def deleteca(request):
    #for fetch Query String Data
    sno=request.GET.get("sno")
    print(sno)
    res=mstuser.objects.get(sno=sno)
    res.delete()
    return redirect("/adminhome/calist/")


#Task assign to ca for tax solution
def takassign(request):
    if(request.method=="GET"):
    #for fetch Query String Data
     docid=request.GET.get("docid")
     res=document.objects.filter(docid=docid,workstatus="pending")

     #fetch CA List dynamically
     calist= mstuser.objects.filter(role="CA",status="Active")

     return render(request,"taskassign.html",{"res":res,"calist":calist})
    else:
       #For save record
       serviceid=request.POST.get("serviceid")
       docid=request.POST.get("docid")
       caid=request.POST.get("caid")
       clientemail=request.POST.get("emailid")

       x=datetime.datetime.now()
       assigndate=x.strftime("%Y-%m-%d")
       senddate=x.strftime("%Y-%m-%d")

       res=models.trnassign(serviceid=serviceid,docid_id=docid,caid_id=caid,clientemail=clientemail,assigndate=assigndate,solutionfile="",sendstatus=0,senddate=senddate)
       res.save()
       #update status as assigned to ca in table.....
       #document ma workstatus=assigned by docid
       obj=models.document.objects.filter(docid=docid).update(workstatus='assigned')
       return redirect ("/adminhome/")
    
    

def viewsolution(request):
    if(request.method=="GET"):
     s="""select a.docid,b.serviceid,b.clientemail,b.assigndate,a.docfile,b.solutionfile,b.caid_id as caid
     from clientapp_document as a
     inner join adminapp_trnassign as b on a.docid=b.docid_id
     where b.sendstatus=0 and b.solutionfile is not null"""
     res=document.objects.raw(s)
     print(type(res))
     print(res)
     return render(request,"viewsolution.html",{"res":res})
    else:
     pass  


def sendfile(request):
   if(request.method=="GET"):
     docid=request.GET.get("docid")
     s="""select a.docid,b.serviceid,b.clientemail,b.assigndate,a.docfile,b.solutionfile,b.caid_id as caid
     from clientapp_document as a
     inner join adminapp_trnassign as b on a.docid=b.docid_id
     where b.sendstatus=0 and b.solutionfile is not null and a.docid=docid"""
     res=document.objects.raw(s)
     print(type(res))
     print(res)
     return render(request,"sendfile.html",{"res":res})
   else:
     x=datetime.datetime.now()
     senddate=x.strftime("%Y-%m-%d") 
     docid=request.POST.get("docid")
     print("doc id-",docid)   
     res=models.trnassign.objects.filter(docid_id=docid).update(sendstatus=1,senddate=senddate)
     return redirect("/adminhome/")
   


#process for file download
def downloadfile(request, docid):
    obj = document.objects.get(docid=docid)

    # assignfile is string when using raw()
    file_relative_path = obj.docfile # string value

    file_path = os.path.join(settings.MEDIA_ROOT, file_relative_path)

    response = FileResponse(open(file_path, 'rb'))
    response['Content-Type'] = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
    response['Content-Disposition'] = f'attachment; filename="{os.path.basename(file_path)}"'

    return response   