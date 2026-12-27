from django.shortcuts import render , get_object_or_404
from django.views import View


from .models import Portfolio
from account.models import DeveloperProfile

class PortfolioView(View):
    def get(self, request,slug):
        dev = DeveloperProfile.objects.get(slug=slug)
        projects = Portfolio.objects.filter(developer=dev)
        other_devs = DeveloperProfile.objects.exclude(slug=slug)
        return render(request, 'portfolio.html', {'dev': dev,'projects':projects,'others':other_devs})



class ProjectView(View):
    def get(self, request,pk):
       project = get_object_or_404(Portfolio,pk=pk)
       other = Portfolio.objects.exclude(pk=pk)

       return render(request, 'project.html',{'project':project,'others':other})
