from django.shortcuts import render, HttpResponse
from datetime import datetime
from mysite.models import Contact
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request, 'index.html')

    # return HttpResponse("this is homepage")

def about(request):
    return render(request, 'about us.html')
    


def services(request):
    return render(request, 'services.html')
    

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        complaint = request.POST.get('complaint')
        contact = Contact(name=name, email=email, complaint=complaint, date=datetime.today())
        contact.save()
        messages.success(request, "Your message has been sent")
    return render(request, 'contact us.html')



    


