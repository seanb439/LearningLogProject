from django import forms
from .models import *



class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['text'] #We only need the text field from the Topic model
        labels = {'text':''}

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text':''}
        widgets = {'text':forms.Textarea(attrs={'cols':80})} #Larger and bigger of a box so users can see their entry at one time
        