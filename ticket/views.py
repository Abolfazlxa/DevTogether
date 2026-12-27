from django.shortcuts import render,redirect , get_object_or_404
from django.views import View
from django.contrib import messages

from .forms import CreateTicketForm
from .models import Ticket, ChatTicket, Priority, Status

class CreateTicketView(View):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().dispatch(request,*args, **kwargs)
    
    def post(self, request):
        form = CreateTicketForm(request.POST)
        if form.is_valid():
            category = form.cleaned_data['category']
            title = form.cleaned_data['title']
            priority = form.cleaned_data['priority']
            message = form.cleaned_data['message']
            ticket = Ticket.objects.create(title=title, category=category, body=message, by_user=request.user, status=Status.objects.get(id=1), priority=Priority.objects.get(name=priority))
            ChatTicket.objects.create(ticket=ticket, user=request.user,body=message)
            messages.success(request, 'Ticket created successfully')
            return redirect('panel')
        else:
            
            messages.error(request,form.errors)
            return redirect('panel')
  



class UserViewTicketView(View):
    def get(self, request,pk):
        if Ticket.objects.get(pk=pk).by_user != request.user:
            messages.error(request,'You are not allowed to view this ticket')
            return redirect('panel')
        ticket = get_object_or_404(Ticket,pk=pk)
        
        message = ChatTicket.objects.filter(ticket=ticket)
        
        return render(request,'ticket.html',{'ticket':ticket , 'message':message})





class AdminViewTicketView(View):
    def dispatch(self, request, *args, **kwargs):
            if not request.user.is_authenticated or not request.user.is_staff:
                return redirect('login')
            return super().dispatch(request,*args, **kwargs)
    
    def get(self, request,pk):
                
            ticket = get_object_or_404(Ticket,pk=pk)
            message = ChatTicket.objects.filter(ticket=ticket)
            return render(request,'admin_ticket.html',{'ticket':ticket , 'message':message})

    def post(self, request, pk):
        ticket = get_object_or_404(Ticket, pk=pk)
        if request.POST.get('status') == 'closed':
            ticket.status = get_object_or_404(Status, name='بسته')
            ticket.save(update_fields=['status'])
        return redirect(request.path)

# Create your views here.
