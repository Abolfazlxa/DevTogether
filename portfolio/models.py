from django.db import models
import jdatetime
from django.urls import reverse


def get_shamsi_time():
    return jdatetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")

from account.models import DeveloperProfile,Skill


class Portfolio(models.Model):
    title = models.CharField(max_length=150)
    developer = models.ManyToManyField(DeveloperProfile, blank=True, related_name='portfolio')
    description = models.TextField()
    image = models.ImageField(upload_to='portfolio/', blank=True)
    tech = models.ManyToManyField(Skill, blank=True)
    created_at = models.CharField(max_length=255,default=get_shamsi_time)
    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('project', args=[self.pk])










    