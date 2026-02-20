from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required(login_url='login_view')
def admin_base(request):
    return render(request, 'admin/admin_base.html')