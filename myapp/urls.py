from django.urls import path
from myapp import views
urlpatterns = [
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('post/',views.post,name='post'),
    path('practices/',views.practices,name='practices'),
    path('singlepost/',views.singlepost,name='singlepost'),
    path('news/',views.news,name='news'),
    path('lawyers/',views.lawyers,name='lawyers'),
]