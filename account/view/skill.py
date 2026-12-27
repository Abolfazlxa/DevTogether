from django.shortcuts import redirect,get_object_or_404
from django.contrib import messages
from ..forms import SkillForm,DeleteSkillNameForm
from ..models import Skill,DeveloperProfile,UserProfile


# add skill
def addskill(request):
    if request.user.is_authenticated and request.user.is_staff:
        
        if request.method == 'POST':
            form = SkillForm(request.POST)
            if form.is_valid():
                name = form.cleaned_data['skill_name']
                Skill.objects.create(name=name)
                messages.success(request, 'Skill added successfully')
                return redirect('developer')
    else:
        return redirect('login')

    return redirect('developer')




def delete_skill(request):
    if request.user.is_authenticated and request.user.is_staff:
        if request.method == 'POST':
            form = DeleteSkillNameForm(request.POST)
            if form.is_valid():
                skill_id = form.cleaned_data['delete_skill_id']
                skill = get_object_or_404(Skill,id=skill_id)
                skill.delete()
                messages.success(request, 'Skill deleted successfully')
                return redirect('developer')
    else:
        return redirect('login')
    return redirect('developer')

