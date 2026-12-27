from django.shortcuts import render , redirect
from django.views import View

from account.models import DeveloperProfile
from portfolio.models import Portfolio, Skill



class IndexView(View):
    def get(self, request):
        developer_profile = DeveloperProfile.objects.all()
        portfolio = Portfolio.objects.all()

        return render(request, 'landing.html', {'developer_profile': developer_profile,'portfolio':portfolio})


def error_404(request, exception):
    return render(request, '404.html',status=404)