from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, default="I Love Django")
    joined_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(blank=True, null=True)
    address = models.CharField(max_length=35, blank=True, default="Fake Street 123")
    phone_number = models.PositiveIntegerField(unique=True, blank=True, null=True)
    public_email = models.EmailField(unique=True, blank=True, null=True)

    github = models.URLField(blank=True, default="https://github.com/you")
    instagram = models.URLField(blank=True, default="https://instagram.com/you")
    x = models.URLField(blank=True, default="https://x.com/you")
    linkden = models.URLField(blank=True, default="https://linkden.com/you")

    def __str__(self):
        return self.user.username
