from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

from new_app.forms import LoginRegister, UserForm


# Create your views here.
# login view
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('uname')
        password = request.POST.get('pass')
        # print(password)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            if user.is_staff:
                return redirect('admin_base')
            if user.is_user:
                return redirect('user_base')
        else:
            print('Invalid username or password')
    return render(request, 'login.html')

# dashboard
def dashboard(request):
    return render(request, 'dashboard.html')

# company form
def registration_form(request):
    form1 = LoginRegister()
    form2 = UserForm()
    if request.method == "POST":
        form3 = LoginRegister(request.POST)
        form4 = UserForm(request.POST,request.FILES)
        if form3.is_valid() and form4.is_valid():
            data1 = form3.save(commit = False)
            data1.is_user = True
            data1.save()

            data2 = form4.save(commit=False)
            data2.user = data1
            data2.save()
            return redirect('login_view')
    return render(request,'registration_form.html',{'form1':form1,'form2':form2})

# logout
def logout_view(request):
    logout(request)
    return redirect('login_view')
