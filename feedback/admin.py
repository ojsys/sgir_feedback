from django.contrib import admin
from .models import Department, Feedback, Question, Answer

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    ordering = ('order',)

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'supervisor_email', 'active', 'created_at')
    list_filter = ('active',)
    search_fields = ('name', 'supervisor_email')
    inlines = [QuestionInline]

class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 0
    readonly_fields = ('question', 'value')
    can_delete = False

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('department', 'filled_by', 'submitted_at')
    list_filter = ('department',)
    search_fields = ('department__name', 'filled_by')
    readonly_fields = ('department', 'filled_by', 'submitted_at', 'ip_address')
    inlines = [AnswerInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'department', 'question_type', 'order')
    list_filter = ('department', 'question_type')
    search_fields = ('text', 'department__name')