from django.urls import path
from .views import (
    hello_view,
    RegisterView,
    LoginView,
    HomeView,
    Auth,
    VerifyOTPView,
    ForgotPasswordView, PasswordResetConfirmView,
    ChangePasswordView,ResendOTPView,          # ← Add this
    UpdateProfileView       
)

urlpatterns = [
    path('hello/', hello_view),
    path('register/', RegisterView.as_view(), name='register'),
    path('otp/verify/', VerifyOTPView.as_view(), name='otp_verify'),
    path('login/', LoginView.as_view(), name='login'),
    path('profile/', HomeView.as_view(), name='profile'),
    path('secure/', Auth.as_view(), name='secure'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('reset-password/', PasswordResetConfirmView.as_view(), name='reset-password'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('resend-otp/', ResendOTPView.as_view(), name='resend-otp'),
    path('profile/update/', UpdateProfileView.as_view(), name='profile-update'),

]
