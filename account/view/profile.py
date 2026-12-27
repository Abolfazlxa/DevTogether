from django.shortcuts import redirect,get_object_or_404
from django.contrib import messages

from ..forms import UpdateProfileForm
from ..models import DeveloperProfile




def updateprofile(request):
    if request.user.is_authenticated and request.user.is_staff:
        dev = get_object_or_404(DeveloperProfile, user=request.user)

        if request.method == 'POST':
            form = UpdateProfileForm(request.POST,request.FILES,instance=dev)
            if form.is_valid():
                form.save()
                
                return redirect('developer')
            messages.warning(request, 'Something went wrong')
            print(form.errors)
            return redirect('developer')
        else:
            return redirect('developer')
    else:
        return redirect('login')




