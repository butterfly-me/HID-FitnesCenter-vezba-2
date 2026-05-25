from django.forms import ModelForm
from .models import Training  # 👈 Го внесуваме точниот модел со 'Training'

class TrainingForm(ModelForm):
    class Meta:
        model = Training
        fields = '__all__'  # 👈 Со ова му кажуваш: земи ги СИТЕ полиња што ги има во Training моделот

    def __init__(self, *args, **kwargs):
        super(TrainingForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'