from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import (
    Semester,
    Subject,
    QuestionBankQuestion,
    MockTestQuestion,
    MockTestResult
)


# HOME PAGE
def home(request):
    return render(request, 'home.html')


# LOGIN PAGE
def login_page(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')
        remember_me = request.POST.get('remember_me')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            if remember_me:
                request.session.set_expiry(1209600)
            else:
                request.session.set_expiry(0)

            return redirect('dashboard')

        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'login.html')


# STUDENT REGISTRATION
def register(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Registration successful! Please login.'
            )

            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {
        'form': form
    })


# LOGOUT PAGE
def logout_page(request):

    if request.method == 'POST':
        logout(request)
        return redirect('home')

    return redirect('dashboard')


# DASHBOARD
@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')


# QUESTION BANK
@login_required(login_url='login')
def question_bank(request):

    search_query = request.GET.get('q', '').strip()
    semester_id = request.GET.get('semester', '')
    subject_id = request.GET.get('subject', '')

    questions = QuestionBankQuestion.objects.select_related(
        'subject',
        'subject__semester'
    ).all()

    semesters = Semester.objects.all()
    subjects = Subject.objects.all()

    if search_query:

        category_names = {
            'important': 'Important',
            'important question': 'Important',
            'important questions': 'Important',
            'short': 'Short',
            'short question': 'Short',
            'short questions': 'Short',
            'long': 'Long',
            'long question': 'Long',
            'long questions': 'Long',
            'descriptive': 'Descriptive',
            'descriptive question': 'Descriptive',
            'descriptive questions': 'Descriptive',
        }

        search_key = search_query.lower()

        if search_key in category_names:

            questions = questions.filter(
                question_type=category_names[search_key]
            )

        else:

            questions = questions.filter(
                Q(question_text__icontains=search_query) |
                Q(subject__name__icontains=search_query) |
                Q(question_type__icontains=search_query)
            )

    if semester_id:
        questions = questions.filter(
            subject__semester_id=semester_id
        )

    if subject_id:
        questions = questions.filter(
            subject_id=subject_id
        )

    question_categories = [
        {
            'name': 'Important Questions',
            'questions': questions.filter(
                question_type='Important'
            )
        },
        {
            'name': 'Short Questions',
            'questions': questions.filter(
                question_type='Short'
            )
        },
        {
            'name': 'Long Questions',
            'questions': questions.filter(
                question_type='Long'
            )
        },
        {
            'name': 'Descriptive Questions',
            'questions': questions.filter(
                question_type='Descriptive'
            )
        },
    ]

    return render(request, 'question_bank.html', {
        'semesters': semesters,
        'subjects': subjects,
        'search_query': search_query,
        'selected_semester': semester_id,
        'selected_subject': subject_id,
        'question_categories': question_categories,
    })


# MOCK TEST
@login_required(login_url='login')
def mock_test(request):

    # Get subjects that have MCQs
    subject_ids = MockTestQuestion.objects.values_list(
        'subject_id',
        flat=True
    ).distinct()

    subjects = Subject.objects.filter(
        id__in=subject_ids
    ).order_by('name')

    # Get selected subject
    if request.method == 'POST':
        subject_id = request.POST.get('subject')
    else:
        subject_id = request.GET.get('subject')

    # Show subject list first
    if not subject_id:

        return render(request, 'mock_test.html', {
            'subjects': subjects,
            'selected_subject': None,
            'questions': None,
        })

    # Get only selected subject questions
    questions = MockTestQuestion.objects.filter(
        subject_id=subject_id
    ).select_related('subject')

    # Submit test
    if request.method == 'POST':

        score = 0
        wrong = 0
        attempted = 0

        for q in questions:

            selected_answer = request.POST.get(
                f'question_{q.id}'
            )

            if selected_answer:

                attempted += 1

                if selected_answer == q.correct_answer:
                    score += q.marks
                else:
                    wrong += 1

        total_marks = sum(q.marks for q in questions)
        correct = attempted - wrong

        MockTestResult.objects.create(
            student=request.user,
            score=score,
            total_marks=total_marks,
            total_questions=questions.count(),
            attempted=attempted,
            correct=correct,
            wrong=wrong
        )

        return render(request, 'result.html', {
            'score': score,
            'total': total_marks,
            'wrong': wrong,
            'correct': correct,
            'attempted': attempted,
            'total_questions': questions.count(),
        })

    # Show selected subject questions
    return render(request, 'mock_test.html', {
        'subjects': subjects,
        'selected_subject': subject_id,
        'questions': questions,
    })


# MY RESULTS
@login_required(login_url='login')
def my_results(request):

    results = MockTestResult.objects.filter(
        student=request.user
    ).order_by('-created_at')

    return render(request, 'my_results.html', {
        'results': results
    })