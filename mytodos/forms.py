from . models import Task
from django import forms


class TaskForm(forms.ModelForm):
    
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']

        widgets= {

        'title':forms.TextInput(),
        'description':forms.Textarea(attrs={'rows':3}),
        'completed':forms.CheckboxInput()
        }
