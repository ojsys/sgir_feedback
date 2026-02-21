from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from .forms import DepartmentSelectionForm, DynamicFeedbackForm
from .models import Department, Question, Feedback, Answer

def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def department_selection_view(request):
    if request.method == 'POST':
        form = DepartmentSelectionForm(request.POST)
        if form.is_valid():
            department = form.cleaned_data['department']
            return redirect('feedback_form', department_id=department.id)
    else:
        form = DepartmentSelectionForm()
    return render(request, 'feedback/department_selection.html', {'form': form})

def feedback_form_view(request, department_id):
    department = get_object_or_404(Department, id=department_id)
    questions = department.questions.all()

    if request.method == 'POST':
        form = DynamicFeedbackForm(request.POST, questions=questions)
        if form.is_valid():
            feedback = Feedback.objects.create(
                department=department,
                filled_by=form.cleaned_data['filled_by'],
                ip_address=get_client_ip(request)
            )

            answers = []
            for name, value in form.cleaned_data.items():
                if name.startswith('question_'):
                    question_id = int(name.split('_')[1])
                    question = get_object_or_404(Question, id=question_id)
                    Answer.objects.create(feedback=feedback, question=question, value=value)
                    answers.append((question.text, value))

            # Send email
            subject = f"New Feedback Received – {department.name}"
            message_body = [
                f"A new feedback has been submitted for {department.name}.",
                f"\nFilled By: {feedback.filled_by}",
                f"Submission Time: {feedback.submitted_at.strftime('%Y-%m-%d %H:%M:%S')}",
                "\n--- Answers ---"
            ]
            for q, a in answers:
                message_body.append(f"\nQ: {q}\nA: {a}")
            
            message = "\n".join(message_body)
            
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [department.supervisor_email],
                fail_silently=False,
            )

            return redirect('feedback_success')
    else:
        form = DynamicFeedbackForm(questions=questions)
    
    return render(request, 'feedback/feedback_form.html', {'form': form, 'department': department})

def feedback_success_view(request):
    return render(request, 'feedback/success.html')