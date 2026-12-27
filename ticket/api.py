from rest_framework.views import APIView
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Ticket, ChatTicket, Priority, Status



class TicketSendMessageAPI(APIView):
    permission_classes = [IsAuthenticated]

    def post(self,request,pk):
        ticket = get_object_or_404(Ticket,pk=pk,by_user=request.user)
        if ticket.status.name == 'بسته':
            return Response({'message':'این تیکت بسته است'},status=status.HTTP_400_BAD_REQUEST)
        text = request.data.get('text')
        if text:
            chat_ticket = ChatTicket.objects.create(ticket=ticket,body=text,user=request.user)
            return Response({'message':'message sended'},status=status.HTTP_200_OK)
        else:
            return Response({'message':'text is required'},status=status.HTTP_400_BAD_REQUEST)






            

        

