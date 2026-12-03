from . models import Task
from django import forms


class TaskForm(forms.ModelForm):
    
    class Meta:
        model = Task
        fields = ['title', 'description', 'author', 'category']

        widgets= {

        'title':forms.TextInput(),
        'description':forms.Textarea(attrs={'rows':3}),
        }
