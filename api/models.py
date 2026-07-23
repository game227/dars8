from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.text import slugify


class GoogleManager(AbstractUser):
    def create_user(self, username, email=None, password=None, **extra_fields):
        if not username:
            raise ValueError('The username must be set')
        if not email:
            raise ValueError('The email must be set')

        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)

        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()

        user.save(using=self._db)
        return user

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if not extra_fields.get('is_staff'):
            raise ValueError('Superuser must have is_staff=True.')
        if not extra_fields.get('is_superuser'):
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(username, email=email, password=password, **extra_fields)


class GoogleUser(AbstractUser):
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    slug = models.SlugField(unique=True, blank=True)
    google_id = models.CharField(max_length=255, blank=True, null=True)
    avatar_url = models.URLField(blank=True, null=True)

    REQUIRED_FIELDS = ['email', 'phone_number', 'address']

    objects = GoogleManager()

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.username or self.email or 'student')
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username
