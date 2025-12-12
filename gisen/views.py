import random
from django.shortcuts import render,redirect
from django.contrib.auth.models import User

from .twilio_utils import send_sms
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Destination

# Create your views here.

def home(request):
    
    dests = Destination.objects.all()
    
   
    return render(request, "gisen/index.html", {"dests":dests })


def btn1(request):
    return render(request, "gisen/buttons.html")

def dropid(request):
    return render(request, "gisen/dropdowns.html")

def typog(request):
    return render(request, "gisen/typography.html")



def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        phone = request.POST.get("phone") 

        # Check if username exists
        if User.objects.filter(username=username).exists():
            return render(request, "gisen/register.html", {"error": "Username already taken!"})

        # Check if email exists
        if User.objects.filter(email=email).exists():
            return render(request, "gisen/register.html", {"error": "Email already in use!"})

        # Create user

        # user = User.objects.create_user(
        #     username=username,
        #     email=email,
        #     password=password
        # )

        # Create inactive user
        user = User.objects.create_user(username=username, email=email, password=password)
        user.is_active = False  # <-- user inactive until OTP verified
        user.save()

        # Generate OTP
        otp = random.randint(100000, 999999)

        # Save OTP in session
        request.session["otp"] = otp
        request.session["user_id"] = user.id
        request.session["phone"] = phone

        # Send SMS OTP
        send_sms(phone, f"Your verification code is {otp}")

        return redirect("verify_otp")

        # messages.success(request, "Registration successful! Please log in.")
        # return redirect("loginn")  # change to your login URL name

    return render(request, "gisen/register.html")

def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        session_otp = str(request.session.get("otp"))
        user_id = request.session.get("user_id")

        if entered_otp == session_otp:
            user = User.objects.get(id=user_id)
            user.is_active = True   # Activate user
            user.save()

            # Clear session
            del request.session["otp"]
            del request.session["user_id"]

            return redirect("loginn")

        return render(request, "gisen/verify_otp.html", {"error": "Invalid OTP"})
    
    return render(request, "gisen/verify_otp.html")


# LOGIN VIEW  ---------------------------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)# <-- SESSION CREATED

            # (Optional) custom session value
            request.session["username"] = username

            return redirect("home")
        else:
            return render(request, "gisen/login.html", {"error": "Invalid username or password!"})

    return render(request, "gisen/login.html")


# PROFILE VIEW (requires login) ---------------------
@login_required
def profile(request):
    return render(request, "gisen/profile.html")


# LOGOUT VIEW ---------------------------------------
def logout_view(request):
    logout(request)# <-- SESSION DESTROYED
    messages.success(request, "You have been logged out!")
    return redirect("loginn")


# PASSWORD RESET (simple version) -------------------
def password_reset_view(request):
    if request.method == "POST":
        email = request.POST.get("email")

        if User.objects.filter(email=email).exists():
            return render(request, "gisen/password_reset.html", {
                "message": "A reset link has been sent to your email!"
            })
        else:
            return render(request, "gisen/password_reset.html", {
                "message": "No account found with that email."
            })

    return render(request, "gisen/password_reset.html")

def mdi(request):
    return render(request, "gisen/mdi.html")

def docum(request):
    return render(request, "gisen/documentation.html")

def chartjs(request):
    return render(request, "gisen/chartjs.html")

def basict(request):
    return render(request, "gisen/basic-table.html")

def basicel(request):
    return render(request, "gisen/basic_elements.html")
