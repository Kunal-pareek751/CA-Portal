from django.shortcuts import render,redirect
from django.contrib.auth import logout
from django.core.files.storage import FileSystemStorage
import datetime
from . import models

#For file download .......................................
from django.http import FileResponse
from django.conf import settings
import os
import mimetypes
from adminapp.models import trnassign
#ends here..................................................


def sessioncheckclientapp_middleware(get_response):
 def middleware(request):
    if request.path=='/clienthome/' or request.path=='/clienthome/adddocument/' or request.path=='/clienthome/viewsolution0/': 
      if "emailid" not in request.session:  
            response=redirect('/login/')
      else:
            response=get_response(request)
    else:
        response=get_response(request)
    return response
 return middleware 



# Create your views here.
def clienthome(request):
    return render(request,"clienthome.html")

def adddocument(request):
    if(request.method=="GET"):
        return render(request,"adddocument.html",{"msg":""})
    else:
        serviceid=request.POST.get("serviceid")
        assesmentyear=request.POST.get("assesmentyear")
        #for file uploading .................................
        myfile=request.FILES["myfile"]
        fs=FileSystemStorage()
        docfile=fs.save(myfile.name,myfile)  
        #....................................................
        emailid=request.session.get("emailid")
        sno=request.session.get("sno")

        #for get current date time value
        x=datetime.datetime.now()
        submitdate=x.strftime("%Y-%m-%d")  
        print("date -",submitdate)     

        # for Check duplicate document entry...
        if models.document.objects.filter(serviceid=serviceid,submitdate=submitdate).exists():
            return render(request,"adddocument.html",{"msg":"Recored Already Exists"})
       
        res=models.document(serviceid=serviceid,docfile=docfile,emailid=emailid,
                            submitdate=submitdate,paymentstatus=0,
                             workstatus="pending",mstuser_id=sno)
        res.save()
        return render(request,"adddocument.html",
                      {"msg":"Document Submitted Successfully"})

def logout2(request):
    logout(request)
    return redirect("http://localhost:8000/")

# def viewsolution0(request):
#     if(request.method=="GET"):
#      s="""select b.trno,a.docid,b.serviceid,b.clientemail,b.assigndate,
#      a.docfile,b.solutionfile,b.caid_id as caid
#      from clientapp_document as a
#      inner join adminapp_trnassign as b on a.docid=b.docid_id
#      where b.sendstatus=1 and b.solutionfile is not null"""
#      res=models.document.objects.raw(s)
#      print(type(res))
#      print(res)
#      return render(request,"viewsolution0.html",{"res":res})
    


def viewsolution0(request):
    if request.method == "GET":
        emailid = request.session.get("emailid")
        print(emailid)

        s = """
        SELECT b.trno, a.docid, b.serviceid, b.clientemail, b.assigndate,
               a.docfile, b.solutionfile, b.caid_id as caid
        FROM clientapp_document AS a
        INNER JOIN adminapp_trnassign AS b ON a.docid = b.docid_id
        WHERE b.sendstatus = 1 
          AND b.solutionfile IS NOT NULL 
          AND a.emailid = %s
        """
        res = models.document.objects.raw(s, [emailid])

        return render(request, "viewsolution0.html", {"res": res})



#process for file download
def downloadfile(request, trno):
    try:
        obj = trnassign.objects.get(trno=trno)
    except trnassign.DoesNotExist:
        return render(request, "viewsolution0.html", {"msg": "Record not found."})

    file_relative_path = obj.solutionfile
    if not file_relative_path:
        return render(request, "viewsolution0.html", {"msg": "No solution file available."})

    file_path = os.path.join(settings.MEDIA_ROOT, file_relative_path)

    if not os.path.exists(file_path):
        return render(request, "viewsolution0.html", {"msg": "File not found on server."})

    content_type, _ = mimetypes.guess_type(file_path)
    if not content_type:
        content_type = 'application/octet-stream'

    response = FileResponse(open(file_path, 'rb'), content_type=content_type)
    response['Content-Disposition'] = f'attachment; filename="{os.path.basename(file_path)}"'

    return response   