from django.urls import path
from . import views
from . import api
urlpatterns = [
    path('create/',views.CreateTicketView.as_view(),name='createticket'),
    path('view/<int:pk>',views.UserViewTicketView.as_view(),name='userviewticket'),
    path('admin/view/<int:pk>',views.AdminViewTicketView.as_view(),name='adminviewticket'),
    path('api/sendmessage/<int:pk>',api.TicketSendMessageAPI.as_view(),name='apisendmessage'),
]
