from django.http import HttpResponse

def Home(request):
    return HttpResponse("<h1>Home Page</h1>")

def Services(request):
    return HttpResponse("<h1>Services Page</h1>")

def About(request):
    return HttpResponse("<h1>About Us</h1>")

def Contact(request):
    return HttpResponse("<h1>Contact Us</h1>")