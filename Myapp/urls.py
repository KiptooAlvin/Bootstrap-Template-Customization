
from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),

    path('about/', views.about, name='about'),
    path('service/', views.service, name='services'),
    path('donation/', views.donation, name='donation'),
    path('team/', views.team, name='teams'),
    path('testimonial/', views.testimonial, name='testimonial'),
    path('feature/', views.feature, name='feature'),

    path('event/', views.event, name='event'),
path('team/contact', views.contact, name='contact'),







]