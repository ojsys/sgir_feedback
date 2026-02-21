from django import forms
from .models import Department

class DepartmentSelectionForm(forms.Form):
    department = forms.ModelChoiceField(
        queryset=Department.objects.filter(active=True),
        label="Select a Department to give feedback for",
        empty_label="-- Select Department --",
        widget=forms.Select(attrs={'class': 'form-select form-select-lg'})
    )

class DynamicFeedbackForm(forms.Form):
    filled_by = forms.CharField(label="Your Name", max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))

    def __init__(self, *args, **kwargs):
        questions = kwargs.pop('questions')
        super().__init__(*args, **kwargs)

        for question in questions:
            field_name = f"question_{question.id}"
            if question.question_type == 'text':
                self.fields[field_name] = forms.CharField(
                    label=question.text,
                    required=question.is_required,
                    widget=forms.TextInput(attrs={'class': 'form-control'})
                )
            elif question.question_type == 'textarea':
                self.fields[field_name] = forms.CharField(
                    label=question.text,
                    required=question.is_required,
                    widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 4})
                )
            elif question.question_type == 'number':
                self.fields[field_name] = forms.ChoiceField(
                    label=question.text,
                    required=question.is_required,
                    choices=[(i, str(i)) for i in range(1, 6)],
                    widget=forms.RadioSelect(attrs={'class': 'form-check-input'})
                )
            self.fields[field_name].question_id = question.id
