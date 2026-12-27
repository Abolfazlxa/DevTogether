from django.shortcuts import redirect , get_object_or_404
from django.contrib import messages

from portfolio.models import Portfolio

from ..forms import DeleteProjectForm , AddProjectForm




def add_project(request):
    if request.user.is_authenticated and request.user.is_staff:
        if request.method == 'POST':
            form = AddProjectForm(request.POST,request.FILES)
            if form.is_valid():
                title = form.cleaned_data['title']
                description = form.cleaned_data['description']
                image = form.cleaned_data.get('image')
                developers = form.cleaned_data['developers']
                tech = form.cleaned_data['tech']
                project = Portfolio.objects.create(title=title, description=description,image=image)
                project.developer.set(developers)
                project.tech.set(tech)
                project.save()
                messages.success(request,'Project added successfully')
                print("added")
                return redirect('developer')
            print(form.errors)
    
            return redirect('developer')

        else:
            return redirect('developer')
    else:
        return redirect('login')






def delete_project(request):
    if request.user.is_authenticated and request.user.is_staff:
        if request.method == 'POST':
            form = DeleteProjectForm(request.POST)
            if form.is_valid():
                project_id = form.cleaned_data['project_id']
                project = get_object_or_404(Portfolio, id=project_id)
                project.delete()
                messages.success(request,'Project deleted successfully')
                return redirect('developer')   
            return redirect('developer')

        else:
            return redirect('developer')
    else:
        return redirect('login')



