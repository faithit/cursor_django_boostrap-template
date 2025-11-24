from . import views
from django.urls import path

urlpatterns=[
    path('',views.index,name='index'),
    path('contact/',views.contact,name='contact'),
    path('shop/',views.shop,name='shop'),
    path('testimonial/',views.testimonial,name='testimonial'),
    path('register/',views.register,name='register'),
    path('login/',views.User_login,name='login'),
    path('profile/',views.profile,name='profile'),
    path('logout/',views.logout_user,name='logout'),
]