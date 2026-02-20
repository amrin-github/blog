from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from new_app.forms import UserForm, LoginRegister, BlogForm
from new_app.models import User, BlogPost


@login_required(login_url='login_view')
def user_base(request):
    return render(request, 'user/user_base.html')

# profile
@login_required(login_url='login_view')
def user_profile(request):
    user_data = request.user
    profile = User.objects.get(user=user_data)
    return render(request,'user/profile.html',{'profile':profile})

# edit the profile
@login_required(login_url='login_view')
def edit_profile(request,id):
    profile = User.objects.get(id=id)
    form = UserForm(instance=profile)
    if request.method == "POST":
        form = UserForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('user_profile')
    return render(request,'user/edit_profile.html',{'form':form})

@login_required(login_url='login_view')
def blog_post(request):
    user_profile = User.objects.get(user=request.user)
    if request.method == "POST":
        form = BlogForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = user_profile
            data.save()
            return redirect('list_post')
    else:
        form = BlogForm()

    return render(request, 'user/blog_posting.html', {'form': form})

@login_required(login_url='login_view')
def list_post(request):
        user_data = request.user
        name = User.objects.get(user=user_data)
        post = BlogPost.objects.filter(user=name)
        return render(request, 'user/list_post.html', {'post':post})

@login_required(login_url='login_view')
def edit_blog(request,id):
    data = BlogPost.objects.get(id=id)
    form = BlogForm(instance=data)
    if request.method == "POST":
        form = BlogForm(request.POST, instance=data)
        if form.is_valid():
            form.save()
            return redirect('list_post')
    return render(request,'user/edit_blog.html',{'form':form})

# delete jobs
@login_required(login_url='login_view')
def delete_blog(request,id):
    data = BlogPost.objects.get(id=id)
    data.delete()
    return redirect('list_post')

@login_required(login_url='login_view')
def view_all(request):
    post = BlogPost.objects.all().order_by('-date_posted')
    return render(request,'user/view_all.html',{'post':post})