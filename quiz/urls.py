from django.urls import path
from .views import join_quiz, quiz_list, create_quiz, my_quizzes, all_quizzes, quiz_detail, edit_quiz, delete_quiz, play_quiz, submit_quiz_result

urlpatterns = [
    path('', quiz_list, name='quiz_list'),
    path('create/', create_quiz, name='create_quiz'),
    path('my-quizzes/', my_quizzes, name='my_quizzes'),
    path('quizzes/', all_quizzes, name='all_quizzes'),
    path('quiz/<int:quiz_id>/', quiz_detail, name='quiz_detail'),
    path('quiz/<int:quiz_id>/edit/', edit_quiz, name='edit_quiz'),
    path('quiz/<int:quiz_id>/delete/', delete_quiz, name='delete_quiz'),
    path('quiz/join/', join_quiz, name='join_quiz'),
    path('quiz/<str:invitation_code>/play/', play_quiz, name='play_quiz'),
    path('quiz/<str:invitation_code>/result/', submit_quiz_result, name='submit_quiz_result'),
]