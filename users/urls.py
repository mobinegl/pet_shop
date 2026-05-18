# urls.py
from django.urls import path
from . import views
app_name = 'users'

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('faq/', views.faq, name='faq'),
    path('about/', views.about, name='about'),
    path('gavanin/', views.gavanin, name='gavanin'),
    path('blogs/', views.blogs, name='veblog'),
    path('contact/', views.contact_view, name='contact'),
path('profile/', views.profile_edit, name='profile_edit'),

]
