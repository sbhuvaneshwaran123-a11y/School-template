from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse,JsonResponse
from .models import Mobisignin,Teammets


# Create your views here.

def Index(request):
    return HttpResponse("Hello, Django")

def Home(request):
    return render(request, "index.html")

def About(request):
    return render(request, "about.html")

def Service(request):
    return render(request, "service.html")

def Contact(request):
    return render(request, "contact.html")

def Signin(request):
    if request.method == "POST":
        uname = request.POST.get('uname')
        uemail = request.POST.get('uemail')
        upassword = request.POST.get('upassword')
        print(uname,uemail,upassword)
        Mobisignin.objects.create(
            uname = uname,
            uemail = uemail,
            upassword = upassword
        )

        return redirect('home')
    
    return render(request, 'formparts/signform.html')

def Getsignin(request):
    siginData = Mobisignin.objects.all()
    print(siginData)
    return render(request, 'formparts/signform.html',{
        'usersiginDatas' : siginData
    })
    
def Siginupdate(request, id):
    siginupdatedata = get_object_or_404(Mobisignin, id=id)

    if request.method == 'POST':
        siginupdatedata.uname = request.POST.get('uname')
        siginupdatedata.uemail = request.POST.get('uemail')
        siginupdatedata.upassword = request.POST.get('upassword')
        siginupdatedata.save()

        return redirect('gsdata')

    return render(request, 'formparts/siginupdate.html', {
        'updata': siginupdatedata
    })
    
def Sigindelete(request,id):
    sigindelete = get_object_or_404(Mobisignin,id=id)
    sigindelete.delete()
    return redirect('gsdata')

def Teammets(request):
    if request.method =="POST":
        uname =  request.POST.get('uname')
        uemail = request.POST.get('uemail')
        upassword =  request.POST.get('upassword')
        uprofile =  request.FILES.get('uprofile')
        
        Teammets.objects.create(
            uname = uname,
            uemail = uemail,
            upassword = upassword,
            uprofile = uprofile
        )
        return redirect('teamprofile')
    return render(request, 'formparts/teammets.html')

def Teamprofile(request):
    Profiles = Teammets.objects.all();
    print(Profiles)
    return render(request,'formparts/teamprofile.html',{'Teamprofile' : Profiles})

   
