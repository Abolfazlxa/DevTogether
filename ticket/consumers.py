from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
import json

from .models import ChatTicket, Ticket ,Status


class TicketConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope["user"]
        self.ticket_id = self.scope["url_route"]["kwargs"]["ticket_id"]
        self.group_name = f"ticket_{self.ticket_id}"

        self.ticket = await self.get_ticket()
        
        if not self.user.is_authenticated:
            await self.close()
            return

        if self.ticket is None:
            await self.close(code=4004)
            return
        
        if not await self.has_acsess():
            await self.close(code=4003)
            return
        await self.channel_layer.group_add(self.group_name,self.channel_name)

        
        await self.accept()

    async def disconnect(self, close_code):
        if hasattr(self,'group_name'):
            await self.channel_layer.group_discard(self.group_name,self.channel_name)

            
    async def receive(self, text_data=None, bytes_data=None):
        if text_data is None:
            return
        try:
            data = json.loads(text_data)
        except json.JSONDecodeError:
            return
        body = (data.get('body') or '').strip()
        if not body :
            return
        if await self.is_closed():
            await self.send(json.dumps({'error':'Ticket Closed'}))
            return


        message = await self.save_message(body)

        await self.channel_layer.group_send(self.group_name,{'type':"client_message_get",'message':message})

    async def client_message_get(self,event):
        await self.send(json.dumps(event['message']))

        






    @database_sync_to_async
    def get_ticket(self):
        try:
            return Ticket.objects.select_related('by_user','status','priority').get(pk=self.ticket_id)
        except Ticket.DoesNotExist:
            return None




    @database_sync_to_async
    def is_closed(self):
        ticket = Ticket.objects.select_related("status").get(id=self.ticket_id)
        return ticket.status.name == 'بسته'



    @database_sync_to_async
    def save_message(self, body):
        role = 'admin' if self.user.is_staff else 'user'
        message = ChatTicket.objects.create(ticket_id=self.ticket_id, user=self.user, body=body, role=role)

        name = 'پاسخ داده شد' if self.user.is_staff else 'در انتظار پاسخ'
        status, _ = Status.objects.get_or_create(name=name)
        Ticket.objects.filter(pk=self.ticket_id).update(status=status)

        return {'id': message.id, 'text': message.body, 'user': self.user.username,
                'user_id': self.user.id, 'role': message.role,
                'created_at': message.created_at, 'status': status.name}
    async def has_acsess(self):
        if self.user.is_staff:
            return True
        return self.ticket.by_user_id == self.user.id




