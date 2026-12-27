from django.contrib import admin

from .models import (
    Semester,
    Subject,
    QuestionBankQuestion,
    MockTestQuestion,
    MockTestResult
)


# SEMESTER ADMIN

@admin.register(Semester)
class SemesterAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# SUBJECT ADMIN

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'semester')
    list_filter = ('semester',)
    search_fields = ('name',)


# QUESTION BANK ADMIN

@admin.register(QuestionBankQuestion)
class QuestionBankQuestionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'question_text',
        'question_type',
        'subject',
        'year'
    )

    list_filter = (
        'question_type',
        'subject',
    )

    search_fields = (
        'question_text',
        'subject__name',
    )


# MOCK TEST ADMIN

@admin.register(MockTestQuestion)
class MockTestQuestionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'question_text',
        'subject',
        'correct_answer',
        'marks',
        'year'
    )

    list_filter = (
        'subject',
        'correct_answer',
    )

    search_fields = (
        'question_text',
        'subject__name',
    )


# MOCK TEST RESULT ADMIN

@admin.register(MockTestResult)
class MockTestResultAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'student',
        'score',
        'total_marks',
        'correct',
        'wrong',
        'attempted',
        'created_at'
    )

    list_filter = ('created_at',)

    search_fields = ('student__username',)

    readonly_fields = (
        'student',
        'score',
        'total_marks',
        'total_questions',
        'attempted',
        'correct',
        'wrong',
        'created_at'
    )