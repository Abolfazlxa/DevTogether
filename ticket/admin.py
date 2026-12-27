from django.contrib import admin

from .models import Status, Ticket, ChatTicket, Priority


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Priority)
class PriorityAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['title', 'by_user', 'body', 'status', 'created_at']


@admin.register(ChatTicket)
class ChatTicketAdmin(admin.ModelAdmin):
    list_display = ['body', 'ticket', 'user']


# Register your models here.
