from django.db import models
from django.contrib.auth.models import AbstractUser
import random

class User(AbstractUser):
    username = models.CharField(max_length=150, blank=True, null=True)  # Not unique
    email = models.EmailField(unique=True)
    is_verified = models.BooleanField(default=False)
    otp = models.CharField(max_length=6, blank=True, null=True)

    USERNAME_FIELD = 'email'        # Login via email
    REQUIRED_FIELDS = []            # No additional fields required

    def __str__(self):
        return self.email

    def generate_otp(self):
        self.otp = f"{random.randint(100000, 999999)}"
        self.save()
        return self.otp


class UserDetail(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='details')
    bio = models.TextField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email}'s details"
