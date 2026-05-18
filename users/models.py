from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from datetime import timedelta
from django.utils import timezone
from PIL import Image
from django.conf import settings


# Create your models here.
class UserManager(BaseUserManager):
    def create_user(self, mobile, password=None, **extra_fields):
        if not mobile:
            raise ValueError("The Mobile number must be set")
        user = self.model(mobile=mobile, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, mobile, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_verified", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        return self.create_user(mobile, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    mobile = models.CharField(max_length=11, unique=True)
    full_name = models.CharField(max_length=255, blank=True)
    email = models.EmailField(blank=True, null=True)
    about = models.TextField(blank=True)
    image = models.ImageField(upload_to="users/avatars/", blank=True, null=True)
    is_active = models.BooleanField(default=False)
    is_verified = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    data_joined = models.DateTimeField(auto_now_add=True)

    objects = UserManager()
    USERNAME_FIELD = 'mobile'
    REQUIRED_FIELDS = []

    def __str__(self):
        return self.mobile

    def get_full_name(self):
        return self.full_name or ""

    def avatar_url(self):
        if self.image:
            return self.image.url
        return settings.STATIC_URL + 'img/user_image.jpg'

    def save(self, *args, **kwargs):
        """
        اگر تصویری آپلود شده، اندازه را کوچک کنیم (مثلاً max 800x800)
        """
        super().save(*args, **kwargs)
        if self.image:
            try:
                img_path = self.image.path
                img = Image.open(img_path)
                max_size = (800, 800)
                img.thumbnail(max_size, Image.ANTIALIAS)
                img.save(img_path)
            except Exception:
                pass

    class Meta:
        verbose_name = "کاربر"
        verbose_name_plural = "کاربران"


class PhoneOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='otps')
    otp = models.CharField(max_length=6, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def is_expired(self):
        return timezone.now() > self.created_at + timedelta(minutes=1)

    def __str__(self):
        return f"{self.user.mobile} - {self.otp}"


class Support(models.Model):
    DEPARTMENTS = [
        ('support', 'پشتیبانی فنی'),
        ('finance', 'امور مالی'),
        ('orders', 'سفارش‌ها'),
    ]
    STATUS_CHOICES = (
        ('open', 'باز'),
        ('in_progress', 'در حال بررسی'),
        ('closed', 'بسته شده'),
    )

    full_name = models.CharField(max_length=100, verbose_name="نام و نام خانوادگی", blank=True)
    subject = models.CharField(max_length=200, verbose_name="موضوع")
    phone = models.CharField(max_length=11, unique=True, verbose_name="موبایل", default='')
    email = models.EmailField(default='')
    message = models.TextField(verbose_name="متن تیکت")
    department = models.CharField(max_length=20, choices=DEPARTMENTS, default='انتخاب کنید')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.subject}"

    class Meta:
        verbose_name = "تیکت"
        verbose_name_plural = "تیکت‌ها"


class Ticket(models.Model):
    fullname = models.CharField(max_length=255, verbose_name="نام و نام خانوادگی", default="")
    email = models.EmailField(default='')
    subject = models.TextField(default='')
    message = models.TextField(default='')

    def __str__(self):
        return f"{self.fullname} - {self.email}"

    class Meta:
        verbose_name = "ارتباط با ما"
        verbose_name_plural = "ارتباطات با ما"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)

    def __str__(self):
        return str(self.user)


