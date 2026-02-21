from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    supervisor_email = models.EmailField()
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Question(models.Model):
    QUESTION_TYPES = (
        ('text', 'Text (single line)'),
        ('textarea', 'Text (multi-line)'),
        ('number', 'Number (1-5)'),
    )
    department = models.ForeignKey(Department, related_name='questions', on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    question_type = models.CharField(max_length=10, choices=QUESTION_TYPES, default='text')
    is_required = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Order in which the question will appear.")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.text

class Feedback(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    filled_by = models.CharField(max_length=100)
    submitted_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)

    def __str__(self):
        return f"Feedback for {self.department.name} by {self.filled_by}"

class Answer(models.Model):
    feedback = models.ForeignKey(Feedback, related_name='answers', on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    value = models.TextField()

    def __str__(self):
        return f"Answer to '{self.question.text}'"