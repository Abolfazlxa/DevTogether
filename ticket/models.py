from django.db import models
from django.contrib.auth.models import User

import jdatetime



def get_shamsi_time():
    return jdatetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")



class Status(models.Model):
    name = models.CharField(max_length=220)
    def __str__(self):
        return self.name


class Priority(models.Model):
    name = models.CharField(max_length=220)
    def __str__(self):
        return self.name

class Ticket(models.Model):
    title = models.CharField(max_length=220)
    category = models.CharField(max_length=220)
    by_user = models.ForeignKey(User,on_delete=models.CASCADE)
    priority = models.ForeignKey(Priority, on_delete=models.CASCADE)
    body = models.TextField()
    status = models.ForeignKey(Status, on_delete=models.CASCADE,related_name='ticket',default=1)

    created_at = models.CharField(max_length=220, default=get_shamsi_time)
    def __str__(self):
        return self.title


class ChatTicket(models.Model):
    role_choices = [('user', 'User'), ('admin', 'Admin')]

    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE,related_name='chatticket')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=220, choices=role_choices, default='user')
    body = models.TextField()
    created_at = models.CharField(max_length=220, default=get_shamsi_time)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return self.ticket.title


