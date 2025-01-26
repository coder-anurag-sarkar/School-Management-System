from django.shortcuts import render
from django.shortcuts import redirect
from .modelsobject import authenticate_erp_user  # Import the custom function
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .models import ErpLogin
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):   
    return render(request, "withoutlogin/index.html")

def Home(request):
    return render(request, "withoutlogin/index.html")

def contact(request):
    return render(request, "withoutlogin/contact.html")

def FeeStructure(request):
    return render(request, "withoutlogin/fees strucure.html")
def loggeduser(request):
    if request.user.is_anonymous:
        return redirect("/erplogin")
    return render(request, "logged.html")

def studenterp(request):
    
    if request.method == 'POST':

        if 'adminname' in request.POST:
            adminname = request.POST.get('adminname')
            adminpassword = request.POST.get('adminpassword')

            user = authenticate(username= adminname, password= adminpassword)
            if user is not None:
                login(request, user)
                return render(request, "withlogin/adminlogin.html")
            else:
                context = {
                    "invaliedadmin" : "wrong userid and password!"
                }
                return render(request, "withoutlogin/erp.html", context)
        elif 'userid' in request.POST:
            if request.method == 'POST':
                userid = request.POST.get('userid')
                password = request.POST.get('password')

                user = authenticate_erp_user(userid, password)
                if user:
                    userget = ErpLogin.objects.get(userid= userid, password=password)
                    context={
                        'userid': userget.userid,
                        'password': userget.password,
                        'image' : userget.image
                    }
                    return render(request, 'withlogin/userlogin.html', context)
                else:
                    context = {
                        "invalieduser" : "wrong userid and password!"
                    }
                    return render(request, 'withoutlogin/erp.html', context)  # Render the login template
    return render(request, 'withoutlogin/erp.html')  # Render the login template

def logoutuser(request):
    return render(request, "withoutlogin/erp.html")


@login_required(login_url="erplogin/")
def adminlogin(request):
    if request.method == "POST":
        form = ErpLoginForm(request.POST, request.FILES)  # Pass POST data and FILES to the form
        if form.is_valid():  # Validate the form
            form.save()  # Save the valid data to the database
            return render(request, "withlogin/adminlogin.html", {
                "form": form, 
                "message": "Admin login details saved successfully!"
            })
        else:
            return render(request, "withlogin/adminlogin.html", {
                "form": form, 
                "error": "There were errors in your submission. Please try again."
            })
    else:
        form = ErpLoginForm()  # Render an empty form for GET requests
    
    return render(request, "withlogin/adminlogin.html", {"form": form})

from .forms import ErpLoginForm
def upload_image(request):
    if request.method == 'POST':
        form = ErpLoginForm(request.POST, request.FILES)  # Handle user input and files
        if form.is_valid():
            form.save()  # Save the valid form data to the database
    else:
        form = ErpLoginForm()  # Render an empty form for GET requests
    return render(request, 'upload.html', {'form': form})