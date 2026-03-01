from django.shortcuts import render
# from django.shortcuts import render,redirect
from django.contrib import messages
from myapp.models import Law


# Create your views here.
def index(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    if request.method == 'POST':
        first_name = request.POST.get ("first_name")
        last_name = request.POST.get ("last_name")
        phone_number = request.POST.get ("phone_number")
        email_address = request.POST.get ("email_address")
        message = request.POST.get ("message")

        query=Law(
            first_name=first_name,
            last_name=last_name,
            phone_number=phone_number,
            email_address=email_address,
            message=message
        )
        query.save()
    return render(request,'contact.html')
def lawyers(request):
    return render(request,'lawyers.html')
def news(request):
    return render(request,'news.html')
def post(request):
    return render(request,'post.html')
def practices(request):
    return render(request,'practices.html')
def singlepost(request):
    return render(request,'singlepost.html')
