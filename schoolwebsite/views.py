from django.shortcuts import render,  get_object_or_404
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login
from .models import ErpLogin , Attendance
from django.contrib.auth.decorators import login_required
from datetime import date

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
         # COMMON USER (teacher/student)
        elif 'userid' in request.POST:
            post = request.POST.get('post')
            userid = request.POST.get('userid')
            password = request.POST.get('password')

            userInfo = ErpLogin.objects.filter(userid=userid, password=password, post = post).first()

            if userInfo:
                if userInfo.post == "teacher":
                    return render(request, 'withlogin/teacherlogin.html', {
                        'userInfo': userInfo
                    })
                elif userInfo.post == "student":
                    return render(request, 'withlogin/studentlogin.html', {
                        'userInfo': userInfo
                    })
                else:
                    return render(request, "withoutlogin/erp.html", {
                        "invalieduser": "User role not recognized."
                    })
            else:
                return render(request, "withoutlogin/erp.html", {
                    "invalieduser": "Wrong user ID or password!"
                })

    return render(request, 'withoutlogin/erp.html')  # Render the login template



def logoutuser(request):
    return render(request, "withoutlogin/erp.html")


@login_required(login_url="erplogin/")
def adminlogin(request):
    if request.method == 'POST':
        userid = request.POST.get('userid')
        password = request.POST.get('password')
        name = request.POST.get('name')
        post = request.POST.get('post')
        designation = request.POST.get('designation') if post == 'teacher' else None
        class_Name = request.POST.get('class')
        image = request.FILES.get('image')

        new_user = ErpLogin(
            userid=userid,
            password=password,
            name=name,
            post=post,
            designation=designation,
            class_Name=class_Name,
            image=image
        )
        new_user.save()
        return redirect('/')  # Change to your desired redirect page

    return render(request, 'withlogin/adminlogin.html')

def mark_attendance(request):
    class_Name = request.GET.get('class_name')
    selected_date = request.GET.get('date') or request.POST.get('date')

    # Default to today if no date is selected
    if selected_date:
        selected_date = date.fromisoformat(selected_date)
    else:
        selected_date = date.today()

    # Get only students for the selected class
    students = ErpLogin.objects.filter(class_Name=class_Name, post='student') if class_Name else []

    if request.method == 'POST':
        for student in students:
            is_present = request.POST.get(f'present_{student.userid}') == 'on'
            Attendance.objects.update_or_create(
                student=student,
                date=selected_date,
                defaults={'is_present': is_present}
            )
        return redirect('attendance')  # You can redirect to a success page or back to the form

    return render(request, 'withlogin/attendance.html', {
        'students': students,
        'class_Name': class_Name,
        'selected_date': selected_date
    })


def attendance_view(request):
    return render(request, 'withlogin/attendance.html')


def student_attendance_view(request, student_userid):
    student = get_object_or_404(ErpLogin, userid=student_userid)
    attendance_records = Attendance.objects.filter(student=student).order_by('-date')
    
    return render(request, 'withlogin/student_attendance.html', {
        'student': student,
        'attendance_records': attendance_records
    })