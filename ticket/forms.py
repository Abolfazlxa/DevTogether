from django import forms



class CreateTicketForm(forms.Form):
    category = forms.CharField(max_length=220)
    title = forms.CharField(max_length=220)
    priority = forms.CharField(max_length=220)
    message = forms.CharField(widget=forms.Textarea())