from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


import jdatetime



def get_shamsi_time():
    return jdatetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=11, blank=True)
    email = models.CharField(max_length=255, blank=True)
    created_at = models.CharField(max_length=255 , default=get_shamsi_time)

    



class Skill(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class DeveloperProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    developer_name_en = models.CharField(max_length=150)
    developer_name_fa = models.CharField(max_length=150)
    slug = models.SlugField(blank=True)
    bio = models.TextField()
    title = models.CharField(max_length=40)
    littel_bio = models.CharField(max_length=200)
    skills = models.ManyToManyField(Skill,blank=True,related_name='developers')
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    github = models.CharField(blank=True)
    discord = models.CharField(max_length=100,blank=True)
    telegram = models.CharField(max_length=100,blank=True)
    is_available_for_work = models.BooleanField(default=True)
    def __str__(self):
        self.slug_def()
        return self.user.username
    
    def save(self, *args, **kwargs):
        self.slug_def()
        super().save(*args, **kwargs)

    def slug_def(self):
        if not self.slug:
            self.slug = slugify(self.developer_name_en)
        return self.slug






    
    


