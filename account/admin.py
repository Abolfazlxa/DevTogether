from django.contrib import admin

from .models import DeveloperProfile, Skill , UserProfile



@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = ['user','phone_number','email']




@admin.register(DeveloperProfile)
class DeveloperProfileAdmin(admin.ModelAdmin):
    
    list_display = ['user','title','littel_bio','is_available_for_work']





@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    
    list_display = ['name']



