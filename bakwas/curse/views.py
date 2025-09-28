"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from .models import UserDetail, User
from .serializer import UserSerializer, UserDetailSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, get_user_model

def hello_view(request):
    return JsonResponse({"message": "Hello from curse app!"})


class Auth(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"message": "Hello DRF!!!"})


class RegisterView(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
           #user.generate_otp()
            UserDetail.objects.create(user=user)

            send_mail(
                subject="Verify your email",
               # message=f"Hi {user.username}, your OTP is {user.otp}",

                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )

            return Response({'message': 'Registered. OTP sent to your email.'}, status=201)
        return Response(serializer.errors, status=400)


class VerifyOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        try:
            user = User.objects.get(email=email)
            if user.otp == otp:
                user.is_verified = True
                user.otp = None
                user.save()
                return Response({'message': 'Email verified successfully.'}, status=200)
            return Response({'error': 'Invalid OTP'}, status=400)
        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=404)

"""
"""
class LoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        #user = authenticate(email=email, password=password)
        user = authenticate(username=email, password=password)
        if not user:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        if user and user.is_verified:
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }, status=status.HTTP_200_OK)
        elif user:
            return Response({'error': 'Email not verified'}, status=403)
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
"""
"""


class LoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        try:
            user_obj = get_user_model().objects.get(email=email)
            user = authenticate(username=user_obj.username, password=password)
        except get_user_model().DoesNotExist:
            return Response({'error': 'Invalid credentials'}, status=401)

        if user and user.is_verified:
            refresh = RefreshToken.for_user(user)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            })
        elif user:
            return Response({'error': 'Email not verified'}, status=403)

        return Response({'error': 'Invalid credentials'}, status=401)


class HomeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_detail = UserDetail.objects.get(user=request.user)
            serializer = UserDetailSerializer(user_detail)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except UserDetail.DoesNotExist:
            return Response({"error": "User detail not found."}, status=404)
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate, get_user_model
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from .models import UserDetail, User
from .serializer import UserSerializer, UserDetailSerializer
from rest_framework_simplejwt.tokens import RefreshToken
import random

def hello_view(request):
    return JsonResponse({"message": "Hello from curse app!"})


class Auth(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({"message": "Hello DRF!!!"})


class RegisterView(APIView):
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()

            # Generate and save 6-digit OTP
            otp = str(random.randint(100000, 999999))
            user.otp = otp
            user.is_verified = False
            user.save()

            # Create empty user profile
            UserDetail.objects.create(user=user)

            # Send fancy welcome email with OTP
            send_mail(
                subject="🚀 Welcome to NASA Explorer Portal – Verify Your Email",
                message=(
                    f"Hi {user.username or 'Explorer'},\n\n"
                    f"🌟 Welcome aboard the NASA Explorer Portal – your gateway to the universe!\n\n"
                    f"Before you begin your interstellar journey, please verify your email using the OTP below:\n\n"
                    f"🔐 Your OTP: {otp}\n\n"
                    f"Once verified, you’ll unlock access to:\n"
                    f"🚀 NASA’s daily cosmic gallery\n"
                    f"📸 Save your favorite space discoveries\n"
                    f"🪐 Explore planetary weather, Mars missions, and more!\n\n"
                    f"Hurry – the stars are waiting! This OTP will expire soon.\n\n"
                    f"Clear skies and stardust ahead,\n"
                    f"– The NASA Portal Team 🚀🛰️"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )

            return Response({'message': 'Registered. OTP sent to your email.'}, status=201)

        return Response(serializer.errors, status=400)

class VerifyOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        try:
            user = User.objects.get(email=email)
            if user.otp == otp:
                user.is_verified = True
                user.otp = None
                user.save()
                return Response({'message': 'Email verified successfully.'}, status=200)
            return Response({'error': 'Invalid OTP'}, status=400)
        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=404)


class LoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({'error': 'Email and password are required'}, status=400)

        # Authenticate using email as the login field
        user = authenticate(request, email=email, password=password)

        if user:
            if user.is_verified:
                refresh = RefreshToken.for_user(user)
                return Response({
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }, status=200)
            else:
                return Response({'error': 'Email not verified'}, status=403)

        return Response({'error': 'Invalid credentials'}, status=401)

class ForgotPasswordView(APIView):
    def post(self, request):
        email = request.data.get('email')
        try:
            user = User.objects.get(email=email)
            otp = str(random.randint(100000, 999999))
            user.otp = otp
            user.save()

            # Send password reset OTP email
            send_mail(
                subject="🔐 Reset Your Password – NASA Portal",
                message=(
                    f"Hi {user.username or 'Explorer'},\n\n"
                    f"We received a request to reset the password for your NASA Explorer Portal account.\n\n"
                    f"🛡️ Your password reset OTP: {otp}\n\n"
                    f"This OTP is valid for a limited time and will expire soon.\n\n"
                    f"If you didn’t request this reset, no worries — your account is safe. Just ignore this email.\n\n"
                    f"Need help? Reach out to us anytime at support@nasa-portal.com\n\n"
                    f"Stay safe, and keep exploring! 🌠\n"
                    f"– The NASA Portal Team 🚀🪐"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[email],
                fail_silently=False
            )

            return Response({'message': 'OTP sent to email.'}, status=status.HTTP_200_OK)

        except User.DoesNotExist:
            return Response({'error': 'User not found.'}, status=status.HTTP_404_NOT_FOUND)

class PasswordResetConfirmView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        new_password = request.data.get('new_password')

        try:
            user = User.objects.get(email=email)
            if user.otp == otp:
                user.set_password(new_password)
                user.otp = None
                user.save()
                return Response({'message': 'Password reset successfully.'}, status=200)
            return Response({'error': 'Invalid OTP'}, status=400)
        except User.DoesNotExist:
            return Response({'error': 'User not found.'}, status=404)

class ChangePasswordView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user
        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')

        if not user.check_password(old_password):
            return Response({'error': 'Incorrect old password'}, status=400)

        user.set_password(new_password)
        user.save()
        return Response({'message': 'Password changed successfully'})

class HomeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            user_detail = UserDetail.objects.get(user=request.user)
            serializer = UserDetailSerializer(user_detail)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except UserDetail.DoesNotExist:
            return Response({"error": "User detail not found."}, status=404)

class ResendOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        try:
            user = User.objects.get(email=email)
            otp = user.generate_otp()

            send_mail(
                subject="🔄 New OTP for NASA Portal Email Verification",
                message=(
                    f"Hi {user.username or 'Explorer'},\n\n"
                    f"🚀 Here’s a fresh OTP to verify your email and complete your sign-up at the NASA Explorer Portal.\n\n"
                    f"🔐 Your new OTP: {otp}\n\n"
                    f"Make sure to verify soon – this OTP will expire shortly!\n\n"
                    f"Need help? Just reply to this email or contact our support team.\n\n"
                    f"See you among the stars!\n"
                    f"– The NASA Portal Team 🌌🛰️"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )

            return Response({"message": "OTP resent."})
        except User.DoesNotExist:
            return Response({'error': 'User not found'}, status=404)

class UpdateProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request):
        try:
            detail = request.user.details
            serializer = UserDetailSerializer(detail, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=400)
        except UserDetail.DoesNotExist:
            return Response({"error": "Profile not found"}, status=404)
