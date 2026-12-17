from django.urls import path

from vamsiapp.views import home_view,about_view,employee_view,student_view

urlpatterns = [

    path('home/',home_view,name='home'),
    path('about/',about_view,name='about'),
    path('employee/',employee_view,name='employee'),
    path('student/',student_view,name='student'),

]