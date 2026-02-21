from django.urls import path
from .views import department_selection_view, feedback_form_view, feedback_success_view

urlpatterns = [
    path('', department_selection_view, name='department_selection'),
    path('form/<int:department_id>/', feedback_form_view, name='feedback_form'),
    path('success/', feedback_success_view, name='feedback_success'),
]
