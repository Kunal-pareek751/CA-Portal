from django.shortcuts import render,redirect
from django.contrib.auth import logout
from clientapp.models import document
from django.core.files.storage import FileSystemStorage
from adminapp.models import trnassign
from majorpro.models import mstuser



def sessioncheckcaapp_middleware(get_response):
 def middleware(request):
    if request.path=='/cahome/' or request.path=='/cahome/viewtask/': 
      if "emailid" not in request.session:  
            response=redirect('/login/')
      else:
            response=get_response(request)
    else:
        response=get_response(request)
    return response
 return middleware 


# Create your views here.
def cahome(request):
    #For fetch session data
    role=request.session.get("role")
    emailid=request.session.get("emailid")
    #-----------
    return render (request,"cahome.html",{"role":role,"emailid":emailid})

def logout2(request):
    logout(request)
    return redirect("http://localhost:8000/")


def viewtask(request):
    if(request.method=="GET"):
        caid=request.session.get("sno")
        
        s = f"""select a.docid, b.serviceid, b.clientemail, 
              b.assigndate, a.docfile
       from clientapp_document as a
       inner join adminapp_trnassign as b on a.docid = b.docid_id
       where b.sendstatus = 0 and a.workstatus='assigned' and b.caid_id = {caid}"""
        print(s)
        res=document.objects.raw(s)
        print(type(res))
        print(res)
        return render(request,"viewtask.html",{"res": res})
    else:
        #for File uploading
        solutionfile = request.FILES.get("solutionfile")
        fs=FileSystemStorage()
        solutionfile = fs.save(solutionfile.name, solutionfile)
        
        docid=request.POST.get("docid")
        res=trnassign.objects.filter(docid_id=docid).update(solutionfile=solutionfile)
        return redirect("/cahome/")
    


def updateprofile(request):
    if(request.method=="GET"):
        #To Get emailid From Session
        emailid=request.session.get("emailid")
        res=mstuser.objects.filter(emailid=emailid)
        return render(request,"updateprofile.html",{"res":res})
    else:
        name=request.POST.get("name")
        mobile=request.POST.get("mobile")
        address=request.POST.get("address")
        emailid=request.POST.get("emailid")
        password=request.POST.get("password")
        res=mstuser.objects.filter(emailid=emailid).update(name=name,mobile=mobile,address=address,password=password)

        return render(request,"cahome.html",{"res":""})