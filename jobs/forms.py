from django import forms

from .models import Job


class JobForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            css_class = 'form-select' if isinstance(field.widget, forms.Select) else 'form-control'
            field.widget.attrs['class'] = css_class

    class Meta:
        model = Job
        fields = [
            'title',
            'description',
            'responsibilities',
            'requirements',
            'location',
            'job_type',
            'category',
            'salary',
            'experience',
            'skills',
            'deadline',
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'responsibilities': forms.Textarea(attrs={'rows': 4}),
            'requirements': forms.Textarea(attrs={'rows': 4}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }