# accounts/models.py
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class UserProfile(models.Model):
    """
    Simple profile extension for built-in User.
    Stores phone and location which are useful for checkout & delivery.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} profile"

@receiver(post_save, sender=User)
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """
    Ensures every User has a UserProfile.
    """
    if created:
        UserProfile.objects.create(user=instance)
    else:
        # Make sure profile exists (defensive)
        if not hasattr(instance, "profile"):
            UserProfile.objects.create(user=instance)
        instance.profile.save()