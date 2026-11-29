
from django.urls import path, include
from .views import SignUpView,ProfileView
from django.views.generic.base import TemplateView
from django.contrib.auth.views import LoginView, LogoutView,PasswordChangeView, PasswordChangeDoneView


urlpatterns = [

    path('signup/', SignUpView.as_view(), name='signup'),
    # path('accounts/logout/', LogoutView.as_view(), name='logout'),

    path('', TemplateView.as_view(template_name='home.html'), name='home'),

    # path('accounts/', include('django.contrib.auth.urls')),  # This includes login, logout, password management views
    # path('profile/', ProfileView.as_view(), name='profile'),
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('change-password/', PasswordChangeView.as_view(template_name='registration/change_password.html'), name='password_change'),
    path('change-password/done/', PasswordChangeDoneView.as_view(template_name='registration/change_password_done.html'), name='password_change_done'),
    ]
