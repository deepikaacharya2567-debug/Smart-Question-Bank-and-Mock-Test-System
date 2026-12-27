from django.contrib import admin
from django.urls import path, include
from Gyanghar import views

urlpatterns = [

    # HOME
    path('', views.home, name='home'),

    # ADMIN PANEL
    path('admin/', admin.site.urls),

    # LOGIN AND LOGOUT
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),

    # STUDENT REGISTRATION
    path('register/', views.register, name='register'),

    # FORGOT PASSWORD
    path(
        'password-reset/',
        include('django.contrib.auth.urls')
    ),

    # DASHBOARD
    path('dashboard/', views.dashboard, name='dashboard'),

    # QUESTION BANK
    path('question-bank/', views.question_bank, name='question_bank'),

    # MOCK TEST
    path('mock-test/', views.mock_test, name='mock_test'),

    # MY RESULTS
    path('my-results/', views.my_results, name='my_results'),

]