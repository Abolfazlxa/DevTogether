from django import forms

from .models import DeveloperProfile,Skill
import re


# ------- register and login 
class RegisterForm(forms.Form):
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50)
    username = forms.CharField(max_length=20)
    phone = forms.CharField(max_length=11)
    email = forms.EmailField()
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

class LoginForm(forms.Form):
    username = forms.CharField(max_length=20)
    password = forms.CharField(widget=forms.PasswordInput)


# ------


# ------- developer profile 

class SkillForm(forms.Form):
    skill_name = forms.CharField(max_length=150)

class DeleteSkillNameForm(forms.Form):
    delete_skill_id = forms.IntegerField()




class DeleteProjectForm(forms.Form):
    project_id = forms.IntegerField()

class AddProjectForm(forms.Form):
    title = forms.CharField(max_length=150)
    description = forms.CharField(widget=forms.Textarea)
    image = forms.ImageField()
    developers = forms.ModelMultipleChoiceField(queryset=DeveloperProfile.objects.all())
    tech = forms.ModelMultipleChoiceField(queryset=Skill.objects.all())




# -------









class UpdateProfileForm(forms.ModelForm):

    skills = forms.ModelMultipleChoiceField(
        queryset=Skill.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = DeveloperProfile
        fields = [
            'avatar',
            'is_available_for_work',
            'developer_name_en',
            'developer_name_fa',
            'slug',
            'title',
            'bio',
            'littel_bio',
            'skills',
            'github',
            'telegram',
            'discord',
        ]




# -------

# class SetProfileForm(forms.ModelForm):
#     phone = forms.CharField(max_length=11, required=False)
#     full_name = forms.CharField(max_length=255, required=False)
#     email = forms.EmailField(max_length=255, required=False)

#     def clean_phone(self):
#         phone = self.cleaned_data.get('phone')
#         phone = re.sub(r'\D', '', phone)
#         if len(phone) != 11:
#             raise forms.ValidationError('phone number must be 11 digits')
#         if not phone.startswith('09'):
#             raise forms.ValidationError('phone number must start with 09')
#         return phone

#     def clean_fullname(self):
#         full_name = self.cleaned_data.get('full_name')
#         return ' '.join(full_name.split())











