from django.db import models
from django.conf import settings


# SEMESTER

class Semester(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


# SUBJECT

class Subject(models.Model):
    name = models.CharField(max_length=100)

    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name


# QUESTION BANK QUESTIONS

class QuestionBankQuestion(models.Model):

    QUESTION_TYPES = [
        ('Important', 'Important Question'),
        ('Short', 'Short Question'),
        ('Long', 'Long Question'),
        ('Descriptive', 'Descriptive Question'),
    ]

    question_text = models.TextField()

    question_type = models.CharField(
        max_length=20,
        choices=QUESTION_TYPES,
        default='Important'
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    year = models.IntegerField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.question_text[:60]


# MOCK TEST QUESTIONS

class MockTestQuestion(models.Model):

    question_text = models.TextField()

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    ANSWER_CHOICES = [
        ('A', 'A'),
        ('B', 'B'),
        ('C', 'C'),
        ('D', 'D'),
    ]

    correct_answer = models.CharField(
        max_length=1,
        choices=ANSWER_CHOICES
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    year = models.IntegerField(
        null=True,
        blank=True
    )

    marks = models.IntegerField(default=1)

    def __str__(self):
        return self.question_text[:60]


# OLD QUESTION MODEL

class Question(models.Model):

    question_text = models.TextField()

    option_a = models.CharField(max_length=255, default='')
    option_b = models.CharField(max_length=255, default='')
    option_c = models.CharField(max_length=255, default='')
    option_d = models.CharField(max_length=255, default='')

    correct_answer = models.CharField(max_length=1, default='A')

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        null=True
    )

    year = models.IntegerField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.question_text[:60]


# MOCK TEST RESULT

class MockTestResult(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    score = models.IntegerField(default=0)

    total_marks = models.IntegerField(default=0)

    total_questions = models.IntegerField(default=0)

    attempted = models.IntegerField(default=0)

    correct = models.IntegerField(default=0)

    wrong = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f"{self.student.username} - "
            f"{self.score}/{self.total_marks}"
        )