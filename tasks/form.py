from django.forms import CharField, BooleanField, Form, ImageField, IntegerField, ModelForm

from tasks.models import Task

class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ["content", "category"]

class TaskCreateForm(Form):
    content = CharField(max_length=255)
    category = IntegerField()

class TaskUpdateForm(Form):
    content = CharField(max_length=255, required=False)
    category = IntegerField(required=False)