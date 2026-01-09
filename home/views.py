from django.shortcuts import render, HttpResponse
# from home.models import Contact
from datetime import datetime

# Create your views here.

def index(request):
    context = {
        'variable':"Oh my Gwad!!!",
        'ask': "How are you doing? :)"
    }
    return render(request, 'index.html',context)
    # return HttpResponse("This is homepage")

def about(request):
    return render(request, 'about.html')
    # return HttpResponse("This is about")

def services(request):
    return render(request, 'services.html')
    # return HttpResponse("This is services")

def contacts(request):
    # if request.method == "POST":
    #     email = request.POST.get('email')
    #     password = request.POST.get('password')
    #     contact = Contact(email=email, password = password, date= datetime.today())
    #     contact.save()
    return render(request, 'contacts.html')
    # return HttpResponse("This is contacts")


