from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, PhoneOTP, Support, Ticket
from .models import Profile


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('id', 'mobile', 'full_name', 'email', 'is_active', 'is_verified', 'is_staff', 'data_joined')
    list_filter = ('is_active', 'is_verified', 'is_staff', 'data_joined')
    search_fields = ('mobile', 'full_name', 'email')
    ordering = ('-data_joined',)
    readonly_fields = ('data_joined',)

    fieldsets = (
        ('اطلاعات حساب', {
            'fields': ('mobile', 'password')
        }),
        ('اطلاعات شخصی', {
            'fields': ('full_name', 'email', 'about', 'image')
        }),
        ('دسترسی‌ها', {
            'fields': ('is_active', 'is_verified', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        ('زمان‌ها', {
            'fields': ('data_joined',)
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('mobile', 'password1', 'password2', 'is_active', 'is_verified', 'is_staff'),
        }),
    )

    # برای ذخیره‌ی خودکار نام کامل در نمایش
    def get_full_name(self, obj):
        return obj.get_full_name()

    get_full_name.short_description = "نام کامل"


@admin.register(PhoneOTP)
class PhoneOTPAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'otp', 'created_at', 'is_used', 'is_expired_display')
    search_fields = ('user__mobile', 'otp')
    list_filter = ('is_used', 'created_at')
    readonly_fields = ('created_at',)

    def is_expired_display(self, obj):
        return obj.is_expired()

    is_expired_display.short_description = "منقضی شده؟"
    is_expired_display.boolean = True


@admin.register(Support)
class SupportAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'subject', 'phone', 'department', 'status', 'created_at')
    list_filter = ('department', 'status', 'created_at')
    search_fields = ('full_name', 'subject', 'phone', 'email')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

    fieldsets = (
        ('مشخصات تماس', {
            'fields': ('full_name', 'phone', 'email')
        }),
        ('جزئیات تیکت', {
            'fields': ('subject', 'message', 'department', 'status')
        }),
        ('اطلاعات سیستمی', {
            'fields': ('created_at',)
        }),
    )


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('id', 'fullname', 'email', 'subject')
    search_fields = ('fullname', 'email', 'subject', 'message')
    ordering = ('-id',)
    fieldsets = (
        ('اطلاعات تماس', {
            'fields': ('fullname', 'email')
        }),
        ('متن پیام', {
            'fields': ('subject', 'message')
        }),
    )


User = get_user_model()


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    extra = 0


class CustomUserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "get_first_name",
        "get_last_name",
        "get_email",
        "get_phone",
        "is_active",
        "is_staff",
    )

    inlines = [ProfileInline]

    def get_first_name(self, obj):
        if hasattr(obj, "profile"):
            return obj.profile.first_name
        return ""
    get_first_name.short_description = "First Name"


    def get_last_name(self, obj):
        if hasattr(obj, "profile"):
            return obj.profile.last_name
        return ""
    get_last_name.short_description = "Last Name"


    def get_email(self, obj):
        if hasattr(obj, "profile"):
            return obj.profile.email
        return ""
    get_email.short_description = "Email"


    def get_phone(self, obj):
        if hasattr(obj, "profile"):
            return obj.profile.phone
        return ""
    get_phone.short_description = "Phone"


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
admin.site.register(Profile)

